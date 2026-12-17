<div align="center">

[English](README.md) | **简体中文**

<img src="docs/icon.png" width="110" alt="MemoBox icon" />

# MemoBox · 摸鱼小游戏盒

**藏在办公桌角落的极简半透明小游戏合集**

[![License: MIT](https://img.shields.io/badge/License-MIT-f97316?style=flat-square)](LICENSE)
[![Platform](https://img.shields.io/badge/Platform-Windows%2010%20%2F%2011-3b82f6?style=flat-square)](#-下载)
[![Version](https://img.shields.io/badge/dynamic/json?url=https://raw.githubusercontent.com/arthurleo24/memo-box/main/latest.json&query=$.version&label=Version&color=f97316&style=flat-square)](https://github.com/arthurleo24/memo-box/releases/latest)
[![10 Games](https://img.shields.io/badge/Games-10%20款-10b981?style=flat-square)](#-10-款小游戏)
[![Built with Tauri](https://img.shields.io/badge/Built%20with-Tauri%202-24c8db?style=flat-square)](https://tauri.app)

<img src="docs/banner.png" alt="MemoBox banner" width="860" />

</div>

## ✨ 这是什么

一个放在桌面角落、看起来像**办公小工具**的摸鱼游戏合集：窗口只有 **308 × 460**，透明磨砂小卡片，跟随系统深/浅色主题，图标是一枚普通的计算器，默认无声音，不联网也能玩。

> 上班累了玩两分钟，老板走过来按一下 **Alt+T**，整窗瞬间消失；再按一下原样回来。
> 窗口失焦或隐藏时游戏会自动暂停，不用怕回来已经 Game Over。

---

## 📦 下载

到 **[Releases](https://github.com/arthurleo24/memo-box/releases/latest)** 下载：

| 文件 | 说明 |
|---|---|
| **MemoBox_1.7.0_portable.exe** | **免安装绿色单文件，不写注册表、无需管理员权限，双击即玩** |

**系统要求**：Windows 10 / 11 64 位，带 WebView2（Win11 自带，Win10 大多已预装）。

**免安装自动更新**：绿色 exe 启动时检查 `latest.json`，下载新版绿色 exe，校验 SHA-256 后等进程退出自行替换并重启，不产生安装目录。

---

## 🎮 14 款小游戏

切换栏一排线性图标，悬停显示游戏名，全部纯规则、无内购、无体力。

| | 游戏 | 玩法 |
|---|---|---|
| 🐍 | **贪吃蛇** | 方向键 / WASD 转向，吃红豆变长，每吃一颗提速 |
| 🔢 | **2048** | 方向键 / WASD 合并数字，拼出 2048 继续冲高分 |
| 💣 | **扫雷** | 左键挖开（首点安全），右键插旗；棋盘 9×9 → 11×11 → 12×12，雷密度逐关提高 |
| 🧱 | **打砖块** | 鼠标控制挡板，点击发射；每关砖更多、球更快、挡板更短 |
| 🧩 | **俄罗斯方块** | ←→ 移动，↑ 旋转，↓ 加速，空格直落；消行提速 |
| 🃏 | **记忆翻牌** | 简单 3×2 / 普通 4×3 / 困难 4×5，越难翻错后停留越短 |
| ✈ | **打飞机** | 自动开火，←→ / AD 移动，三条命 |
| ⚫ | **五子棋（人机）** | 简单 9×9 / 普通 11×11 / 困难 13×13；鼠标悬停有落子光标预览、上一手有标记；本地 α-β 搜索 AI，连五获胜 |
| 🐤 | **Flappy 小鸟** | 空格 / 点击起飞，穿过水管得分 |
| 🔢 | **数独** | 简单 4×4 / 普通 6×6 / 困难 9×9（挖 50 空）；每题保证唯一解 |
| 📦 | **推箱子** | 把箱子推到目标点，每个难度 6 关；全部通过后重新洗牌进入无尽轮次 |
| 🧩 | **数字华容道** | 简单 3×3 / 普通 4×4 / 困难 5×5；点方块或方向键滑动还原顺序 |
| 🔤 | **拼字成词** | 看提示，从打乱的字块中拼出四字成语（英文模式为 4 字母单词）；多余干扰字块随难度增加，点槽位可取回 |
| 合 | **合字** | 上方是一首古诗或短文，橙色字是目标；点两个字块合成目标字（困难档含三部件字），英文模式点字母拼出橙色单词。拼错只抖动清空；每关提示 2/2/1 次，高亮一组正确部件；37 篇古诗文 + 30 条英文短句，无尽循环 |

---

## 🪟 界面预览

<div align="center">
<img src="docs/preview.png" alt="MemoBox preview" width="480" />
</div>

---

## 🎚 难度与无尽关卡

开局前在准备行直接选 **简单 / 普通 / 困难**，每款游戏独立记住；**所有关卡都不限时**，只靠数量、干扰和机制加难。重开 = 当前关重开，「再来一局」回准备界面。

- **贪吃蛇**：初速 180/140/100ms；困难每 50 分刷新石头障碍（最多 8 块）
- **2048**：4 出现概率 0% / 12% / 35%；困难每 8 次移动额外多生成 1 个方块
- **扫雷**：棋盘 9×9（1–2 关）→ 11×11（3–4 关）→ 12×12（5 关起），密度 12% / 16% / 20%，每关 +0.8%（上限 27%）；困难首点只保点击格
- **打砖块**：球速每关 +18%（上限 8.6），挡板最短 42；砖排每 2 关 +1（上限 8 排）；第 4 关起（困难第 3 关起）出现 2 血钢砖
- **俄罗斯方块**：下落 820/620/380ms；普通第 3 级、困难第 2 级起每升一级加入 1 行垃圾行
- **记忆翻牌**：3×2 / 4×3 / 4×5；翻错停留 800 / 520 / 380ms；轮次无尽
- **打飞机**：5/3/2 命；每 100 分升级加速；第 3 级起敌机曲线飞行，第 6 级起会发射子弹
- **五子棋**：9 / 11 / 13 路；普通 3 层、困难 6 层 α-β 搜索，带活四/跳三威胁评估
- **Flappy**：缝隙 145/118/90，下限 74/64/54；速度每级 +0.14；困难 10 分后水管上下摆动
- **数独**：4×4（6 空）/ 6×6（18 空）/ 9×9（50 空，保证唯一解）
- **推箱子**：每档 6 关（BFS 验证可解）；通关后重新洗牌进入无尽轮次
- **数字华容道**：3×3 / 4×4 / 5×5，打乱 35 / 120 / 260 步
- **拼字成词**：保持 4 槽，干扰块 2 / 4 / 6
- **合字**：简单 3 目标 + 1 干扰；普通 5 目标 + 3 干扰；困难 7 目标（含 1 个三部件字）+ 5 干扰 + 1 次提示；英文三档分别找 3 个最短词、5 个词、全部词 + 1 干扰字母

---

## 🐟 摸鱼要点

| 操作 | 作用 |
|---|---|
| **Alt+T** | 全局快捷键：整窗隐藏 / 再按出现（隐藏前自动暂停） |
| **Esc** | 隐藏窗口 |
| **空格** | 暂停 / 继续（Flappy 里空格是起飞） |
| **R** | 当前游戏重开 |
| **托盘图标** | 左键显示/隐藏；右键菜单「显示/隐藏」「退出」兜底 |
| 窗口失焦 | 自动暂停正在进行的游戏 |
| 切换主题 | 自动跟随 Windows 深色/浅色，棋盘配色同步切换 |
| 中/EN | 界面、提示与窗口标题支持中文/英文切换，首次按系统语言自动选择；记住上次玩的游戏 |

- 窗口固定小尺寸、半透明磨砂，能透出后面的窗口；
- 无声音、无账号、无弹窗广告、最高分仅存本地；
- 图标是普通计算器，任务栏名称 `memo-box`，不显眼。

---

## 🔄 自动更新（GitHub Releases）

客户端启动时自动检查 `latest.json`：

1. 发现新版本 → 弹出更新窗口显示版本号和更新内容；
2. 点「立即更新」→ 下载新版绿色 exe → 校验 SHA-256 → 自动替换自身并重启；
3. 没有新版本或网络不通时**静默跳过**，不打扰；
4. 公司内网若访问不了 GitHub，就不更新、游戏照常玩，回家联网再打开即可更新。

<details>
<summary><b>怎么发布新版本（维护者看）</b></summary>

1. 同步修改版本号：`package.json`、`src-tauri/Cargo.toml`、`src-tauri/tauri.conf.json`、`index.html` 里的 `APP_VERSION`；
2. 带更新签名私钥构建：
   ```powershell
   $env:TAURI_SIGNING_PRIVATE_KEY = Get-Content "$HOME\.tauri\moyu-box.key" -Raw
   $env:TAURI_SIGNING_PRIVATE_KEY_PASSWORD = ""
   $env:CI = "true"
   npx tauri build --bundles nsis
   ```
3. 生成更新清单：`python publish_update.py --github arthurleo24/memo-box "更新说明"`；
4. 运行 `.\release.ps1 -Repo "arthurleo24/memo-box" -Notes "更新说明"`（需要 GitHub CLI 登录），或手动创建 Release 并上传安装包、`.sig`、`latest.json`、绿色 exe；
5. 老用户下次打开就会自动收到更新。

> 更新私钥只保存在发布者本机 `~/.tauri/moyu-box.key`，**绝不提交到仓库**；公钥已内置于客户端用于验签。

</details>

---

## 更新历史

完整版本记录见 [CHANGELOG.md](CHANGELOG.md)，也可以直接浏览 [Releases](https://github.com/arthurleo24/memo-box/releases) 页面。

---

## 🛠 本地开发与构建

```bash
npm install
npx tauri build --bundles nsis
```

前端就是根目录的 `index.html`（同步一份到 `dist/index.html`），Tauri 壳在 `src-tauri/`，更新签名公钥与 GitHub 更新地址在 `src-tauri/tauri.conf.json`。

## 📄 许可证

[MIT](LICENSE) © 2026 MemoBox Contributors

欢迎 Issue、PR、Fork 换皮、加新游戏 —— 觉得好玩的话点个 Star ⭐ 就是最大支持。
