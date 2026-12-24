# Changelog / 更新历史

All notable changes to MemoBox are documented here.  
Each entry also corresponds to a GitHub Release with downloadable assets.

## v1.10.1 — 2026-12-24

### English
- **Hell mode: 28 tries (base 600)** — Monte Carlo simulation (50,000 games of single-position coordinate probing) showed a 4-digit exact-match-only code averages 19.3 tries for a human solver (~58% win rate at 20 tries). Bumped tries to 28 (~95% win rate for practiced solvers) while keeping base score 600; rules card and hints updated.
- **Feature discovery hints** — Ready-state hint lines for Sudoku notes, Minesweeper chording and Tetris hold now show a small orange NEW badge with the shortcut highlighted; the badge disappears automatically once you use that feature (persisted in `localStorage`).
- **Periodic update checks** — MemoBox re-checks silently every 12 hours while left running (local check every minute) and defers the prompt until you are not mid-game or in another dialog. Clicking **Later** snoozes the same version for 24 hours.
- **Update card notes layout** — Notes area now uses left-aligned text with a 108px scrollable region (`overflow-y: auto`) instead of a hard 80px clip, so multi-line `• ` bullet notes never get silently cut off.
- **GitHub Actions release pipeline & auto notes** — New `.github/workflows/release.yml` triggered by `v*` tags: runs headless tests, builds the Windows portable exe, generates `latest.json` (notes extracted from CHANGELOG via `publish_update.py ... auto --max-lines`), creates/updates the GitHub Release and uploads to Tencent COS (`deploy_cos.py` with public SHA-256 verification). `publish_update.py` now defaults to the COS base URL and supports `auto` notes.

### 中文
- **地狱机会增至 28 次**：5 万局「逐位探测」蒙特卡洛模拟显示，只报正确个数时人类平均需 19.3 步解出（原 20 次通关率仅约 58%）。现调整为 **28 次机会、基础分仍为 600**（熟练方法通关率约 95%），规则卡与提示已同步。
- **新功能引导提示**：数独笔记、扫雷双击展开、俄罗斯方块暂存准备态提示新增橙色「新」小胶囊与高亮快捷键；每用一次该新功能后提示自动恢复常规样式（记录保存在本地）。
- **定时静默检查更新**：长时间挂着不关软件也会每 12 小时静默联网检查一次（每分钟检查本地条件）；正在对局或开着其他弹窗时不弹窗，等暂停/回到准备态再提示；点「稍后」后同一版本 24 小时内不再自动打扰。
- **更新弹窗左对齐与滚动**：更新说明改为左对齐（配 `•` 列表圆点对齐整齐），高度上限放宽到 108px 且超出可滚动，不再静默截断长公告。
- **云端自动发版与自动公告**：新增 `.github/workflows/release.yml`（推 `v*` tag 自动跑测试、构建、生成 `latest.json`、发 GitHub Release 并上传腾讯云 COS）；`publish_update.py` 支持 `auto` 自动从 CHANGELOG 提取公告并默认 COS 地址。

## v1.10.0 — 2026-12-24

### English
- **Number Code — new "Hell" difficulty** — Digits 0–9 with repeats allowed, 20 guesses per code, base score 600. Only the count of exact matches (right digit AND right position) is reported — no B count and no hint about which positions matched. Rule card includes worked examples (`1234` vs `1243` → 2 correct; `3344` vs `4433` → 0 correct; `3344` vs `3435` → 1 correct). History capsules show the exact-match count centered.
- **Sudoku — candidate notes mode** — Press `N` or tap the on-canvas **Notes / 笔记** toggle (works both before starting and mid-game; selection is kept across restarts) to pencil in 1–9 candidates. Placing a correct digit or clearing a cell automatically prunes the placed digit from peers' notes, and notes are cleared on placement. Deleting or editing entries now recalculates the score from the board so scores can no longer be farmed by repeated edits.
- **Minesweeper — quick chord** — Double-click or middle-click an open number cell to reveal all unflagged neighbours when the flag count matches (chording into a mine or triggering a win is handled cleanly).
- **Tetris — hold piece & landing polish** — Press `C` or click the HOLD box to hold/swap the current piece (once per drop, orange border shows hold availability, hold timer resets cleanly); a landing ghost piece shows where the current piece will drop. `Ctrl`/`Cmd` shortcuts no longer trigger in-game hotkeys.
- **Polish & engineering** — Localized hints and rule cards for all new features (including `Ctrl`/`Cmd` guard and fixed clipped status hints); added a `window.__moyu` test hook and a reproducible headless Edge test suite (`tests/headless_tests.py`, `npm test`) covering 37 assertions.

