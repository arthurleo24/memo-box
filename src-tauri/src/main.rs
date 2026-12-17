#![cfg_attr(not(debug_assertions), windows_subsystem = "windows")]

use sha2::{Digest, Sha256};
use std::path::PathBuf;
use std::time::Duration;
use tauri::menu::{Menu, MenuItem};
use tauri::tray::{MouseButton, MouseButtonState, TrayIconBuilder, TrayIconEvent};
use tauri::{AppHandle, Emitter, Manager};
use tauri_plugin_global_shortcut::{Code, GlobalShortcutExt, Modifiers, Shortcut, ShortcutState};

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


/* ---------- 本机设置（老板键 / 置顶 / 启动最小化） ---------- */
fn panic_shortcut(key: &str) -> Option<Shortcut> {
    match key {
        "Alt+T" => Some(Shortcut::new(Some(Modifiers::ALT), Code::KeyT)),
        "Alt+Q" => Some(Shortcut::new(Some(Modifiers::ALT), Code::KeyQ)),
        "Alt+M" => Some(Shortcut::new(Some(Modifiers::ALT), Code::KeyM)),
        "Ctrl+Shift+X" => Some(Shortcut::new(Some(Modifiers::CONTROL | Modifiers::SHIFT), Code::KeyX)),
        "Alt+Shift+M" => Some(Shortcut::new(Some(Modifiers::ALT | Modifiers::SHIFT), Code::KeyM)),
        _ => None,
    }
}

fn settings_file(app: &AppHandle) -> PathBuf {
    let dir = app.path().app_config_dir().unwrap_or_else(|_| std::env::temp_dir());
    let _ = std::fs::create_dir_all(&dir);
    dir.join("settings.json")
}

fn load_settings(app: &AppHandle) -> serde_json::Value {
    let path = settings_file(app);
    std::fs::read_to_string(path)
        .ok()
        .and_then(|s| serde_json::from_str::<serde_json::Value>(&s).ok())
        .unwrap_or_else(|| serde_json::json!({}))
}

fn save_settings(app: &AppHandle, v: &serde_json::Value) {
    let _ = std::fs::write(settings_file(app), serde_json::to_string_pretty(v).unwrap_or_default());
}

#[tauri::command]
fn get_settings(app: AppHandle) -> serde_json::Value {
    let s = load_settings(&app);
    let key = s.get("panic_key").and_then(|x| x.as_str()).unwrap_or("Alt+T");
    serde_json::json!({
        "panic_key": key,
        "always_on_top": s.get("always_on_top").and_then(|x| x.as_bool()).unwrap_or(false),
        "start_minimized": s.get("start_minimized").and_then(|x| x.as_bool()).unwrap_or(false)
    })
}

#[tauri::command]
fn set_panic_key(app: AppHandle, key: String) -> Result<(), String> {
    let new_sc = panic_shortcut(&key).ok_or_else(|| String::from("unsupported key"))?;
    let mut s = load_settings(&app);
    let old_key = s.get("panic_key").and_then(|x| x.as_str()).unwrap_or("Alt+T").to_string();
    let gs = app.global_shortcut();
    gs.unregister_all().map_err(|e| e.to_string())?;
    if let Err(e) = gs.register(new_sc) {
        if let Some(old) = panic_shortcut(&old_key) {
            let _ = gs.register(old);
        }
        return Err(format!("register failed: {e}"));
    }
    s["panic_key"] = serde_json::json!(key);
    save_settings(&app, &s);
    Ok(())
}

#[tauri::command]
fn set_always_on_top(app: AppHandle, enabled: bool) -> Result<(), String> {
    if let Some(win) = app.get_webview_window("main") {
        win.set_always_on_top(enabled).map_err(|e| e.to_string())?;
    }
    let mut s = load_settings(&app);
    s["always_on_top"] = serde_json::json!(enabled);
    save_settings(&app, &s);
    Ok(())
}

#[tauri::command]
fn set_start_minimized(app: AppHandle, enabled: bool) -> Result<(), String> {
    let mut s = load_settings(&app);
    s["start_minimized"] = serde_json::json!(enabled);
    save_settings(&app, &s);
    Ok(())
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
    let toggle = MenuItem::with_id(app, "toggle", "显示 / 隐藏", true, None::<&str>)?;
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
                .with_handler(|app, _shortcut, event| {
                    if event.state() == ShortcutState::Pressed {
                        toggle_window(app);
                    }
                })
                .build(),
        )
        .setup(|app| {
            let handle: AppHandle = app.handle().clone();
            let mut s = load_settings(&handle);
            let saved_key = s
                .get("panic_key")
                .and_then(|x| x.as_str())
                .unwrap_or("Alt+T")
                .to_string();
            let sc = panic_shortcut(&saved_key)
                .unwrap_or_else(|| panic_shortcut("Alt+T").unwrap());
            if app.global_shortcut().register(sc).is_err() {
                if let Some(fallback) = panic_shortcut("Alt+T") {
                    let _ = app.global_shortcut().register(fallback);
                }
                if saved_key != "Alt+T" {
                    s["panic_key"] = serde_json::json!("Alt+T");
                    save_settings(&handle, &s);
                }
            }
            let _ = build_tray(app);
            if let Some(win) = handle.get_webview_window("main") {
                if s.get("always_on_top").and_then(|x| x.as_bool()).unwrap_or(false) {
                    let _ = win.set_always_on_top(true);
                }
                if s.get("start_minimized").and_then(|x| x.as_bool()).unwrap_or(false) {
                    let _ = win.hide();
                }
            }
            Ok(())
        })
        .invoke_handler(tauri::generate_handler![
            check_update,
            install_update,
            hide_window,
            set_window_title,
            get_settings,
            set_panic_key,
            set_always_on_top,
            set_start_minimized
        ])
        .run(tauri::generate_context!())
        .expect("error while running moyu-box");
}
