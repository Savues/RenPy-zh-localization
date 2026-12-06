# DesertStalker 0.22.4 本体简中修复复核

## 结论

审计报告中列出的 P0、P1 与可机械验证的 P2 问题已全部处理。包内自动校验通过；
人工语义修复 74 条，机械统一 12,429 条，通用界面补齐 217 条。

本条目仍然只定位为“官方简中润色与补漏”，不声称从英文完整重译，也不声称后续章节
每一句都已达到出版级润色。审计中“后期直译痕迹”属于开放式文风观察，不是逐句错误
清单；本轮处理的是可定位、可复核的缺陷。

仓库通用检查、反向自测、安装/卸载烟测、Release 包烟测与 Ren'Py lint 均已完成。
实际游戏中的 51 个翻译及名称源文件与仓库补丁逐文件 SHA-256 一致。

## 冻结基线

| 项目 | 数值 |
|---|---|
| 游戏版本 | DesertStalker 0.22.4（2026-11-27） |
| 引擎 | Ren'Py 8.4.1 |
| `script_version.txt` | `(8, 4, 1)` |
| 文件 SHA-256 | `5c4f5ef601792ebd7540795adbe974366a8d543f3b33e14aadae0122e010368f` |
| 基线简中文件 | 59 个 `.rpy` |
| 基线简中树哈希 | `f66b6db42c6199b19aa9ff2d582da8e336f0936321a3ca30b795f90130ca147a` |
| 故事翻译块 | 47,075 |
| 字符串条目 | 2,755（含 common；不含 AdanGC 301 条） |
| 合计 | 49,830 |

说明：首轮审计文档写“47,130 个翻译块”，但按 0.22.4 实际脚本逐文件重数，
`translate schinese` 故事块为 47,075（不含 `style_update.rpy` 的样式块）。
本次没有增删翻译块，差异来自审计计数口径，不是修复造成。

## 全量检查

| 检查 | 结果 |
|---|---|
| Codex 四条长档案等于英文原文 | 0 |
| 15 条指定任务标题等于英文原文 | 0 |
| `[persistent. ` 空格损坏 | 0 |
| `basement.rpy` 指定英文对白 | 0 |
| `Keen / Towser` 旧误译“热心 / 大狗”在人名场景残留 | 0 |
| Codex / 地下室标题与正文用名不一致 | 0 |
| 源字符串存在、译文丢失的 `{}` 标签 | 0 |
| 源字符串存在、译文丢失的 `[]` 插值 | 0（2 条经上下文确认可省略/重写） |
| 通用界面未译条目 | 0（7 条技术名称按惯例保留） |
| 残余 `妳` | 0 |
| 中文后 ASCII `?` / `!` | 0 |
| 可译字符串中的 `…` | 0（统一为 `...`；源码注释中的原文不改） |
| 包内 AdanGC 模组文件 | 0 |

## 自动校验

```powershell
python tools\verify_body_zh.py
```

最终输出：

```text
files: 49
translated pairs checked: 49595
common UI: 315 strings, 308 localized, 7 intentional technical names
all DesertStalker 0.22.4 body-translation checks passed
```

仓库通用检查：

```powershell
python ..\..\tools\check.py --game desertstalker-0224-body-zh
```

检查内容覆盖乱码、汉字间重复空格、术语冲突、文本标签、包内文件存在性，以及本条目
自己的 `verify_body_zh.py`。

反向自测：

```text
injected into: tl/schinese/scripts/day19.rpy
guards fired on 24 of 24 injected faults
files restored byte-identical: True
check.py on the real tree exits 0
selftest passed
```

### 安装与发布包

| 验证 | 结果 |
|---|---|
| 仓库签出安装 | 52 个文件，备份清单 52 条 |
| 重复安装 | 不覆盖首次备份，仍为 52 条，不产生重复记录 |
| `.rpyc` 清理 | 被覆盖脚本的旧 `.rpyc` 已删除 |
| 卸载 | 原文件逐字节还原，标记文件与备份目录清除，无关文件不变 |
| 错误目录 | 安装器拒绝，退出码 1 |
| Release 包解压安装/卸载 | 52 条记录，安装文件与包内文件哈希一致 |
| 包内容 | 60 项：52 个游戏文件、6 个工具、README、LICENSE |
| 确定性重建 | 两次构建 SHA-256 相同 |

Release 包：

```text
dist/desertstalker-0224-body-zh-schinese-patch-v1.zip
2.79 MB
SHA-256 9ac54ebef12ca9a74e3e01ce2302918228da454b6169dd0d8c9c347957484108
```

### Ren'Py 引擎验证

使用游戏自带的 Ren'Py 8.4.1 Python 运行：

```powershell
.\lib\py3-windows-x86_64\python.exe .\DesertStalker.py . lint
```

结果：

- 退出码 0；
- `schinese` 翻译识别为 47,075 个对白块；
- 无简体中文脚本解析或编译错误；
- 启动验证重新生成了相关 `.rpyc`，`log.txt` 无加载错误；
- lint 仍报告未改动的原版 `game/scripts/day22.rpy` 中 7 条缺失标签，以及多语种既有的
  孤儿翻译清单。它们不是本轮简体中文文本修复引入，也不属于本补丁可独立修复的范围。

## 未纳入的声明

- 未对 47,075 个故事块逐句重新润色；只修复可定位错误并统一机械风格。
- 未重译成人场景，只修正其中明确的人名、变量、标签和残句。
- 未改动 AdanGC 模组汉化包，也不对其兼容性负责。
- 未打包字体；使用游戏自带简中字体。
- 未创建 GitHub Release；发布需要另行确认。