### 中文
- **数字密码新增第 4 档「地狱」难度** —— 0–9 可重复，每题 20 次机会，基础分 600。只提示「数字和位置均正确」的个数，不报 B、也不告诉你是哪几位对。规则卡内置示例（`1234` 猜 `1243` → 2 个正确；`3344` 猜 `4433` → 0 个正确；`3344` 猜 `3435` → 1 个正确），历史胶囊居中显示「N 个正确」。
- **数独新增候选「笔记」模式** —— 按 `N` 或点画布上的「笔记」按钮（开局前和游戏中均可切换，重开/换关保留选择），用 1–9 在格内记录候选小字；填入或擦除数字时自动清理关联候选/当前候选。修复了反复填删数字可刷高分的计分漏洞，改为按盘面实际已填格实时计分。
- **扫雷新增双击 / 中键快速展开（chord）** —— 在已翻开的数字格上双击或按鼠标中键，当周围旗帜数等于数字时一键展开其余未插旗邻格；踩雷或触发过关均能正确处理（修复了局部变量遮蔽 `t()` 导致的异常）。
- **俄罗斯方块新增暂存（HOLD）与落点幽灵优化** —— 按 `C` 或点击左上角 HOLD 框即可暂存/交换当前方块（每次下落限一次，橙色描边表示可暂存，切换后重置下落计时），并显示落点幽灵轮廓；`Ctrl`/`Cmd` 组合键不再误触游戏内快捷键。
- **细节与工程化** —— 补齐全部新功能的中英提示与规则说明，精简超宽状态栏提示避免截断；新增 `window.__moyu` 测试钩子与可复现的无头 Edge 测试脚本（`tests/headless_tests.py`，运行 `npm test`），共 37 条断言。

## v1.9.0 — 2026-12-18

### English
- **New 15th game: Number Code (数字密码)** — a 4-digit Bulls & Cows puzzle. Guess 4 digits and get `aAbB` feedback (A = digit and spot correct; B = digit correct, wrong spot); crack the code (4A0B) to clear a level and get a new one, run out of tries and the run ends. Easy: 0–5 no repeats, 6 tries, base 250 · Normal: 0–9 no repeats, 8 tries, base 350 · Hard: 0–9 repeats allowed, 9 tries, base 450. Score per level = base − 20 × (guesses used − 1), min 50, endless levels, best per difficulty. On-canvas keypad (1–9, ⌫, 0, ✓) plus physical keyboard (0–9, Backspace, Enter); duplicate guesses don't cost a try; duplicate digits rejected on Easy/Normal. The on-canvas legend spells out the rule in full ("A digit & spot right · B digit right, spot wrong" / "A 数字和位置都对 · B 数字对但位置不对"). **Scrollable history**: the list keeps a 5-row viewport over the full guess log — mouse wheel, ↑/↓ (1 row), PageUp/PageDown (5 rows), Home/End, or touch drag scroll it; a slim scrollbar and edge fades appear only when there are more than 5 guesses; a new guess (or restarting / switching level) snaps back to the newest row.
- **New 16th game: Bottle Memory (瓶瓶记忆)** — the bottom shelf shows N colored bottles briefly (thin progress bar), then a wooden cover drops. The same bottles appear on the top row shuffled (always at least 2 mismatches); tap two bottles to swap (arc animation), then tap Check. All matching clears the level; a miss costs 1 life and reveals the answer. Easy: 4 bottles / 5 lives / 2.0 s · Normal: 4→5 bottles from Lv5 / 3 lives / 1.5 s · Hard: 5→6 bottles from Lv4 / 2 lives / 1.1 s; peek time drops 0.1 s every 5/4/3 levels (floors 1.3 / 0.9 / 0.6 s). Score = bottles × 20 + swap bonus (+10 per swap saved under n−1). Six bottle colors each carry a distinct label symbol; light/dark aware.
- **Stealth-first integration**: both games are added to the `⋯` all-games panel only (default dock stays at 6 icons; pin them yourself if you want). No sound, no popups; ready screens are static. Pausing, losing focus, hiding (panic key / Esc / mouse-leave auto-hide) keeps full state; for Bottle Memory, pausing during the peek phase replays the full peek on resume instead of losing time. Space still pauses/resumes, `R` restarts the level, `?` shows bilingual rules cards.
- Bilingual UI strings and rule cards added; `allGames` panel now lists 16 games; 49 automated assertions pass (feedback edge cases with repeats, win/fail flows, swap/confirm/check, pause/resume, difficulty boundaries).

