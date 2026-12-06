# DesertStalker 0.21.4 — AdanGC WT + Gallery 模组汉化包（非游戏本体）

> **说明**：本仓库条目只汉化第三方 **AdanGC Mods & Ripson 的 Walkthrough + Gallery Mod 0.21.4**。
> DesertStalker 游戏本体继续使用官方简体中文，本包不包含游戏本体汉化。

| 项目 | 数值 |
|---|---|
| 包类型 | 第三方模组汉化包 |
| 原作 | DesertStalker / AdanGC Mods & Ripson |
| 原引擎版本 | Ren'Py 8.4.1 |
| 安装方式 | 脚本覆盖（`patch_layout: script-override`） |
| MOD 词条量 | 301 条 |
| MOD 词条覆盖 | **301 / 301（100%）** |
| 字体方案 | 继承游戏客户端官方中文字体 |

## 适用对象

- DesertStalker，游戏内已启用官方简体中文（`schinese`）
- 已安装 **AdanGC Mods & Ripson — WT + Gallery Mod 0.21.4**

覆盖内容：

- 300 条带攻略提示的选项文本 + 1 条 Gallery 标题，共 301 条
- 绿色推荐、红色风险、推荐选项等提示
- 莎妮 / 艾米莉亚 / 仙女 / 阿莎 / 凯拉 / 女王相关数值提示
- Gallery 中缺少官方译文的标题

## 安装

先关闭游戏，然后在本目录运行：

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File tools\install.ps1 "D:\Games\DesertStalker-0.22.4-pc"
```

安装器会检查 MOD 是否已经装好，并把两个覆盖文件放入游戏：

```
game/zz_adangc_zh_hints.rpy
game/tl/schinese/zz_adangc_mod.rpy
```

不会替换 MOD 的脚本，也不会改动游戏本体剧情文件。

### 手动安装

关闭游戏后，把包内两个文件分别放到游戏目录：

```
patch\zz_adangc_zh_hints.rpy
  -> <游戏目录>\game\zz_adangc_zh_hints.rpy

patch\game\tl\schinese\zz_adangc_mod.rpy
  -> <游戏目录>\game\tl\schinese\zz_adangc_mod.rpy
```

如果目标位置已有同名 `.rpyc`，请一并删除后启动。

## 卸载

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File tools\uninstall.ps1 "D:\Games\DesertStalker-0.22.4-pc"
```

安装器会在 `game/.adangc_zh_backup/` 保存覆盖前的文件；卸载时恢复。

## 兼容性

翻译通过 MOD 原字符串精确匹配生效。如果你更换了 MOD 版本，新增或改写过的提示可能仍会显示英文；
这不会影响游戏运行，也不会改坏 MOD 本体。

本包针对 **WT + Gallery Mod 0.21.4** 制作，使用 **DesertStalker 0.22.4** 官方简体中文语言包校对术语。
它只补 MOD 提示文本，不修复 MOD 与游戏本体之间的版本兼容问题；跨版本使用前请先确认 MOD 本身可运行。

## 已验证

- 301 / 301 条 MOD 文案已中文化，无英文残留、无重复匹配键
- 所有颜色标签、角色变量和数值提示标签均保留
- 安装器已验证：安装、重复安装、备份与卸载恢复正常

用户已在实际游戏环境测试通过。
