#![cfg_attr(not(debug_assertions), windows_subsystem = "windows")]

use sha2::{Digest, Sha256};
use std::path::PathBuf;
use std::time::Duration;
use tauri::menu::{Menu, MenuItem};
use tauri::tray::{MouseButton, MouseButtonState, TrayIconBuilder, TrayIconEvent};
use tauri::{AppHandle, Emitter, Manager};
use tauri_plugin_global_shortcut::GlobalShortcutExt;

/// 国内 COS 目录（例如 https://bucket-125xxxx.cos.ap-shanghai.myqcloud.com/memo）。
/// 留空时只走 GitHub；填上后 COS 优先，GitHub 作为海外备用。
const COS_BASE: &str = "https://memobox-0224-1363372533.cos.ap-shanghai.myqcloud.com/memo";
const GITHUB_MANIFEST: &str =
    "https://github.com/arthurleo24/memo-box/releases/latest/download/latest.json";

fn endpoints() -> Vec<String> {
    let mut v = Vec::new();
    if !COS_BASE.is_empty() {
        v.push(format!("{}/latest.json", COS_BASE.trim_end_matches('/')));
    }
    v.push(GITHUB_MANIFEST.to_string());
    v
}

fn parse_ver(v: &str) -> [u32; 3] {
    let s = v.trim_start_matches('v');
    let p: Vec<&str> = s.split('.').collect();
    let mut a = [0u32; 3];
    for i in 0..3 {
        a[i] = p.get(i).and_then(|x| x.parse::<u32>().ok()).unwrap_or(0);
    }
    a
}

#[tauri::command]
async fn check_update() -> Result<Option<serde_json::Value>, String> {
    let client = reqwest::Client::builder()
        .timeout(Duration::from_secs(8))
        .user_agent("MemoBox-Updater")
        .build()
        .map_err(|e| e.to_string())?;
    let cur = parse_ver(env!("CARGO_PKG_VERSION"));
    let mut last_err = String::from("no endpoint reachable");
    for ep in endpoints() {
        match client
            .get(&ep)
            .header("Cache-Control", "no-cache")
            .send()
            .await
        {
            Ok(resp) => {
                if !resp.status().is_success() {
                    last_err = format!("HTTP {}", resp.status());
                    continue;
                }
                match resp.json::<serde_json::Value>().await {
                    Ok(v) => {
                        let ver = v.get("version").and_then(|x| x.as_str()).unwrap_or("");
                        if ver.is_empty() {
                            last_err = String::from("invalid manifest");
                            continue;
                        }
                        if parse_ver(ver) <= cur {
                            return Ok(None);
                        }
                        let plat = v.pointer("/platforms/windows-x86_64");
                        let url = plat
                            .and_then(|p| p.get("url"))
                            .and_then(|x| x.as_str())
                            .unwrap_or("")
                            .to_string();
                        let sha = plat
                            .and_then(|p| p.get("sha256"))
                            .and_then(|x| x.as_str())
                            .unwrap_or("")
                            .to_string();
                        if url.is_empty() {
                            last_err = String::from("manifest missing url");
                            continue;
                        }
                        return Ok(Some(serde_json::json!({
                            "version": ver,
                            "notes": v.get("notes").and_then(|x| x.as_str()).unwrap_or(""),
                            "url": url,
                            "sha256": sha
                        })));
                    }
                    Err(e) => last_err = e.to_string(),
                }
            }
            Err(e) => last_err = e.to_string(),
        }
    }
    Err(last_err)
}