### 中文
- **新增第 15 款「数字密码」**：4 位猜数字（Bulls & Cows）。输入 4 位数字，反馈 `A/B`（A = 位置和数字都对；B = 数字对但位置不对）；猜中 4A0B 过关换新密码，机会用完本局结束。简单 0–5 不重复 · 6 次机会 · 基础 250；普通 0–9 不重复 · 8 次 · 350；困难 0–9 可重复 · 9 次 · 450。每关得分 = 基础分 − 20×(已猜次数−1)，最低 50；无尽关卡，最高分按难度分存。画布数字键盘（1–9、⌫、0、✓）+ 实体键盘（0–9、Backspace、Enter）；已猜过的组合不扣次数；简单/普通拒绝重复数字输入。画布图例写全规则（「A 数字和位置都对 · B 数字对但位置不对」）。**历史记录可滚动**：列表固定 5 行视口、底层保留完整猜测记录——鼠标滚轮、↑/↓（1 行）、PageUp/PageDown（5 行）、Home/End 或触屏拖动都能翻；超过 5 条时才显示细滚动条和上下渐隐；提交新猜测 / 重开 / 换关自动回到最新一条。
- **新增第 16 款「瓶瓶记忆」**：下方 N 个不同颜色的瓶子展示一小会儿（细进度条）后被木板盖住，上方出现同套颜色、打乱顺序的瓶子（保证至少 2 个位置不同）；点两瓶交换（弧线动画），点「确认」判定：全对过关，不对扣 1 条命并亮出答案。简单 4 瓶 / 5 命 / 2.0 s；普通 4→5 瓶（第 5 关起）/ 3 命 / 1.5 s；困难 5→6 瓶（第 4 关起）/ 2 命 / 1.1 s；展示时间每 5/4/3 关 −0.1 s（下限 1.3 / 0.9 / 0.6 s）。过关得分 = 瓶数×20 + 省步奖励（少于 n−1 次交换，每少一次 +10）。6 种瓶色各配一个瓶贴符号；深浅主题适配。
- **隐蔽优先的接入**：两款新游戏默认只出现在 `⋯` 全部游戏面板里（顶部快捷栏仍只显示 6 个固定图标，想用可自行 ☆ 固定）；无声、无弹窗，准备态为静态画面。暂停、失焦、老板键/Esc/鼠标移出隐藏都会完整保留状态；瓶瓶记忆在「记忆展示」阶段暂停，恢复后会重新给满本关展示时间、不扣命。空格仍为暂停/继续，`R` 重开本关，`?` 查看中英规则卡。
- 中英文案与规则卡补齐；`⋯` 面板现为 16 款；49 条自动化断言全部通过（含重复数字反馈、过关/失败流程、交换/确认/判定、暂停恢复、难度边界）。

## v1.8.0 — 2026-12-17

### English
- **Mouse-leave auto-hide (optional)**: when enabled in Settings, the window hides and pauses the running game 0.6s after the pointer leaves the window (off by default to avoid surprises in keyboard games); recover with the panic key or tray.
- **Stealth & comfort settings**: customizable panic key (Alt+T / Alt+Q / Alt+M / Ctrl+Shift+X / Alt+Shift+M, switchable at runtime with fallback), always-on-top toggle, start minimized to tray (Rust-persisted `settings.json`), window opacity 55–100%, manual theme (System / Light / Dark), and pause card overlay.
- **Less conspicuous dock**: only 6 pinned game icons + `⋯` by default; `⋯` opens the full 14-game panel with ☆ pin toggle (3–7 pins). Canvas enlarged from 244 to 264px (window stays 308×460).
- **Per-difficulty high scores** (game + difficulty key), `?` rules card for all 14 games, dynamic panic-key labels in hints, Esc closes dialogs before hiding.
- **Sokoban endless mode**: after the 6 handcrafted levels, generates random solvable levels forever (reverse-pull generator; Easy 2 boxes 8×7, Normal 2–3 boxes 9×8, Hard 3–4 boxes 10×9).
- **Character Merge bank expanded** to 65 Chinese poems/passages + 49 English lines (all validated: targets in text, unique part-sets).

