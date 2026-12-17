<div align="center">

[**English**](README.md) | [简体中文](README.zh-CN.md)

<img src="docs/icon.png" width="110" alt="MemoBox icon" />

# MemoBox

**A tiny translucent mini-game box tucked into the corner of your desktop**

[![License: MIT](https://img.shields.io/badge/License-MIT-f97316?style=flat-square)](LICENSE)
[![Platform](https://img.shields.io/badge/Platform-Windows%2010%20%2F%2011-3b82f6?style=flat-square)](#-download)
[![Version](https://img.shields.io/badge/dynamic/json?url=https://raw.githubusercontent.com/arthurleo24/memo-box/main/latest.json&query=$.version&label=Version&color=f97316&style=flat-square)](https://github.com/arthurleo24/memo-box/releases/latest)
[![10 Games](https://img.shields.io/badge/Games-14-10b981?style=flat-square)](#-14-mini-games)
[![Built with Tauri](https://img.shields.io/badge/Built%20with-Tauri%202-24c8db?style=flat-square)](https://tauri.app)

<img src="docs/banner.png" alt="MemoBox banner" width="860" />

</div>

## What is this

A **minimal, semi-transparent mini-game collection** that looks like an ordinary office utility: a **308 x 460** frosted-glass card that follows your system light/dark theme, wears a plain calculator icon, makes no sound, and works completely offline.

> Play for two minutes between tasks. When someone walks up, press **Alt+T** and the whole window vanishes; press again to bring it back. Games auto-pause when the window loses focus or is hidden, so you never come back to a Game Over.

---

## Download

Grab the latest build from **[Releases](https://github.com/arthurleo24/memo-box/releases/latest)**:

| File | Description |
|---|---|
| **MemoBox_1.8.0_portable.exe** | **Portable single executable — no installation, no registry, no admin. Double-click and play.** |

**Requirements:** Windows 10 / 11 (64-bit) with WebView2 (included in Windows 11, preinstalled on most Windows 10 machines).

**Auto-update without installers:** the portable exe checks `latest.json`, downloads the new portable exe, verifies its SHA-256, then swaps itself after exit and restarts in place.

---

## 14 Mini-Games

A row of monochrome line icons - hover to see the name. Pure rules, no IAP, no energy bars.

| | Game | How to play |
|---|---|---|
| 🐍 | **Snake** | Arrow keys / WASD to turn; Hard adds rocks every 50 points |
| 🔢 | **2048** | Arrow keys / WASD to merge tiles; Hard has more 4s and an extra tile every 8 moves |
| 💣 | **Minesweeper** | Left-click to dig (first click safe), right-click to flag; board grows 9×9 → 11×11 → 12×12 with rising mine density |
| 🧱 | **Breakout** | Mouse paddle, click to launch; each level adds rows, speed, shorter paddle; steel 2-hit bricks and moving bricks from mid levels |
| 🧩 | **Tetris** | Left/Right move, Up rotate, Down soft drop, Space hard drop; garbage rows from level 3 (Hard from level 2) |
| 🃏 | **Memory Match** | Easy 3×2 / Normal 4×3 / Hard 4×5; peek time shortens on harder tiers |
| ✈ | **Sky Shooter** | Auto-fire, Left/Right or A/D; enemies curve from level 3 and shoot back from level 6 |
| ⚫ | **Gomoku (vs AI)** | 9×9 / 11×11 / 13×13; hover ghost cursor and last-move marker; local α-β engine (Hard 6-ply) |
| 🐤 | **Flappy Bird** | Space / click to flap; Hard pipes sway after 10 points |
| 🔢 | **Sudoku** | Easy 4×4 / Normal 6×6 / Hard 9×9 with 50 blanks; every puzzle is guaranteed to have a unique solution |
| 📦 | **Sokoban** | 6 handcrafted levels per difficulty; after clearing all 6 the pack reshuffles into endless rounds |
| 🧩 | **Sliding Puzzle** | Easy 3×3 / Normal 4×4 / Hard 5×5 with deeper shuffles |
| 🔤 | **Word Builder** | Read the clue and build a 4-character Chinese idiom or 4-letter English word from shuffled tiles with decoys |
| 合 | **Character Merge** | Top shows a short poem or passage with orange target characters (or English words). Tap two tiles to merge a target character (some Hard targets use 3 parts); in English mode tap letters to spell the orange words. Wrong picks shake and clear; hints glow a correct set of tiles (2 / 2 / 1 per level); hints reset each level. **65 classic Chinese poems and 49 English lines**, endless shuffled levels |

---

## Preview

<div align="center">
<img src="docs/preview.png" alt="MemoBox preview" width="480" />
</div>

---

## Difficulty & endless levels

Before starting a game, pick **Easy / Normal / Hard** in the ready row (each game remembers its choice). All levels are **untimed** — difficulty comes from counts, decoys, and mechanics only. Restart retries the current level; "Play Again" returns to the ready screen.

- **Snake** — speed curves 180/140/100 ms; Hard spawns rocks every 50 points (max 8)
- **2048** — 4-tile chance 0% / 12% / 35%; Hard injects an extra tile every 8 moves and starts with a 4
- **Minesweeper** — board 9×9 (Lv1–2) → 11×11 (Lv3–4) → 12×12 (Lv5+); density 12% / 16% / 20%, +0.8% per level (cap 27%); Hard first click protects only that cell
- **Breakout** — ball speed +18% per level (cap 8.6), paddle shortest 42; rows grow every 2 levels (cap 8); steel 2-hit bricks from Lv4 (Hard Lv3)
- **Tetris** — drop 820/620/380 ms; garbage rows added on level-up from Lv3 (Hard Lv2)
- **Memory** — 3×2 / 4×3 / 4×5; mismatch peek 800 / 520 / 380 ms; endless rounds
- **Sky Shooter** — 5/3/2 lives; spawning and speed scale every 100 pts; curved enemies from Lv3, enemy bullets from Lv6
- **Gomoku** — 9/11/13 boards; Normal 3-ply, Hard 6-ply α-β search with open-four / broken-three threat evaluation
- **Flappy** — gap 145/118/90 → floor 74/64/54; speed +0.14 per level; Hard pipes sway after 10 points
- **Sudoku** — 4×4 (6 blanks) / 6×6 (18) / 9×9 (50 blanks, uniqueness-checked)
- **Sokoban** — 6 handcrafted levels per difficulty (BFS-verified); after clearing, **endless randomly generated levels** (reverse-pull generator, always solvable; Easy 2 boxes, Normal 2–3, Hard 3–4)
- **Sliding Puzzle** — 3×3 / 4×4 / 5×5 with 35 / 120 / 260 shuffles
- **Word Builder** — unchanged (4-slot idioms / 4-letter words, 2/4/6 decoys)
- **Character Merge** — Easy 3 targets + 1 decoy; Normal 5 targets + 3 decoys; Hard 7 targets (one 3-part) + 5 decoys + 1 hint. English: 3 shortest words, 5 words, all words + 1 decoy letter. 65 Chinese poems + 49 English lines

---

## Stealth essentials

| Action | Effect |
|---|---|
| **Panic key** | Default **Alt+T** (customizable in Settings: Alt+T / Alt+Q / Alt+M / Ctrl+Shift+X / Alt+Shift+M): hides the whole window and auto-pauses; press again to restore. Tray icon is the fallback |
| **Esc** | Hide window (or close an open dialog first) |
| **Space** | Pause / resume (in Flappy, Space flaps) |
| **R** | Restart the current level |
| **? button** | Rules card for the current game with difficulty details |
| **Favorites dock** | Only 6 pinned icons are visible by default; `⋯` opens the full 14-game list where you can pin any 7 (less conspicuous) |
| **Settings (gear)** | Start minimized to tray · Always on top · **Auto-hide on mouse leave** (optional; delay 0.3 / 0.6 / 1.0 / 1.5 / 2.0 s, pauses first) · Window opacity 55–100% · Theme (System / Light / Dark) · Panic key |
| Window loses focus | Running game pauses automatically, canvas shows a paused card, and the window fades to 72% of your chosen opacity |
| High scores | Saved per game **and per difficulty** |
| Tray icon | Left-click toggles visibility; right-click menu has Show/Hide and Quit |

- Fixed small size (308×460, canvas 264×264), frosted glass lets the window behind show through;
- Silent by default, no account, no pop-up ads, no registry writes; window title is always `MemoBox`;
- Calculator icon and `memo-box` process name keep it inconspicuous.

---

## Auto Update (GitHub Releases)

On launch, MemoBox checks `latest.json`:

1. If a newer release exists, an update dialog shows the new version and notes;
2. Click **Update now** -> downloads the new portable exe -> verifies SHA-256 -> replaces itself and restarts;
3. If there is no update or the network is unreachable, it **skips silently**;
4. Office intranets that block GitHub simply will not update there; the app keeps working, and it will pick up the update next time you are on a network with GitHub access.

<details>
<summary><b>Publishing a new version (maintainers)</b></summary>

1. Bump the version in `package.json`, `src-tauri/Cargo.toml`, `src-tauri/tauri.conf.json`, and `APP_VERSION` in `index.html`;
2. Build with the update signing key (exact commands are in [README.zh-CN.md](README.zh-CN.md)), producing the installer and `.sig`;
3. Run `python publish_update.py --github arthurleo24/memo-box "release notes"` to generate `latest.json`;
4. Run `release.ps1` or manually create a GitHub Release uploading the installer, `.sig`, `latest.json`, and portable exe;
5. Existing installs will offer the update on their next launch.

> The private signing key lives only at `~/.tauri/moyu-box.key` on the maintainer machine and is **never committed**. The public key is embedded in the client for signature verification.

</details>

---

## Changelog

See [CHANGELOG.md](CHANGELOG.md) for the full version history, or browse the [Releases](https://github.com/arthurleo24/memo-box/releases) page.

---

## Settings & stealth

Open the gear button in the HUD:/n/n- **Panic key**: pick Alt+T / Alt+Q / Alt+M / Ctrl+Shift+X / Alt+Shift+M; the app tries to register it immediately and reports if it is occupied (falls back to the previous key).
- **Always on top** and **Start minimized to tray** are stored in the app config folder (`settings.json`), applied by the Rust shell on launch.
- **Window opacity** and **Theme** (System / Light / Dark) are stored locally and applied instantly.
- **Mouse-leave auto-hide**: optional toggle plus delay select (0.3–2.0 s, default 0.6 s); hides and pauses the game after the pointer leaves the window.
- **Dock pins**: in the `⋯` all-games panel, click ☆ to pin/unpin a game in the top dock (3–7 pins).

---

## Build from source

```bash
npm install
npx tauri build --bundles nsis
```

The frontend is `index.html` at the repo root (mirrored to `dist/index.html` for Tauri), the shell lives in `src-tauri/`, and the update public key / endpoint are in `src-tauri/tauri.conf.json`.

## License

[MIT](LICENSE) Copyright (c) 2026 MemoBox Contributors

Issues, PRs, forks, skins, and new mini-games are welcome - if you like it, a star goes a long way.