#[tauri::command]
async fn install_update(app: AppHandle, url: String, sha256: String) -> Result<(), String> {
    let client = reqwest::Client::builder()
        .timeout(Duration::from_secs(300))
        .user_agent("MemoBox-Updater")
        .build()
        .map_err(|e| e.to_string())?;
    let resp = client
        .get(&url)
        .send()
        .await
        .map_err(|e| format!("download failed: {e}"))?;
    if !resp.status().is_success() {
        return Err(format!("download HTTP {}", resp.status()));
    }
    let bytes = resp.bytes().await.map_err(|e| format!("read failed: {e}"))?;
    if bytes.len() < 1_000_000 {
        return Err(String::from("downloaded file is too small"));
    }
    if !sha256.is_empty() {
        let mut h = Sha256::new();
        h.update(&bytes);
        let got = format!("{:x}", h.finalize());
        if !got.eq_ignore_ascii_case(&sha256) {
            return Err(String::from("checksum mismatch"));
        }
    }

    let target = std::env::current_exe().map_err(|e| e.to_string())?;
    let new_path = PathBuf::from(format!("{}.new", target.display()));
    let old_path = PathBuf::from(format!("{}.old", target.display()));
    std::fs::write(&new_path, &bytes).map_err(|e| format!("write new file failed: {e}"))?;

    #[cfg(windows)]
    {
        use std::os::windows::process::CommandExt;
        let script = format!(
            "@echo off\r\nsetlocal\r\nping -n 3 127.0.0.1 >nul\r\nif exist \"{old}\" del /f /q \"{old}\" >nul 2>&1\r\n:trymove\r\nmove /y \"{target}\" \"{old}\" >nul 2>&1\r\nif errorlevel 1 (\r\n  ping -n 2 127.0.0.1 >nul\r\n  goto trymove\r\n)\r\nmove /y \"{new}\" \"{target}\" >nul 2>&1\r\nif errorlevel 1 (\r\n  move /y \"{old}\" \"{target}\" >nul 2>&1\r\n  exit /b 1\r\n)\r\nstart \"\" \"{target}\"\r\n:cleanup\r\nping -n 2 127.0.0.1 >nul\r\ndel /f /q \"{old}\" >nul 2>&1\r\ndel /f /q \"%~f0\" >nul 2>&1\r\n",
            target = target.display(),
            new = new_path.display(),
            old = old_path.display()
        );
        let script_path = std::env::temp_dir().join("memo_box_update.cmd");
        std::fs::write(&script_path, script).map_err(|e| e.to_string())?;
        std::process::Command::new("cmd")
            .arg("/C")
            .arg(&script_path)
            .creation_flags(0x08000000)
            .spawn()
            .map_err(|e| e.to_string())?;
        let _ = app.emit("moyu-restarting", ());
        std::thread::sleep(Duration::from_millis(250));
        std::process::exit(0);
    }
    #[cfg(not(windows))]
    {
        let _ = app;
        let _ = old_path;
        Err(String::from("portable self-update is only supported on Windows"))
    }
}

fn toggle_window(app: &AppHandle) {
    if let Some(win) = app.get_webview_window("main") {
        let visible = win.is_visible().unwrap_or(false);
        if visible {
            let _ = app.emit("moyu-hidden", ());
            let _ = win.hide();
        } else {
            let _ = win.show();
            let _ = win.set_focus();
        }
    }
}

#[tauri::command]
fn hide_window(app: AppHandle) {
    let _ = app.emit("moyu-hidden", ());
    if let Some(win) = app.get_webview_window("main") {
        let _ = win.hide();
    }
}

#[tauri::command]
fn set_window_title(app: AppHandle, title: String) -> Result<(), String> {
    if let Some(win) = app.get_webview_window("main") {
        win.set_title(&title).map_err(|e| e.to_string())?;
    }
    Ok(())
}

fn build_tray(app: &tauri::App) -> tauri::Result<()> {
    let toggle = MenuItem::with_id(app, "toggle", "显示 / 隐藏 (Alt+T)", true, None::<&str>)?;
    let quit = MenuItem::with_id(app, "quit", "退出", true, None::<&str>)?;
    let menu = Menu::with_items(app, &[&toggle, &quit])?;
    let mut builder = TrayIconBuilder::with_id("memo-tray")
        .menu(&menu)
        .tooltip("MemoBox")
        .show_menu_on_left_click(false)
        .on_menu_event(|app, event| match event.id.as_ref() {
            "toggle" => toggle_window(app),
            "quit" => app.exit(0),
            _ => {}
        })
        .on_tray_icon_event(|tray, event| {
            if let TrayIconEvent::Click {
                button: MouseButton::Left,
                button_state: MouseButtonState::Up,
                ..
            } = event
            {
                toggle_window(tray.app_handle());
            }
        });
    if let Some(icon) = app.default_window_icon().cloned() {
        builder = builder.icon(icon);
    }
    builder.build(app)?;
    Ok(())
}

fn main() {
    tauri::Builder::default()
        .plugin(tauri_plugin_process::init())
        .plugin(
            tauri_plugin_global_shortcut::Builder::new()
                .with_handler(|app, shortcut, event| {
                    if event.state() == tauri_plugin_global_shortcut::ShortcutState::Pressed
                        && shortcut.matches(
                            tauri_plugin_global_shortcut::Modifiers::ALT,
                            tauri_plugin_global_shortcut::Code::KeyT,
                        )
                    {
                        toggle_window(app);
                    }
                })
                .build(),
        )
        .setup(|app| {
            app.global_shortcut().register(
                tauri_plugin_global_shortcut::Shortcut::new(
                    Some(tauri_plugin_global_shortcut::Modifiers::ALT),
                    tauri_plugin_global_shortcut::Code::KeyT,
                ),
            )?;
            let _ = build_tray(app);
            Ok(())
        })
        .invoke_handler(tauri::generate_handler![
            check_update,
            install_update,
            hide_window,
            set_window_title
        ])
        .run(tauri::generate_context!())
        .expect("error while running moyu-box");
}