### 中文
- **鼠标移出自动隐藏（可选）**：开启后鼠标离开窗口自动隐藏并暂停当前游戏，延迟可选 0.3 / 0.6 / 1.0 / 1.5 / 2.0 秒（默认 0.6 秒，默认关闭避免键盘游戏误触）；老板键/托盘恢复。
- **隐蔽与体验设置**：老板键可切换（Alt+T / Alt+Q / Alt+M / Ctrl+Shift+X / Alt+Shift+M，运行时立即注册，被占用回退）、窗口置顶、启动最小化到托盘（Rust 写入 `settings.json`）、透明度 55–100%、主题手动切换（跟随系统/浅色/深色）、暂停半透明卡片。
- **快捷栏低调化**：默认只显示 6 个固定图标 + `⋯`，点开是全部 14 款并可 ☆ 固定（3–7 个）；画布 244 → 264（窗口仍 308×460）。
- **最高分按难度分开**、全部 14 款 `?` 玩法说明、提示文字跟随老板键、Esc 先关弹窗。
- **推箱子无尽模式**：6 个手工关之后随机生成可解关卡（逆向拉箱生成；简单 2 箱 8×7、普通 2–3 箱 9×8、困难 3–4 箱 10×9）。
- **合字题库扩容**：65 篇古诗文 + 49 条英文短句。

## v1.7.0 — 2026-12-17

### English
- **New 14th game: Character Merge (合字 / Word Hunt)** — passages and classic poems with orange target characters; tap two tiles (one Hard target uses 3 parts) to merge a target. English mode switches to letter tiles: spell the orange words (3–7 letters, variable length). Wrong picks only shake and clear; hints (2/2/1 per level) glow a correct set of tiles; 37 Chinese poems/passages + 30 English lines, endless shuffled levels; dark/light theme aware.
- **Difficulty mechanics upgraded for all 13 existing games (no timers)**: Snake rocks on Hard; 2048 extra-tile rule; Minesweeper dynamic 9→11→12 boards with rising density; Breakout steel bricks / faster scaling / 8-row cap; Tetris garbage rows; Memory 4×5 + shorter peek; Sky Shooter curving enemies and enemy bullets; Gomoku Hard 6-ply α-β; Flappy late-game swaying pipes; Sudoku unique-solution 9×9 with 50 blanks; Sokoban endless reshuffled rounds; deeper Sliding Puzzle shuffles.
- Tabs wrap into 7+7 icons; README tables and difficulty notes brought up to date.

### 中文
- **新增第 14 款「合字」**：上方为古诗/短文，橙色字为目标；点两个字块合成（困难含三部件字），英文模式切换为字母找词（3–7 字母可变长，拼出橙色单词）；拼错只抖动清空；每关提示 2/2/1 次并高亮正确部件；37 篇古诗文 + 30 条英文短句，无尽循环，深浅主题适配。
- **其余 13 款每关加难（全部不限时）**：贪吃蛇石头、2048 额外生成、扫雷 9→11→12 动态棋盘、打砖块钢砖与提速、俄罗斯垃圾行、记忆 4×5 与更短翻牌停留、打飞机曲线敌机与子弹、五子棋困难 6 层搜索、Flappy 摆动水管、数独唯一解 50 空、推箱子无尽轮次、华容道加深打乱。
- 14 个图标自动排成 7+7；README 中英文表格与难度说明同步更新。

## v1.6.0 — 2026-12-17

### English
- **New game: Word Builder (拼字)** — 13th game: read the clue and tap shuffled character tiles to fill 4 slots. Chinese mode builds 4-character idioms (24 items with meanings); English mode builds 4-letter words (24 items with clues). Easy/Normal/Hard add 2/4/6 decoy tiles; tap a filled slot to take the tile back; wrong order shakes and clears; correct answers advance to the next puzzle endlessly.
- **2048 animation**: smooth sliding of tiles across cells, merge pop (scale bounce + highlight), new tile spawn pop, and score number bounce — matching the reference video's feel; input is briefly locked during the ~210 ms animation.
- 13 tabs wrap into a centered 7+6 icon dock.
- (From earlier in this release cycle) current-level restart, 18 Sokoban levels, dark-mode Gomoku stones, MemoBox-only window title.

### 中文
- **新增第 13 款游戏「拼字成词」**：看顶部提示，从打乱的字块里点选填入 4 个槽位；中文模式拼四字成语（24 条带释义），英文模式拼 4 字母单词（24 条带英文提示）；简单/普通/困难分别加入 2/4/6 个干扰字块；点已填槽位可取回字块；顺序错误抖动并清空，正确自动进入下一题，无尽题库。
- **2048 动态效果**：方块平滑滑动、合并弹跳缩放+高亮、新方块弹出、分数数字弹跳，接近参考视频的手感；约 210ms 动画期间锁定输入。
- 13 个图标自动换行为居中 7+6 布局。
- 本版本周期还包含：当前关重开、推箱子 18 关、深色五子棋黑子修复、标题只显示 MemoBox。

