<div align="center">

[English](README.md) | **简体中文**

<img src="docs/icon.png" width="96" alt="MemoBox icon" />

# MemoBox · 摸鱼小游戏盒

**藏在桌面角落的极简摸鱼小游戏盒**

[![License: MIT](https://img.shields.io/badge/License-MIT-f97316?style=flat-square)](LICENSE)
[![Platform](https://img.shields.io/badge/Platform-Windows%2010%20%2F%2011-3b82f6?style=flat-square)](#下载)
[![Version](https://img.shields.io/badge/dynamic/json?url=https://raw.githubusercontent.com/arthurleo24/memo-box/main/latest.json&query=$.version&label=Version&color=f97316&style=flat-square)](https://github.com/arthurleo24/memo-box/releases/latest)
[![Games](https://img.shields.io/badge/Games-16%20%E6%AC%BE-10b981?style=flat-square)](#16-款小游戏)
[![Portable](https://img.shields.io/badge/Portable-%E5%8D%95%E6%96%87%E4%BB%B6%20%C2%B7%209.3%20MB-8b5cf6?style=flat-square)](#下载)
[![Built with Tauri](https://img.shields.io/badge/Built%20with-Tauri%202-24c8db?style=flat-square)](https://tauri.app)

<img src="docs/banner-zh.png" alt="MemoBox 摸鱼小游戏盒 —— 藏在桌面角落的摸鱼小游戏盒" width="880" />

</div>

## 这是什么

MemoBox 是一块 **308 × 460 的磨砂玻璃小卡片**，安安静静待在桌面角落，看起来就像个普通办公小工具。里面装了 **16 款完整小游戏**，每款都有多档难度（数字密码另有第 4 档「地狱」）和无尽关卡，全部打包进一个约 9 MB 的免安装绿色 exe。

> **一句话用法：** 工作间隙玩两分钟。鼠标移出窗口，它自己就隐藏了——**游戏已经暂停，进度原样保留**。有人走过来？按一下 **Alt+T**，整扇窗瞬间消失；再按一下，还是刚才那一步。窗口失焦也会自动暂停，再也不会一回来就看到 *Game Over*。

### 亮点

- **16 款游戏，每款 3 档难度（数字密码额外有「地狱」第 4 档）** —— 贪吃蛇、2048、扫雷、打砖块、俄罗斯方块、记忆翻牌、打飞机、五子棋（人机）、Flappy 小鸟、数独、推箱子、数字华容道、拼字成词、合字、数字密码、瓶瓶记忆。
- **天生低调** —— 无声音、无广告、无账号、无弹窗；完全离线可玩；标题栏永远只写 `MemoBox`，图标是一枚普通计算器。
- **不丢一局的高级隐蔽** —— 打开「鼠标移出窗口自动隐藏」（延迟 0.3–2.0 秒可调），鼠标刚离开窗口就先暂停再隐藏，**进度一步不丢**。想手动？全局老板键（默认 `Alt+T`，5 种预设）、`Esc` 隐藏、窗口透明度 55%–100%、窗口置顶、启动最小化到托盘。
- **看着就不起眼** —— 磨砂玻璃卡片跟随系统深 / 浅色主题；顶部只有 6 个固定图标 + `⋯`；中英双语界面，一键切换。
- **免安装** —— 单个绿色 `.exe`：不安装、不写注册表、不要管理员权限；更新时校验 SHA-256 后原地自我替换。

---

## 界面预览

<div align="center">
<img src="docs/showcase-zh.png" alt="MemoBox 中文界面截图" width="860" />
</div>

<details>
<summary><b>右上角一键切换 English —— 点这里看英文界面截图</b></summary>
<br />
<div align="center">
<img src="docs/showcase-en.png" alt="MemoBox screenshots — English UI" width="860" />
</div>
</details>

---

## 下载

| 来源 | 链接 | 适合 |
|---|---|---|
| **腾讯云 COS**（推荐） | **[MemoBox_1.10.1_portable.exe](https://memobox-0224-1363372533.cos.ap-shanghai.myqcloud.com/memo/MemoBox_1.10.1_portable.exe)** | 国内直连、下载快，同时也是自动更新的首选源 |
| **GitHub Releases** | [最新 Release](https://github.com/arthurleo24/memo-box/releases/latest) | 海外备用、版本记录与更新说明 |
| **itch.io** | [arthurleo24.itch.io/memo-box](https://arthurleo24.itch.io/memo-box) | 独立游戏站页面：截图、介绍和下载，适合海外玩家 |

**系统要求：** Windows 10 / 11 64 位，带 WebView2（Win11 自带，Win10 大多已预装）。  
**体积：** 9.29 MB，单个绿色可执行文件。  
**首次启动：** 由于未做代码签名，SmartScreen 可能提示 *"Windows 已保护你的电脑"* → 点 **更多信息 → 仍要运行** 即可。

<details>
<summary><b>它到底会往电脑里装什么？</b></summary>

什么都不装。MemoBox 就是一个 `.exe`：不写注册表、不需要管理员权限，只会生成自己的 `settings.json`（位于 Tauri 应用配置目录）和内置 WebView 里的少量 `localStorage` 键值。删掉 exe 和配置目录，一切归零。

</details>

---

## 16 款小游戏

所有游戏 **都不限时** —— 难度只来自数量、干扰、机制和速度。开局前选 **简单 / 普通 / 困难**（数字密码另有 **地狱**），每款游戏各自记住选择；最高分按「游戏 + 难度」分开记录。

| # | 游戏 | 玩法 | 难度差异 |
|---|---|---|---|
| 1 | 🐍 **贪吃蛇** | 方向键 / WASD 转向，吃红豆变长 | 初速 180 / 140 / 100 ms；困难每 50 分刷新石头障碍（最多 8 块） |
| 2 | 🔢 **2048** | 滑动合并数字，带滑动 / 合并 / 新块弹跳动画 | 4 出现概率 0 / 12 / 35%；困难每 8 次移动额外多生成 1 个方块 |
| 3 | 💣 **扫雷** | 左键挖开（首点安全），右键插旗，双击或中键数字格快速展开周围 | 棋盘 9×9 → 11×11 → 12×12；雷密度 12 / 16 / 20%（每关 +0.8%，上限 27%） |
| 4 | 🧱 **打砖块** | 鼠标控制挡板，点击发射；钢砖要打两次 | 球更快、砖更多、挡板更短；中期关卡起出现移动砖块 |
| 5 | 🧩 **俄罗斯方块** | ←→ 移动，↑ 旋转，↓ 加速，空格直落，`C` 或点击 HOLD 框暂存，带落点幽灵 | 下落 820 / 620 / 380 ms；普通第 3 级、困难第 2 级起加入垃圾行 |
| 6 | 🃏 **记忆翻牌** | 翻牌配对，轮次无尽 | 3×2 / 4×3 / 4×5；翻错停留 800 / 520 / 380 ms |
| 7 | ✈ **打飞机** | 自动开火，←→ 或 A/D 躲避 | 5 / 3 / 2 条命；第 3 级起敌机曲线飞行，第 6 级起发射子弹 |
| 8 | ⚫ **五子棋（人机）** | 点击落子，你执黑先手 | 9 / 11 / 13 路；本地 α-β 搜索（普通 3 层、困难 6 层）；悬停幽灵光标 + 上一手标记 |
| 9 | 🐤 **Flappy 小鸟** | 空格 / 点击起飞 | 缝隙 145 / 118 / 90；困难 10 分后水管上下摆动 |
| 10 | 🔢 **数独** | 点格子按 1–9 填写，每题保证唯一解；`N` 或点「笔记」开关候选笔记 | 4×4（挖 6 空）/ 6×6（18 空）/ 9×9（50 空） |
| 11 | 📦 **推箱子** | 把箱子推到目标点，`R` 重开当前关 | 每档 6 个手工关卡，通关后进入**随机生成、保证可解的无尽关卡** |
| 12 | 🧩 **数字华容道** | 点方块或方向键滑动 | 3×3 / 4×4 / 5×5，打乱 35 / 120 / 260 步 |
| 13 | 🔤 **拼字成词** | 从打乱的字块中拼出四字成语 / 4 字母英文单词 | 干扰块 2 / 4 / 6 |
| 14 | 合 **合字** | **中文：** 点字块合成古诗文里的橙色目标字（困难档含三部件字）。**英文（Word Hunt）：** 点字母拼出句子里的橙色单词 | 中文 3 / 5 / 7 个目标；英文找 3 个最短词 / 5 个词 / 全部词；每关提示 2 / 2 / 1 次 · **65 篇古诗文 + 49 条英文短句**，无尽循环 |
| 15 | 🔐 **数字密码** | 4 位猜数字，看 `A/B` 反馈推理：A = 数字和位置都对，B = 数字对但位置不对（如密码 1234 猜 3344 → `1A1B`）。画布数字键盘或实体键盘（0–9、Backspace、Enter）输入；历史记录固定 5 行视口、底层保留完整记录，可用滚轮 / ↑↓ / PageUp·PageDown / Home·End / 触屏拖动滚动 | 简单 0–5 不重复 · 6 次（基础 250）· 普通 0–9 不重复 · 8 次（350）· 困难 0–9 可重复 · 9 次（450）· **地狱** 0–9 可重复 · **28 次（600），只报「数字+位置均正确」个数、不报 B 也不指明位置**（如密码 1234 猜 1243 提示 2 个正确，3344 猜 4433 提示 0 个正确，3344 猜 3435 提示 1 个正确）；每关 = 基础分 − 20×(已猜次数−1)，最低 50，无尽关卡 |
| 16 | 🍶 **瓶瓶记忆** | 下方木台短暂展示 N 个不同颜色的瓶子（细进度条），木板盖住后，把上方打乱的同款瓶子点两瓶交换（弧线动画）摆回一致，点「确认」判定；不对扣 1 条命并亮出答案 | 简单 4 瓶 / 5 命 / 2.0 s · 普通 4→5 瓶（第 5 关起）/ 3 命 / 1.5 s · 困难 5→6 瓶（第 4 关起）/ 2 命 / 1.1 s；展示时间每 5 / 4 / 3 关 −0.1 s；得分 = 瓶数×20 + 省步奖励（少于 n−1 次交换，每少一次 +10） |

---

## 摸鱼要点与操控

| 操作 | 作用 |
|---|---|
| **老板键**（默认 `Alt+T`） | 整窗隐藏并自动暂停；再按一下原样恢复。可选 `Alt+T` / `Alt+Q` / `Alt+M` / `Ctrl+Shift+X` / `Alt+Shift+M`——新键被占用会提示失败并自动回退旧键 |
| **Esc** | 有弹窗时先关弹窗；否则隐藏窗口 |
| **空格** | 暂停 / 继续（Flappy 小鸟里是起飞） |
| **R** | 重开当前关 |
| **?** | 当前游戏的玩法与难度说明卡片 |
| **托盘图标** | 左键显示 / 隐藏；右键「显示 / 隐藏」「退出」——快捷键不可用时的兜底 |
| **鼠标移出窗口**（可选） | 开启「鼠标移出窗口自动隐藏」后，游戏先暂停——进度原样保留——再延迟隐藏（0.3–2.0 秒可选）。老板键或托盘恢复后，按空格 / 「继续」接着玩，还是同一步 |
| **窗口失焦** | 自动暂停并显示暂停卡片，窗口变淡到所选透明度的 72% |

### 设置（右上角齿轮）

<div align="center">
<img src="docs/settings-zh.png" alt="MemoBox 设置面板" width="250" />
</div>

- **老板键**：5 种预设，切换立即生效。
- **窗口置顶** 与 **启动时最小化到托盘**：由 Rust 侧持久化到 `settings.json`，启动时自动应用。
- **鼠标移出自动隐藏**：可选开关，默认关闭；摸鱼头号亮点——离开窗口后先暂停（**进度原样保留**），再按所选延迟隐藏 **0.3 / 0.6 / 1.0 / 1.5 / 2.0 秒**（默认 0.6 秒）。老板键或托盘恢复后接着玩。
- **窗口透明度**：55% – 100%。
- **界面主题**：跟随系统 / 浅色 / 深色。
- **快捷栏固定**：默认显示 6 个固定图标 + `⋯`；在 `⋯` 面板里看全部 16 款并点 ☆ 固定 / 取消（保持 3–7 个最不显眼）。
- **双语界面**：HUD 上的 `EN / 中文` 按钮一键切换整个界面。

其他低调细节：窗口固定 **308 × 460**（画布 264 × 264）；完全无声音；程序文件名 `memo-box.exe`；标题栏始终为 `MemoBox`。

---

## 自动更新

启动时查找 `latest.json` —— **腾讯云 COS 优先**（国内直连快），**GitHub Releases 兜底**：

1. 启动时与长时间挂机期间（每 12 小时静默检查一次）发现新版本 → 在未进行对局、未打开其他弹窗时弹出更新卡片显示版本号和逐行更新说明；点「稍后」后同一版本 24 小时内不再自动提醒；
2. 点「立即更新」→ 下载新版绿色 exe → 校验 **SHA-256** → 退出后原地替换自身并重启；
3. 没有新版本、或网络不通 → 静默跳过，绝不打扰，离线照常玩；
4. 设置、快捷栏固定、难度选择和最高分都会保留。

<details>
<summary><b>怎么发布新版本（维护者看）</b></summary>

1. 同步修改版本号：`package.json`、`src-tauri/Cargo.toml`、`src-tauri/tauri.conf.json`、`index.html` 里的 `APP_VERSION`（同步复制到 `dist/index.html`）。
2. 构建绿色 exe：
   ```powershell
   CI=true; npx tauri build --no-bundle
   ```
3. 生成更新清单和绿色版副本：
   ```bash
   python publish_update.py https://memobox-0224-1363372533.cos.ap-shanghai.myqcloud.com/memo "更新说明"
   ```
4. 上传到腾讯云 COS（凭据读自 `~/.memo_box/cos.json`，不进仓库），并回读公网地址校验：
   ```bash
   python deploy_cos.py
   ```
5. 在 GitHub 同步一个 Release —— 打 tag `v<版本>`，上传 `MemoBox_<版本>_portable.exe` 和 `latest.json`（`release.ps1` 用 `gh` 自动完成）。

</details>

---

## 本地开发与构建

```bash
# 前置：Node.js 18+、Rust stable、Tauri 2 CLI、WebView2
npm install
npx tauri build --no-bundle
npm test    # 无头 Edge 断言测试（48 项，覆盖地狱规则、数独笔记、扫雷 chord、方块暂存、更新与提示体验）
```

产物在 `src-tauri/target/release/memo-box.exe`。全部前端——16 款游戏、HUD、设置、中英双语——都在根目录的单个 `index.html` 里（同步一份到 `dist/index.html` 给 Tauri 用），Rust 壳在 `src-tauri/`。

| 路径 | 作用 |
|---|---|
| `index.html` / `dist/index.html` | 前端：16 款游戏、HUD、设置、i18n（中 / EN） |
| `src-tauri/src/main.rs` | Tauri 壳：托盘、全局快捷键、隐藏逻辑、设置、更新检查与自我替换 |
| `publish_update.py` · `deploy_cos.py` · `release.ps1` | 发布工具：更新清单、COS 上传、GitHub Release |
| `tests/headless_tests.py` | 无头 Edge 自动化断言测试（`npm test`） |
| `docs/` | 本 README 用到的横幅、界面展示和设置截图 |

---

## 常见问题

**安全吗？会偷偷联网吗？**  
无账号、无埋点、无广告、无统计。唯一的网络请求是启动时的更新检查，失败就静默跳过。源码完全开放（MIT）。

**隐藏后会从任务栏和 Alt+Tab 里消失吗？**  
会——窗口是通过系统 API 真正隐藏，而不是挪到屏幕外；用老板键或托盘图标即可恢复。

**玩到一半有人走过来，这局会丢吗？**  
不会。不管是老板键、`Esc`、鼠标移出自动隐藏，还是直接切到别的窗口，游戏都会停在当前这一步、这个方块、这行字上。把窗口调回来按 **空格**（或点「继续」），进度、分数、棋盘都和刚才一模一样。

**会留下什么东西吗？**  
不写注册表、不装服务、不需要安装程序。设置只保存在应用配置目录的一个 `settings.json` 里；删掉 exe 和这个目录就彻底干净。

**为什么首次启动 SmartScreen 会报警？**  
因为没买代码签名证书（对免费业余项目来说是一笔持续开销）。点 **更多信息 → 仍要运行** 即可。

**有 Mac 或 Linux 版吗？**  
目前只发布 Windows 10 / 11 版本。技术栈（Tauri 2 + 单个 HTML 文件）本身跨平台，移植可行；需要专门适配的是自替换更新和托盘 / 窗口可见性这部分。

**可以自己加游戏或者换皮吗？**  
当然——Fork 之后在 `index.html` 里加一对绘制 / 处理函数，再在快捷栏加一个入口就行。欢迎 PR、换皮、新游戏和新语言。

---

## 更新历史与许可证

完整记录见 [CHANGELOG.md](CHANGELOG.md) · Releases 页：[github.com/arthurleo24/memo-box/releases](https://github.com/arthurleo24/memo-box/releases)

[MIT](LICENSE) © 2026 MemoBox Contributors

如果 MemoBox 让你的上班时间好过了一点点，点个 ⭐ 就是最大的支持。
