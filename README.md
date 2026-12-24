<div align="center">

[**English**](README.md) | [简体中文](README.zh-CN.md)

<img src="docs/icon.png" width="96" alt="MemoBox icon" />

# MemoBox

**A tiny stealth mini-game box for your desktop.**

[![License: MIT](https://img.shields.io/badge/License-MIT-f97316?style=flat-square)](LICENSE)
[![Platform](https://img.shields.io/badge/Platform-Windows%2010%20%2F%2011-3b82f6?style=flat-square)](#download)
[![Version](https://img.shields.io/badge/dynamic/json?url=https://raw.githubusercontent.com/arthurleo24/memo-box/main/latest.json&query=$.version&label=Version&color=f97316&style=flat-square)](https://github.com/arthurleo24/memo-box/releases/latest)
[![Games](https://img.shields.io/badge/Games-16-10b981?style=flat-square)](#the-16-mini-games)
[![Portable](https://img.shields.io/badge/Portable-single%20exe%20%C2%B7%209.3%20MB-8b5cf6?style=flat-square)](#download)
[![Built with Tauri](https://img.shields.io/badge/Built%20with-Tauri%202-24c8db?style=flat-square)](https://tauri.app)

<img src="docs/banner-en.png" alt="MemoBox — a tiny stealth mini-game box for your desktop" width="880" />

</div>

## What is MemoBox?

MemoBox is a **308 × 460 frosted-glass mini-game card** that sits quietly in the corner of your desktop and looks like an ordinary office utility. It packs **16 complete mini-games** — each with multiple difficulties (plus a 4th "Hell" tier for Number Code) and endless levels — into a single ~9 MB portable executable.

> **The one-minute pitch:** play for two minutes between tasks. Move the pointer off the window and it hides itself — **paused, with your exact progress kept**. Someone walks up? Press **Alt+T** and the whole window vanishes; press again and you are right back at the same move. Games auto-pause whenever the window loses focus, so you never come back to a *Game Over*.

### Highlights

- **16 games, 3 difficulties each (plus a 4th "Hell" tier for Number Code)** — Snake, 2048, Minesweeper, Breakout, Tetris, Memory Match, Sky Shooter, Gomoku vs AI, Flappy Bird, Sudoku, Sokoban, Sliding Puzzle, Word Builder, Character Merge, Number Code and Bottle Memory.
- **Quiet by design** — no sound, no ads, no account, no pop-ups; plays fully offline; the title bar always reads `MemoBox` and the icon is a plain calculator.
- **Stealth that never costs you a run** — turn on *Auto-hide on mouse leave* (0.3–2.0 s delay) and the window hides the moment your pointer leaves, pausing the game first so **not a single move is lost**. Prefer a manual exit? A global panic key (default `Alt+T`, five presets), `Esc` to hide, window opacity 55–100%, always-on-top and start-minimized-to-tray.
- **Looks like it belongs** — a frosted-glass card that follows your system light / dark theme, a slim dock with 6 pinned games + `⋯`, and a fully bilingual UI (**English / 中文**) with one-click switching.
- **No installation** — one portable `.exe`: no setup, no registry writes, no admin rights. It updates itself in place after verifying the SHA-256.

---

## Screenshots

<div align="center">
<img src="docs/showcase-en.png" alt="MemoBox screenshots — English UI" width="860" />
</div>

<details>
<summary><b>Every screen has a 中文 version too — click to preview</b></summary>
<br />
<div align="center">
<img src="docs/showcase-zh.png" alt="MemoBox 中文界面截图" width="860" />
</div>
</details>

---

## Download

| Source | Link | Best for |
|---|---|---|
| **Tencent COS** (recommended) | **[MemoBox_1.10.1_portable.exe](https://memobox-0224-1363372533.cos.ap-shanghai.myqcloud.com/memo/MemoBox_1.10.1_portable.exe)** | Mainland China — fast direct download, and the primary update source |
| **GitHub Releases** | [Latest release](https://github.com/arthurleo24/memo-box/releases/latest) | Mirror, release notes & version history |
| **itch.io** | [arthurleo24.itch.io/memo-box](https://arthurleo24.itch.io/memo-box) | Game page — screenshots, details and downloads for indie-game players |

**Requirements:** Windows 10 / 11 (64-bit) with WebView2 — built into Windows 11 and preinstalled on most Windows 10 machines.  
**Size:** 9.28 MB, single portable executable.  
**First launch:** the build is not code-signed, so SmartScreen may say *"Windows protected your PC"* → **More info → Run anyway**.

<details>
<summary><b>What exactly gets installed?</b></summary>

Nothing. MemoBox is a single `.exe`. It writes no registry keys and needs no admin rights. The only things it creates are its own `settings.json` in the Tauri app-config folder and a few `localStorage` keys inside the embedded WebView. Delete the exe and it is gone.

</details>

---

## The 16 mini-games

Every game is **untimed** — difficulty comes from counts, decoys, mechanics and speed only. Pick **Easy / Normal / Hard** before starting (Number Code also has **Hell**); each game remembers its own choice, and high scores are stored per game *and* per difficulty.

| # | Game | How it plays | Difficulty differences |
|---|---|---|---|
| 1 | 🐍 **Snake** | Arrow keys / WASD to turn | Speed 180 / 140 / 100 ms; Hard spawns rocks every 50 pts (max 8) |
| 2 | 🔢 **2048** | Slide & merge tiles, with slide / merge / pop animations | 4-spawn chance 0 / 12 / 35%; Hard injects an extra tile every 8 moves |
| 3 | 💣 **Minesweeper** | Left-click dig (first click safe), right-click flag, double-click or middle-click a number to chord-reveal neighbours | Board 9×9 → 11×11 → 12×12; mine density 12 / 16 / 20% (+0.8% per level, cap 27%) |
| 4 | 🧱 **Breakout** | Mouse paddle, click to launch; steel bricks take two hits | Faster ball, more rows and a shorter paddle each level; moving bricks from mid levels |
| 5 | 🧩 **Tetris** | ←→ move, ↑ rotate, ↓ soft drop, Space hard drop, `C` or click HOLD to hold a piece, with landing ghost | Drop speed 820 / 620 / 380 ms; garbage rows from Lv3 (Hard Lv2) |
| 6 | 🃏 **Memory Match** | Flip cards to find pairs; endless rounds | 3×2 / 4×3 / 4×5 grids; mismatch peek 800 / 520 / 380 ms |
| 7 | ✈ **Sky Shooter** | Auto-fire; ←→ or A/D to dodge | 5 / 3 / 2 lives; curving enemies from Lv3, enemy bullets from Lv6 |
| 8 | ⚫ **Gomoku vs AI** | Click to place; you are black and move first | 9 / 11 / 13 boards; local α-β engine (Normal 3-ply, Hard 6-ply); ghost cursor & last-move dot |
| 9 | 🐤 **Flappy Bird** | Space / click to flap | Gap 145 / 118 / 90; Hard pipes sway after 10 points |
| 10 | 🔢 **Sudoku** | Click a cell and type 1–9; unique solution per puzzle; `N` or the Notes button toggles candidate notes | 4×4 (6 blanks) / 6×6 (18 blanks) / 9×9 (50 blanks) |
| 11 | 📦 **Sokoban** | Push boxes onto targets; `R` restarts the level | 6 handcrafted levels per difficulty, then **endless randomly generated, always-solvable levels** |
| 12 | 🧩 **Sliding Puzzle** | Click a tile or use the arrow keys | 3×3 / 4×4 / 5×5 with 35 / 120 / 260 shuffles |
| 13 | 🔤 **Word Builder** | Fill 4 slots from shuffled tiles — 4-character idioms / 4-letter English words | 2 / 4 / 6 decoy tiles |
| 14 | 合 **Character Merge** | **中文:** merge tiles into the orange target characters of a classic poem or passage. **English (Word Hunt):** spell the orange words of a line from letter tiles | CN: 3 / 5 / 7 targets (Hard includes 3-part characters) · EN: 3 shortest / 5 / all words · hints 2 / 2 / 1 per level · **65 Chinese poems + 49 English lines**, endless |
| 15 | 🔐 **Number Code** | Crack a 4-digit code from `A/B` clues — A = digit and spot right, B = digit right but wrong spot (`1A1B` etc.). Enter digits with the on-canvas keypad or the physical keyboard (0–9, Backspace, Enter); the guess history keeps a 5-row viewport over the full log and scrolls with the mouse wheel, ↑/↓, PageUp/PageDown, Home/End or touch drag | Easy: 0–5, no repeats, 6 tries (base 250) · Normal: 0–9, no repeats, 8 tries (350) · Hard: 0–9, repeats allowed, 9 tries (450) · **Hell: 0–9, repeats allowed, 28 tries (base 600) — reports ONLY the exact digit+position count, never B or which spots** (`1234` vs `1243` → 2 correct; `3344` vs `4433` → 0; `3344` vs `3435` → 1); score per level = base − 20 × (guesses − 1), min 50, endless levels |
| 16 | 🍶 **Bottle Memory** | Bottom shelf shows N colored bottles briefly (thin progress bar), then a wooden cover drops. The shuffled top row is rearranged by tapping two bottles to swap (arc animation) and tapping Check; a wrong order costs one life and reveals the answer | Easy: 4 bottles / 5 lives / 2.0 s · Normal: 4→5 bottles from Lv5 / 3 lives / 1.5 s · Hard: 5→6 bottles from Lv4 / 2 lives / 1.1 s; peek time drops 0.1 s every 5 / 4 / 3 levels; score = bottles × 20 + swap bonus (+10 per swap saved under n−1) |

---

## Stealth & controls

| Action | What happens |
|---|---|
| **Panic key** (default `Alt+T`) | The whole window hides and the running game pauses. Press again to bring it back exactly as you left it. Presets: `Alt+T`, `Alt+Q`, `Alt+M`, `Ctrl+Shift+X`, `Alt+Shift+M` — a key that is already taken is rejected and the previous one is restored |
| **Esc** | Closes an open dialog first; otherwise hides the window |
| **Space** | Pause / resume (in Flappy Bird: flap) |
| **R** | Restart the current level |
| **?** | Rules and difficulty card for the current game |
| **Tray icon** | Left-click toggles the window; right-click → Show / Hide · Quit — the fallback whenever a shortcut is unavailable |
| **Mouse leaves the window** (optional) | With *Auto-hide on mouse leave* enabled, the game pauses first — progress stays exactly where it was — and the window hides after the chosen delay (0.3–2.0 s). Restore it with the panic key or the tray, then press Space / Resume and carry on from the same move |
| **Window loses focus** | The game pauses automatically, a paused card appears, and the window fades to 72% of your chosen opacity |

### Settings (gear icon)

<div align="center">
<img src="docs/settings-en.png" alt="MemoBox settings panel" width="250" />
</div>

- **Panic key** — five presets, applied live.
- **Always on top** and **Start minimized to tray** — persisted by the Rust shell in `settings.json`.
- **Auto-hide on mouse leave** — optional and off by default; the headline stealth move: it pauses first (**progress intact**), then hides after the selected delay (**0.3 / 0.6 / 1.0 / 1.5 / 2.0 s**, default 0.6 s). Restore with the panic key or the tray and keep playing from the same spot.
- **Window opacity** — 55% to 100%.
- **Theme** — System / Light / Dark.
- **Dock pins** — the dock shows 6 pinned games plus `⋯`; open `⋯` to see all 16 and pin or unpin any game (keep 3–7 for the most inconspicuous look).
- **Bilingual UI** — the `EN / 中文` button in the HUD switches the entire app instantly.

Other quiet details: fixed **308 × 460** window (canvas 264 × 264), no sound at all, binary named `memo-box.exe`, and a title bar that always reads `MemoBox`.

---

## Auto-update

On launch, MemoBox looks for `latest.json` — **Tencent COS first** (fast inside mainland China), **GitHub Releases as a fallback**:

1. On launch — and periodically while running (a silent check every 12 hours) — if a newer version exists, an update card shows the version and line-by-line notes when you are not mid-game or in another dialog. Clicking **Later** snoozes that version for 24 hours;
2. **Update now** downloads the new portable exe, verifies its **SHA-256**, swaps itself out after exit and restarts in place;
3. No update, or no network? It skips silently — the app never nags and works fully offline;
4. Settings, pinned games, difficulties and high scores survive the update.

<details>
<summary><b>Publishing a new version (maintainers)</b></summary>

1. Bump the version in `package.json`, `src-tauri/Cargo.toml`, `src-tauri/tauri.conf.json`, and `APP_VERSION` in `index.html` (mirror it to `dist/index.html`).
2. Build the portable exe:
   ```powershell
   CI=true; npx tauri build --no-bundle
   ```
3. Generate the manifest and portable copy:
   ```bash
   python publish_update.py https://memobox-0224-1363372533.cos.ap-shanghai.myqcloud.com/memo "release notes"
   ```
4. Upload to Tencent COS (credentials are read from `~/.memo_box/cos.json`, never committed) and verify from the public URL:
   ```bash
   python deploy_cos.py
   ```
5. Mirror the release on GitHub — tag `v<version>` and upload `MemoBox_<version>_portable.exe` plus `latest.json` (`release.ps1` automates this step with `gh`).

</details>

---

## Build from source

```bash
# prerequisites: Node.js 18+, Rust (stable), Tauri 2 CLI, WebView2
npm install
npx tauri build --no-bundle
npm test    # Headless Edge assertion suite (48 checks: Hell rules, notes, chording, hold, update UX)
```

The output is `src-tauri/target/release/memo-box.exe`. The entire frontend — all 16 games, HUD, settings and i18n — lives in the single root file `index.html` (mirrored to `dist/index.html` for Tauri), and the Rust shell lives in `src-tauri/`.

| Path | Purpose |
|---|---|
| `index.html` / `dist/index.html` | Frontend: 16 games, HUD, settings, i18n (中 / EN) |
| `src-tauri/src/main.rs` | Tauri shell: tray, global shortcut, hide logic, settings, update check & self-replace |
| `publish_update.py` · `deploy_cos.py` · `release.ps1` | Release tooling: manifest, COS upload, GitHub release |
| `tests/headless_tests.py` | Headless Edge assertion tests (`npm test`) |
| `docs/` | Banner, showcase and settings images used in these READMEs |

---

## FAQ

**Is it safe? Does it phone home?**  
No account, no telemetry, no ads, no analytics. The only network request is the update check, and it fails silently. The source is fully open (MIT).

**Does hiding remove it from the taskbar and Alt+Tab?**  
Yes — the window is hidden through the OS, not just moved off-screen, and it comes back with the panic key or the tray icon.

**What happens to my game if someone walks up mid-run?**  
Nothing is lost. Whether you hide with the panic key, `Esc`, mouse-leave auto-hide or simply alt-tab away, the game freezes at the exact move, square or line. Bring the window back, press **Space** (or *Resume*) and continue from there — the same progress, score and board.

**Will it leave anything behind?**  
No registry writes, no installer, no services. Settings live in one `settings.json` inside the app-config folder; delete the exe and that folder to remove it completely.

**Why does SmartScreen warn on first launch?**  
The build is not code-signed (certificates are a recurring cost for a free hobby project). Click **More info → Run anyway**.

**Does it run on macOS or Linux?**  
Not today — only Windows 10 / 11 builds are published. The stack (Tauri 2 + a single HTML file) is cross-platform, so a community port is feasible; the Windows-specific parts are the self-replacing updater and the tray / window-visibility polish.

**Can I add a game or reskin it?**  
Yes — fork it, add a draw / handler pair in `index.html` and an entry in the dock. PRs, skins, new games and translations are welcome.

---

## Changelog & license

Full history: [CHANGELOG.md](CHANGELOG.md) · Releases: [github.com/arthurleo24/memo-box/releases](https://github.com/arthurleo24/memo-box/releases)

[MIT](LICENSE) © 2026 MemoBox Contributors

If MemoBox makes your workday a little more bearable, a ⭐ goes a long way.