## v1.5.0 — 2026-12-17

### English
- **Restart now retries the current level/round** (R and the Restart button): Brick keeps the current level with full lives, Minesweeper keeps its level & mine count, Sokoban retries the same level, Gomoku keeps its level, Memory keeps its round, Sudoku/Sliding Puzzle keep their progress; "Play Again" after game over returns to the ready screen with difficulty pills so you can switch difficulty.
- **Sokoban expanded to 18 levels**: 6 Easy (1–8 moves), 6 Normal (12–17), 6 Hard (19–29), all verified solvable by BFS; header shows "Level x / 6 · Moves".
- **Dark theme Gomoku fix**: black stones get a light outline and highlight so they stand out on dark boards.
- **Window title always "MemoBox"** in both Chinese and English (no more conspicuous Chinese game-box title in the title bar).
- **Gomoku fake "level" removed**: it is a match-based game — header now shows difficulty + board size (e.g. Normal · 11×11); winning shows the win message; press Restart (重开) for another game with the same difficulty, or Play Again (再来一局) to return to the difficulty picker.
- Verified in regression: title stays MemoBox in both languages, restart keeps levels for Sokoban/Mines/Brick/Memory/Sudoku/Puzzle, Gomoku boards 9/11/13, dark draw path works.

### 中文
- **重开改为当前关/当前局重开**（重开按钮与 R）：打砖块保留当前关与命数，扫雷保留关卡与雷数，推箱子重开当前关，五子棋保留等级，记忆翻牌保留轮次，数独/华容道保留进度；结束后「再来一局」回准备状态可重选难度；
- **推箱子扩到 18 关**：简单 6 关（1–8 步）、普通 6 关（12–17 步）、困难 6 关（19–29 步），全部 BFS 验证可解，顶部显示「第 x / 6 关 · 步数」；
- **深色模式五子棋黑子修复**：黑子加浅色描边与高光，深色棋盘上清晰可见；
- **窗口标题统一为 MemoBox**（中英文一致，标题栏不再出现“摸鱼”字样）；
- **移除五子棋虚假的“第几关”**：五子棋按对局进行，顶部改为显示难度 + 棋盘路数（如 普通 · 11×11）；赢棋后点「重开」同难度再开一局，点「再来一局」回难度选择。
- 回归测试：双语标题、各游戏重开保留关卡、五子棋 9/11/13 路、深色绘制全部通过。

## v1.4.0 — 2026-12-17

