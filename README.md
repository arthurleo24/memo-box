<div align="center">

[**English**](README.md) | [简体中文](README.zh-CN.md)

<img src="docs/icon.png" width="110" alt="MemoBox icon" />

# MemoBox

**A tiny translucent mini-game box tucked into the corner of your desktop**

[![License: MIT](https://img.shields.io/badge/License-MIT-f97316?style=flat-square)](LICENSE)
[![Platform](https://img.shields.io/badge/Platform-Windows%2010%20%2F%2011-3b82f6?style=flat-square)](#-download)
[![Version](https://img.shields.io/badge/dynamic/json?url=https://raw.githubusercontent.com/arthurleo24/memo-box/main/latest.json&query=$.version&label=Version&color=f97316&style=flat-square)](https://github.com/arthurleo24/memo-box/releases/latest)
[![10 Games](https://img.shields.io/badge/Games-13-10b981?style=flat-square)](#-13-mini-games)
[![Built with Tauri](https://img.shields.io/badge/Built%20with-Tauri%202-24c8db?style=flat-square)](https://tauri.app)

<img src="docs/banner.png" alt="MemoBox banner" width="860" />

</div>

## What is this

A **minimal, semi-transparent mini-game collection** that looks like an ordinary office utility: a **308 x 396** frosted-glass card that follows your system light/dark theme, wears a plain calculator icon, makes no sound, and works completely offline.

> Play for two minutes between tasks. When someone walks up, press **Alt+T** and the whole window vanishes; press again to bring it back. Games auto-pause when the window loses focus or is hidden, so you never come back to a Game Over.

---

## Download

Grab the latest build from **[Releases](https://github.com/arthurleo24/memo-box/releases/latest)**:

| File | Description |
|---|---|
| **MemoBox_1.6.0_portable.exe** | **Portable single executable — no installation, no registry, no admin. Double-click and play.** |

**Requirements:** Windows 10 / 11 (64-bit) with WebView2 (included in Windows 11, preinstalled on most Windows 10 machines).

**Auto-update without installers:** the portable exe checks `latest.json`, downloads the new portable exe, verifies its SHA-256, then swaps itself after exit and restarts in place.

---

## 13 Mini-Games

A row of monochrome line icons - hover to see the name. Pure rules, no IAP, no energy bars.

| | Game | How to play |
|---|---|---|
| 🐍 | **Snake** | Arrow keys / WASD to turn; eat, grow, speed up each bite |
| 🔢 | **2048** | Arrow keys / WASD to merge tiles; keep going past 2048 |
| 💣 | **Minesweeper** | 9x9, left-click to dig (first click safe), right-click to flag |
| 🧱 | **Breakout** | Move the paddle with your mouse, click to launch; each level adds bricks, speed, and a shorter paddle |
| 🧩 | **Tetris** | Left/Right move, Up rotate, Down soft drop, Space hard drop; lines speed you up |
| 🃏 | **Memory Match** | 4x3 cards, flip pairs, count your moves |
| ✈ | **Sky Shooter** | Auto-fire, Left/Right or A/D to move, three lives |
| ⚫ | **Gomoku (vs AI)** | 9x9, you play black first, the AI blocks and attacks, five in a row wins |
| 🐤 | **Flappy Bird** | Space / click to flap through the pipes |
| 🔢 | **Sudoku 4x4** | Click a cell and press 1-4; conflicts are flagged |

---

## Preview

<div align="center">
<img src="docs/preview.png" alt="MemoBox preview" width="480" />
</div>

---

## Difficulty & endless levels

Before starting a game, pick **Easy / Normal / Hard** right in the ready row (choice is remembered per game).

- Breakout: endless levels — more rows, faster ball, shorter paddle each level
- Minesweeper: clear the board to advance; every level adds more mines
- Tetris: level rises every 10 lines, drop speed keeps increasing
- Sky Shooter: waves speed up every 100 points
- Flappy Bird: every 5 pipes shrink the gap and speed up pipes
- Gomoku: Easy AI sometimes plays loose; Hard AI punishes mistakes; win to raise the level
- Memory: Easy 3×2, Normal 4×3, Hard 4×4, rounds keep coming
- Sudoku: 4×4 / 6×6 / 9×9 with 6 / 14 / 34 blanks; endless new puzzles
- Sliding Puzzle: 3×3 / 4×4 / 5×5 with increasing shuffle; endless rounds
- Sokoban: 6 handcrafted levels per difficulty (18 total, all solver-verified); Snake & 2048: score-chasing endless runs

---

## Stealth essentials

| Action | Effect |
|---|---|
| **Alt+T** | Global shortcut: hide the entire window / press again to restore (auto-pauses before hiding) |
| **Esc** | Hide window |
| **Space** | Pause / resume (in Flappy, Space flaps) |
| **R** | Restart the current game |
| **Tray icon** | Left-click toggles visibility; right-click menu has Show/Hide and Quit as a fallback |
| Window loses focus | Running game pauses automatically |
| Theme change | Follows Windows light/dark automatically; board palettes switch too |
| Language | Built-in English / 简体中文 toggle (button in the HUD), follows system language on first launch; window title switches too |

- Fixed small size, frosted glass lets the window behind show through;
- Silent by default, no account, no pop-up ads, high scores stay local;
- Calculator icon and `memo-box` taskbar name keep it inconspicuous.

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

## Build from source

```bash
npm install
npx tauri build --bundles nsis
```

The frontend is `index.html` at the repo root (mirrored to `dist/index.html` for Tauri), the shell lives in `src-tauri/`, and the update public key / endpoint are in `src-tauri/tauri.conf.json`.

## License

[MIT](LICENSE) Copyright (c) 2026 MemoBox Contributors

Issues, PRs, forks, skins, and new mini-games are welcome - if you like it, a star goes a long way.
