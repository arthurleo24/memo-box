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
| **MemoBox_1.6.0_portable.exe** | **免安装绿色单文件，不写注册表、无需管理员权限，双击即玩** |

**系统要求**：Windows 10 / 11 64 位，带 WebView2（Win11 自带，Win10 大多已预装）。

**免安装自动更新**：绿色 exe 启动时检查 `latest.json`，下载新版绿色 exe，校验 SHA-256 后等进程退出自行替换并重启，不产生安装目录。

---

## 🎮 13 款小游戏

切换栏一排线性图标，悬停显示游戏名，全部纯规则、无内购、无体力。

| | 游戏 | 玩法 |
|---|---|---|
| 🐍 | **贪吃蛇** | 方向键 / WASD 转向，吃红豆变长，每吃一颗提速 |
| 🔢 | **2048** | 方向键 / WASD 合并数字，拼出 2048 继续冲高分 |
| 💣 | **扫雷** | 9×9，左键挖开（首点安全），右键插旗 |
| 🧱 | **打砖块** | 鼠标控制挡板，点击发射；每关砖更多、球更快、挡板更短 |
| 🧩 | **俄罗斯方块** | ←→ 移动，↑ 旋转，↓ 加速，空格直落；消行提速 |
| 🃏 | **记忆翻牌** | 4×3 卡片，翻牌配对，计步数 |
| ✈ | **打飞机** | 自动开火，←→ / AD 移动，三条命 |
| ⚫ | **五子棋（人机）** | 简单 9×9 / 普通 11×11 / 困难 13×13；鼠标悬停有落子光标预览、上一手有标记；本地 α-β 搜索 AI，连五获胜 |
| 🐤 | **Flappy 小鸟** | 空格 / 点击起飞，穿过水管得分 |
| 🔢 | **数独** | 简单 4×4 / 普通 6×6 / 困难 9×9；点格子后按数字键，冲突提示 |
| 📦 | **推箱子** | 把箱子推到目标点，每个难度 6 关，共 18 关逐关解锁 |
| 🧩 | **数字华容道** | 简单 3×3 / 普通 4×4 / 困难 5×5；点方块或方向键滑动还原顺序 |
| 🔤 | **拼字成词** | 看提示，从打乱的字块中拼出四字成语（英文模式为 4 字母单词）；多余干扰字块随难度增加，点槽位可取回 |

---

## 🪟 界面预览

<div align="center">
<img src="docs/preview.png" alt="MemoBox preview" width="480" />
</div>

---

## 🎚 难度与无尽关卡

开局前在准备行直接选 **简单 / 普通 / 困难**，每款游戏独立记住选择。

- 打砖块：无尽关卡，每关多一排砖、球更快、挡板更短
- 扫雷：清盘进入下一关，每关雷数 +2
- 俄罗斯方块：每消 10 行升一级，下落越来越快
- 打飞机：每 100 分升一级，敌机更密更快
- Flappy：每过 5 根水管升一级，缝隙变窄、速度变快
- 五子棋：简单 AI 偶尔走软，困难 AI 更凶；赢棋升级
- 记忆翻牌：简单 3×2 / 普通 4×3 / 困难 4×4，一轮接一轮
- 数独：4×4 / 6×6 / 9×9，挖 6 / 14 / 34 个空， endless 出新题
- 数字华容道：3×3 / 4×4 / 5×5，越难棋盘越大、打乱更多
- 推箱子：每个难度 6 个手工关卡（共 18 关，全部求解器验证可解）；贪吃蛇、2048 无尽冲分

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