### English
- **Gomoku board grows with difficulty**: Easy 9×9, Normal 11×11, Hard 13×13; AI engine adapts to the larger boards (still ~50–60 ms opening replies).
- **Ghost cursor**: hovering the board shows a translucent dashed orange stone preview at the nearest intersection; the last move (yours or AI's) gets an orange marker.
- **Restart returns to difficulty selection**: 重开 / R / 再来一局 now go back to the ready state where Easy / Normal / Hard pills are shown, so you can pick a new difficulty before pressing Start.
- Canvas enlarged from 228 to 244px (window 308×460) for clearer stones and UI across all games.

### 中文
- **五子棋棋盘随难度变大**：简单 9×9、普通 11×11、困难 13×13；AI 适配大棋盘，开局仍 50–60ms 出招；
- **落子光标**：鼠标悬停显示半透明橙色虚线“幽灵棋子”，上一手（自己或 AI）有橙色标记；
- **重开后可重选难度**：「重开 / R / 再来一局」回到准备状态并显示 简单/普通/困难 胶囊，选好再点开始；
- 画布 228→244（窗口 308×460），所有游戏棋子和文字更清晰。

## v1.3.1 — 2026-12-17

### English
- **Full difficulty rebalance across all 12 games** (Easy genuinely easy, Normal standard, Hard genuinely hard):
  - Snake 180/140/100ms with different acceleration curves & speed floors;
  - 2048 new-tile-4 chance 0% / 10% / 30%, Hard starts with a 4;
  - Minesweeper 8 / 12 / 18 mines, +2 per cleared level (cap 34); Hard only protects the clicked cell on first click;
  - Tetris drop 820 / 620 / 380ms with 45 / 35 / 55ms acceleration per line and 220 / 180 / 80ms floors;
  - Memory Match 3×2 / 4×3 / 4×4 with endless rounds;
  - Sky Shooter 5 / 3 / 2 lives, spawn 1500 / 950 / 580ms, faster enemies & faster level scaling;
  - Gomoku Normal 3-ply, Hard **5-ply α-β** (root + 4), still instant; Easy loose heuristic with guaranteed win/block;
  - Flappy gap 145 / 118 / 90, speed 1.9 / 2.5 / 3.2, spawn 2000 / 1600 / 1300ms, per-level shrink & speedup;
  - Sudoku 4×4 (6 blanks) / 6×6 (16 blanks) / 9×9 (**44 blanks**);
  - Sliding Puzzle 3×3 / 4×4 / 5×5 with 35 / 100 / 200 shuffles;
  - Sokoban: Easy 3 trivial levels, Normal 3 wall/turn levels (12–17 moves), Hard 3 multi-box puzzles (19 / 22 / 29 optimal moves), all verified solvable by BFS;
  - Breakout lives 4/3/2, rows 3/3/5, speed 2.0/2.2/2.8, paddle 96/84/70 with per-level scaling.

### 中文
- **12 款游戏难度全面重调**：简单真轻松、普通标准、困难真难（详见上列参数）；推箱子三档共 9 关全部 BFS 验证可解；五子棋困难档升级为 5 层 α-β 搜索。

## v1.3.0 — 2026-12-17

### English
- **Gomoku AI rebuilt** with a local engine: win/block detection, five-in-a-row threat patterns, open-four / broken-three evaluation, and alpha-beta minimax search.
- Difficulty now really matters: Easy = loose heuristic, Normal = 3-ply search, Hard = 4-ply alpha-beta search with stronger threat evaluation. No API key, no network, instant replies (~10–150 ms).
- Draw detection added when the 9×9 board is full.

### 中文
- **五子棋 AI 重做**：本地引擎，必赢/必堵检测、活四/冲四/跳三/双威胁评估、α-β 极小化极大搜索；
- 难度真实有效：简单=松散的启发式，普通=3 层搜索，困难=4 层 α-β 搜索；不联网、无 API Key、出招毫秒级；
- 补上棋盘下满平局判定。

## v1.2.1 — 2026-12-17

### English
- Update source now points to **Tencent COS first** (`memobox-0224-1363372533.cos.ap-shanghai.myqcloud.com/memo/latest.json`) with GitHub as fallback; download and auto-update work in mainland China without VPN once the two files are uploaded to COS.
- Still a single portable exe — no installer.

### 中文
- 更新源改为 **腾讯云 COS 优先**（`memobox-0224-1363372533.cos.ap-shanghai.myqcloud.com/memo/latest.json`），GitHub 备用；把绿色 exe 与 latest.json 上传到 COS 后，国内不用 VPN 即可下载和自动更新；
- 仍是单个免安装绿色 exe，无安装包。

## v1.2.0 — 2026-12-17

### English
- **Portable-only distribution**: no more installer; one `MemoBox_<ver>_portable.exe` file, double-click to play, nothing written to registry.
- **Portable self-update**: checks `latest.json`, downloads the new portable exe, verifies SHA-256, then replaces itself after the process exits and relaunches. No installation directory is created.
- Update manifest now carries `url` + `sha256` + `size`; supports configurable COS first / GitHub fallback endpoints.
- All v1.1.0 difficulty and endless-level features included.

### 中文
- **纯绿色版分发**：不再提供安装包，只发单个 `MemoBox_<版本>_portable.exe`，双击即玩、不写注册表；
- **绿色版自更新**：检查 `latest.json` → 下载新版 exe → 校验 SHA-256 → 程序退出后自动替换自身并重启，不产生安装目录；
- 更新清单改为 `url + sha256 + size`，支持「COS 优先 + GitHub 备用」多源；
- 包含 v1.1.0 的全部难度与无尽关卡功能。

## v1.1.0 — 2026-12-17

### English
- **Difficulty selector** for all 12 games: Easy / Normal / Hard pills appear in the ready row; each game remembers its own setting.
- **Endless progression**: Breakout, Minesweeper, Tetris, Sky Shooter, Flappy, Gomoku, Memory, Sudoku and Sliding Puzzle now have levels/rounds that keep going and scale up.
- **Sudoku upgraded**: dynamic 4×4 / 6×6 / 9×9 boards (6 / 14 / 34 blanks) with a real generator instead of only 1-4.
- **Sliding Puzzle upgraded**: 3×3 / 4×4 / 5×5 boards with deeper shuffles; endless rounds.
- **Sokoban**: 3 handcrafted levels for each difficulty (easy / normal / hard packs).
- Fixed an internal bug where the `gameOver` parameter shadowed the translation function.

### 中文
- **12 款游戏全部支持难度选择**：准备行直接选 简单 / 普通 / 困难，每款独立记忆；
- **无尽关卡/轮次**：打砖块、扫雷、俄罗斯方块、打飞机、Flappy、五子棋、记忆翻牌、数独、数字华容道均可持续升级加难；
- **数独大升级**：4×4 / 6×6 / 9×9 动态棋盘（6 / 14 / 34 个空），真正生成器出题；
- **数字华容道大升级**：3×3 / 4×4 / 5×5 棋盘，越难越大、打乱更多；
- **推箱子**：每个难度 3 个手工关卡；
- 修复 gameOver 参数名遮蔽翻译函数的内部 bug。

## v1.0.3 — 2026-12-17

### English
- Added breathing room between the HUD state label and the language button: state label now sits in a fixed 70px centered column with a 7px gap before `EN/中文`.

### 中文
- 放大「准备开始」与 `EN` 语言按钮之间的间距：状态文字放进固定 70px 居中列，语言按钮前留 7px 间隔，中英文位置一致。

## v1.0.2 — 2026-12-17

### English
- Enlarged canvas header text on Breakout, Gomoku, Sudoku and Sokoban (12px → 17–18px bold) for readability at the small window scale.
- Enlarged UI typography one notch: HUD 12px, message line 12px, buttons 12px, bottom hints 10.5px / common line 10px; window height adjusted to 444 to keep breathing room.
- Minor layout fixes on the Breakout launch hint and Gomoku grid spacing.

### 中文
- 画布顶部文字放大：打砖块、五子棋、数独、推箱子的状态文字由约 12px 提到 17–18px 加粗，小窗下更清晰；
- 界面字号整体提一档：HUD 12px、消息行 12px、按钮 12px、底部提示 10.5px / 通用键一行 10px；窗口高度调整到 444 保证留白；
- 打砖块“点击发射”位置与五子棋棋盘间距微调。

## v1.0.1 — 2026-12-17

### English
- Fixed Sudoku 4×4 starting with all cells filled; 7 cells are now blank as intended.
- Reordered bottom hints: game controls first, common shortcuts (`Alt+T Hide/Show · Space pause · R restart`) on a single line at the very bottom.
- Clearer Sudoku instructions: fill blanks 1–4 with no repeats per row, column, or 2×2 box.

### 中文
- 修复数独 4×4 开局全部数字已填满的问题，现在会留出 7 个空格；
- 底部提示重排：游戏操作说明在上，通用快捷键「Alt+T 隐藏/显示 · 空格暂停 · R 重开」合并为最下面一行；
- 数独说明更明确：每行/列/宫 1-4 不重复。

## v1.0.0 — 2026-12-16

### English
- **New games**: Sokoban (3 levels) and Sliding Puzzle 3×3 — now **12 mini-games** in total.
- Cross-language layout locked: fixed-height HUD, button row, and two-line hint area so Chinese and English UIs align to the pixel; HUD state label stays centered and the language switch has a fixed corner slot.
- Game switcher is now a compact 6×2 icon dock to fit 12 games; canvas resized slightly (228px) to keep the window small (308×428).
- New i18n strings for both games; all 12 games pass regression tests in both languages.

### 中文
- **新增游戏**：推箱子（3 关）、数字华容道 3×3，共 **12 款**；
- 中英文布局完全对齐：HUD、按钮行、底部两行提示都改成固定高度，切换语言不再出现 2–3px 的上下漂移；状态文字固定居中，语言按钮固定右上角；
- 游戏切换栏改为 6×2 紧凑图标底座，画布微调到 228 以保持小窗（308×428）；
- 两款新游戏补齐中英文文案，12 款游戏双语回归测试全部通过。

## v0.9.3 — 2026-12-16

### English
- Window height increased to 416px so the two-line shortcut hint and card bottom are no longer clipped.
- Update dialog now uses a solid high-contrast card with a darker backdrop; underlying UI no longer bleeds through.
- Minor spacing polish on the card and hint area.

### 中文
- 窗口高度调整到 416，底部两行快捷键提示完整显示，卡片底部不再贴边/被裁；
- 更新弹窗改为高对比实底卡片 + 更深遮罩，底下文字不再透出；
- 卡片与提示区间距微调，整体更稳。

## v0.9.2 — 2026-12-16

### English
- Fixed the Restart button showing the literal key `btn.restart`.
- Reformatted the bottom hint into two tidy lines in both languages.
- Replaced the update banner with a centered modal dialog: version, update notes, progress status, and clear **Later / Update now** buttons.

### 中文
- 修复中文/英文下“重开”按钮显示为 `btn.restart` 的问题；
- 底部操作提示改为规整的两行排版；
- 更新提示改为窗口内居中弹窗：展示新版本号、更新内容、下载安装进度，按钮改为「稍后 / 立即更新」。

## v0.9.1 — 2026-12-16

### English
- Fixed the update banner overflowing the small window: the update card now wraps inside the window with the **Update now** button on its own line and always visible.

### 中文
- 修复更新横幅超出小窗、按钮被挤出看不见的问题：更新卡片现在在小窗内自动换行，「立即更新」按钮独占一行、始终可见。

## v0.9.0 — 2026-12-16

### English
- Fixed window title bar staying Chinese in English mode; title now switches between **MemoBox** and **摸鱼小游戏盒**.
- Fixed the Restart button showing Chinese in English mode.
- Remember the last selected game between launches.
- Window dims to 72% opacity when unfocused (and pauses running games) — less conspicuous at a glance.
- Added this CHANGELOG.

### 中文
- 修复英文模式下窗口标题栏仍显示中文：标题现在随语言切换 **MemoBox / 摸鱼小游戏盒**；
- 修复英文模式下“重开”按钮未翻译；
- 记住上次选择的游戏，下次启动直接进入；
- 窗口失焦时自动变淡到 72% 不透明度并暂停游戏，更隐蔽；
- 新增本更新历史文件。

## v0.8.2 — 2026-12-16

- **Bilingual UI**: English / 简体中文 toggle in the HUD; all labels, hints, canvas text, and game messages switch instantly; follows system language on first launch. / 中英文界面切换，首次按系统语言自动选择。

## v0.8.1 — 2026-12-16

- First public GitHub release, MIT licensed, English & Chinese READMEs with artwork. / GitHub 开源首发，MIT 协议，中英文 README。
- 10 mini-games, tray fallback, global Alt+T hide/show, auto-pause, auto-update via GitHub Releases. / 10 款小游戏、托盘兜底、Alt+T 整窗隐藏、自动暂停、GitHub Releases 自动更新。

## v0.7.2 — 2026-12-16

- Restored Tetris after a refactor removed it. / 补回俄罗斯方块。
- Auto-pause when the window loses focus or is hidden. / 失焦或隐藏自动暂停。
- All 10 games pass pause/resume/restart regression tests. / 10 款游戏统一暂停/继续/重开。

## v0.7.1 — 2026-12-16

- Fixed 2048 board clipping. / 修复 2048 格子裁切。
- Fixed Minesweeper right-click flagging (double-trigger). / 修复扫雷右键插旗。
- Unified pause/resume/restart behavior across all games. / 统一全部游戏暂停与重开。
- Breakout difficulty scales per level: more rows, faster ball, shorter paddle. / 打砖块逐关加难。

## v0.7.0 — 2026-12-16

- Added Memory Match, Sky Shooter, Gomoku (vs AI), Flappy Bird, Sudoku 4×4. / 新增记忆翻牌、打飞机、五子棋人机、Flappy 小鸟、数独 4×4。
- Removed Whack-a-Mole. / 移除打地鼠。
- Renamed executable to `memo-box.exe` to refresh the taskbar icon cache. / 改名刷新图标缓存。

## v0.6.0 — 2026-12-16

- Added Tetris; compact dock with SVG game icons; removed manual update button (auto-check only). / 新增俄罗斯方块、SVG 图标切换、仅自动检查更新。

## v0.5.0 — 2026-12-16

- Removed top brand bar; calculator-style office icon; Alt+T hint moved to the persistent footer. / 去顶栏、办公计算器图标、Alt+T 提示常驻底部。

## v0.4.0 — 2026-12-16

- Minimal 308×420 frosted-glass card, follows system light/dark theme, original icon, icon-only game switcher. / 极简透明小窗、跟随系统主题、图标式切换。

## v0.3.0 — 2026-12-16

- Global Alt+T hides/restores the whole window; transparent glass background. / Alt+T 全局整窗隐藏、透明磨砂底色。

## v0.2.0 — 2026-12-16

- Four games: Snake, 2048, Minesweeper, Breakout; Esc boss key; local high scores; first signed updater build. / 四款游戏、Esc 老板键、本地最高分、签名更新链路。

## v0.1.0 — 2026-12-16

- Initial prototype: Snake only. / 首个原型：贪吃蛇。
