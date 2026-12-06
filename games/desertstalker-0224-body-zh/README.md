# DesertStalker 0.22.4 本体简中润色与补漏

> 本仓库条目修订的是 **DesertStalker 0.22.4 随游戏提供的官方简体中文**。
> 它不是从英文重做整部作品的“完整汉化”，也不包含 AdanGC WT + Gallery 模组汉化。

| 项目 | 数值 |
|---|---|
| 游戏版本 | DesertStalker 0.22.4 |
| Ren'Py | 8.4.1 |
| 简中目录 | `game/tl/schinese/` |
| 修订条目 | 47,075 个故事翻译块 + 2,755 组字符串 = 49,830 条 |
| 补丁文件 | 51 个（49 个简中脚本 + 2 个名称源脚本）；另 1 个注释标记，共安装 52 项 |
| 安装方式 | PowerShell 覆盖安装，可完整回滚 |
| 字体 | 使用游戏自带简中字体，不重新分发字体文件 |

## 修复范围

- 补齐 Codex 中 Emilia、Fairy、Kyra、Fangs 四条整段英文档案
- 补齐 15 条英文任务标题
- 修复 `[persistent. mom]`、`[persistent. player_name]` 等损坏插值
- 补齐 `basement.rpy` 中的两处英文对白，并清除后续发现的 `I...`、`a ...` 残句
- 统一 `Keen = 基恩`、`Towser = 陶瑟`，处理相关双关，不再误译成“热心 / 大狗”
- 同步默认玩家名、输入默认名、Codex 标题、说话人标签和正文用名
- 修复后期 `my boys` 被误译为亲属的问题
- 修复 `{i}`、`{/i}`、`{size}`、`{w}`、`{nw}`、`[persistent.dad]` 等格式问题
- 补齐 Ren'Py 通用界面：315 条中 308 条中文化（155 条采用 Ren'Py 官方简中，
  61 条人工补译），7 条技术名称保留原文
- 统一简体第二人称“你”，清除 `妳`
- 中文后的 ASCII `?` / `!` 统一为全角，`…` 统一为项目使用的 `...`

详细逐项记录见 [docs/repair-log.md](docs/repair-log.md)，复核口径与结果见
[docs/quality-audit.md](docs/quality-audit.md)。

## 安装

先关闭游戏，然后在本目录运行：

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File tools\install.ps1 "D:\Games\DesertStalker-0.22.4-pc"
```

安装器会：

1. 检查目标是否确实是 DesertStalker 0.22.4 且带有官方简中文件；
2. 把将被覆盖的原文件备份到 `game\.desertstalker_zh_body_backup\`；
3. 覆盖 51 个补丁文件并写入 1 个注释标记（共 52 项）；
4. 删除对应 `.rpyc`，让 Ren'Py 重新编译。

安装后在游戏设置中选择 **简体中文**（`schinese`）。本补丁不强制切换语言。

## 卸载

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File tools\uninstall.ps1 "D:\Games\DesertStalker-0.22.4-pc"
```

卸载器读取安装清单，逐文件恢复备份；新建的文件会被删除，随后清理备份目录。

## 与 AdanGC 模组汉化包的关系

- 本包只修改游戏本体文件。
- 明确排除 `game/tl/schinese/zz_adangc_mod.rpy`。
- 可与
  [DesertStalker 0.21.4 — AdanGC WT + Gallery 模组汉化包](../desertstalker-0214-adangc-mod-zh/)
  同时安装，两者文件不重叠。
- 本包不修复模组与游戏本体之间的版本兼容问题。

## 维护与复核

```powershell
# 从冻结基线同步发生变化的游戏本体文件到 patch/
python tools\sync_patch.py "<游戏目录>" "..\..\work\desertstalker-0224-zh-original-20261206"

# 重新导出人工修复和机械统一记录
python tools\export_repairs.py "<游戏目录>" "..\..\work\desertstalker-0224-zh-original-20261206" data

# 包内校验（仓库通用检查也会调用）
python tools\verify_body_zh.py

# 仓库级校验
python ..\..\tools\check.py --game desertstalker-0224-body-zh
```

`data/` 中的记录：

- `manual-repairs.json`：74 条人工语义修复的原文、修复前、修复后
- `common-ui-repairs.json`：217 条通用界面变化
- `mechanical-repairs.json`：12,429 条机械统一变化及分文件统计
- `patch-manifest.json`：51 个补丁文件的 SHA-256 和大小

## 兼容性

本补丁针对 **DesertStalker 0.22.4 / Ren'Py 8.4.1** 的文件结构制作。
后续游戏更新若再次改写这些脚本，直接套用可能覆盖新内容；请等待对应版本重新构建。

这不是“野猫”或“WildCats”的补丁，也不要与本仓库的 WildCats 模组汉化包混用。
