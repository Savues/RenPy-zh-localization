# DesertStalker 0.22.4 本体简中修复记录

修复日期：2026-12-06  
基线：DesertStalker 0.22.4 / Ren'Py 8.4.1  
基线简中树 SHA-256：`f66b6db42c6199b19aa9ff2d582da8e336f0936321a3ca30b795f90130ca147a`

## 记录口径

- 原文件冻结在 `work/desertstalker-0224-zh-original-20261206/`，该目录被 Git 忽略。
- `data/manual-repairs.json` 保留 74 条人工语义修复的完整原文、修复前值和修复后值。
- `data/common-ui-repairs.json` 保留 217 条通用界面变化。
- `data/mechanical-repairs.json` 记录 12,429 条机械统一及分文件数量。
- `data/patch-manifest.json` 记录最终 51 个包内文件的 SHA-256 和字节数。

## P0 修复

### P0-01：四条 Codex 整段英文

| 文件行 | 人物 | 原状态 | 处理 |
|---|---|---|---|
| `codex_content.rpy:55` | Emilia | `new` 与英文 `old` 完全相同 | 全文补译；保留 `[persistent.da]`；不补入 Codex 原文没有的段落 |
| `codex_content.rpy:59` | Fairy | `new` 与英文 `old` 完全相同 | 全文补译；保留五段结构 |
| `codex_content.rpy:111` | Kyra | `new` 与英文 `old` 完全相同 | 补译两段；不使用 `home.rpy` 中 Codex 旧文没有的外貌段 |
| `codex_content.rpy:127` | Fangs | `new` 与英文 `old` 完全相同 | 补译三段；人名统一为“獠牙” |

复核：四条长档案均不再等于英文原文，`verify_body_zh.py` 对四个英文前缀逐条断言。

### P0-02：15 条任务标题

| 英文标题 | 新译 |
|---|---|
| Till death do us part | 至死不渝 |
| Friends in low places | 底层之交 |
| Pride and prejudice | 傲慢与偏见 |
| We are different | 我们不一样 |
| Extension of politics | 政治的延伸 |
| The Nordling | 北境来客 |
| Broken | 破碎 |
| Old souls | 旧日灵魂 |
| Courting the Crown | 向王冠求爱 |
| Freedom or duty | 自由还是责任 |
| All in the family | 家族之内 |
| Will curiosity kill the Kat? | 好奇心会害死卡特吗？ |
| Center of attention | 众人焦点 |
| Her majesty | 女王陛下 |
| History or heresy | 历史还是异端 |

### P0-03：损坏的持久变量

| 文件行 | 修复前 | 修复后 |
|---|---|---|
| `day13.rpy:5829` | `[persistent. mom]` | `[persistent.mom]` |
| `day13.rpy:8235` | `[persistent. player_name]` | `[persistent.player_name]` |

全库同类扫描结果：`[persistent. ` 为 0。

### P0-04：地下室残句

| 文件行 | 英文原文 | 新译 |
|---|---|---|
| `basement.rpy:1561` | Now that you're ready, you approach her... | 既然你已经准备好了，便朝她走去... |
| `basement.rpy:1567` | [A], stand up. | [A]，站起来。 |

### P0-05：Keen / Towser 人名

决策：

- `Keen = 基恩`
- `Towser = 陶瑟`

同步位置包括 `01_variables.rpy`、`day8.rpy`、`day10.rpy`、`day17.rpy` 及结局摘要。

`day10.rpy` 原文 `I'm not exactly "Keen" on dying` 是名字双关，中文无法照搬。
原译“我并非‘热心’去送死”会让人误以为“热心”是形容词，已改为：

> 我可不想赶着去送死，你懂我的意思吧...

## P1 修复

### P1-01：`my boys` 的语境区分

| 位置 | 判定的语义 | 修复 |
|---|---|---|
| `day20.rpy:205` | 上下文随后明确说 `two idiot sons`、`three sons`，此处是亲生儿子 | “两个孩子” -> “两个儿子” |
| `day20.rpy:343` | 匪帮部下正在教训俘虏 | “我的孩子们” -> “我的手下” |
| `day20.rpy:373` | 部下不得擅取首领战利品 | “我的孩子们” -> “我的手下” |
| `day20.rpy:379` | 把战利品分给部下 | “分给孩子们” -> “分给手下们” |

### P1-02：标题、说话人与正文用名

| 文件 | 项目 | 修复 |
|---|---|---|
| `codex_content.rpy:71` | Ivy 标题 | `Ivy` -> `常青藤` |
| `codex_content.rpy:119` | Kitty 标题 | `Kitty` -> `小猫咪` |
| `basement.rpy:9321` | Fairy 标题 | `Fairy` -> `仙女` |
| `scripts/01_variables.rpy` | 默认名 | Zaton/Zahra/Shani/Ain/Ivy/Fairy/Kitty -> 扎顿/扎赫拉/莎妮/艾因/常青藤/仙女/小猫咪 |
| `scripts/computer.rpy` | Yuna 分支 | `ivy_name = "Yuna"` -> `ivy_name = "尤娜"` |
| `day1.rpy` | 输入默认名 | Zahra/Ain/Shani -> 扎赫拉/艾因/莎妮 |

### P1-03：低声说话人标签

| 文件 | 修复前 | 修复后 |
|---|---|---|
| `01_variables.rpy:19` | `" (whispering)"` | `"（低声）"` |

同文件其他组合标签已确认同步为“人物名（低声）”。

### P1-04：格式、变量和标签

| 文件行 | 问题 | 修复 |
|---|---|---|
| `convis_ain.rpy:553` | 源文要求首字母大写 | `[persistent.mom]` -> `[persistent.mom!c]` |
| `day19.rpy:1381` | 源文要求首字母大写 | `[persistent.player_name]` -> `[persistent.player_name!c]` |
| `day13.rpy:10557` | 错行成“得到些许爱呢”，丢失 `{i}` | `...作为一位{i}女王{/i}...` |
| `day4.rpy:5119` | 丢失斜体起始标签 | 补 `{i}`，并重译该句 |
| `day5.rpy:13615` | 字号从源文 `-5` 改成 `-3` | `{size=-3}` -> `{size=-5}` |
| `day22.rpy:7003` | 丢失斜体结束标签 | 补 `{/i}` |
| `home.rpy:19` | 丢失自动等待与继续标签 | 补 `{w=1}{nw}` |
| `harem.rpy:5233` | 丢整段 `[persistent.dad]` | 补回 `[persistent.dad]` |
| `harem.rpy:6573` | 漏斜体标签 | `*哼歌*` -> `{i}*哼歌*{/i}` |
| `day8.rpy:5767` | 用中文名替代源变量 | 常青藤 -> `[I]` |
| `kitchen.rpy:1344` | 应用 `[Z]` 却改成默认玩家名 | `[persistent.player_name]` -> `[Z]` |
| `credits.rpy:19` | 丢失 `{size=22}`，且无闭合 | 补起始标签和结尾 `{/size}` |
| `credits.rpy:31` | 丢失首字大字号与颜色 | 补 `{size=30}{color=#9f8461}部{/color}{/size}` |

### P1-05：可见 UI 英文

| 文件 | 修复前 | 修复后 |
|---|---|---|
| `custom_screens.rpy:15` | Confirm | 确认 |
| `custom_screens.rpy:19` | Edit Details | 编辑资料 |
| `screens.rpy:331` | Page Up | Page Up 键 |
| `screens.rpy:339` | Page Down | Page Down 键 |

## Ren'Py 通用界面

`common.rpy` 原有 223 条 `new == old` 的英文条目。

处理来源：

- 155 条采用 Ren'Py 官方简体中文 `launcher/game/tl/schinese/common.rpy` 的对应译文；
- 61 条因版本移除或改写，按 8.4.1 语境人工补译；
- 7 条技术名称保持原文；
- 另有 1 条既有译文做了标点归一。

最终 `common.rpy`：

- 315 条字符串；
- 308 条中文；
- 7 条有意保留原文。

有意保留：

```text
DejaVu Sans
Opendyslexic
%b %d, %H:%M
⬆
⬇
60
30
```

## 额外发现的确定错误

审计首轮抽样之外，全量结构扫描又确认并修复：

| 文件行 | 修复前 | 修复后 | 原因 |
|---|---|---|---|
| `day18.rpy:8965` | 艾米丽亚 | 艾米莉亚 | 人物名不一致 |
| `day20.rpy:13273` | I... | 我... | 英文对白残句 |
| `basement.rpy:2593` | a ... | 啊... | 英文语气词残句 |

## P2 统一

### 第二人称

- 只处理 `game/tl/schinese/**/*.rpy`；
- `妳 -> 你` 共 8,183 个字符；
- 不改源码、英文注释和 AdanGC 模组文件。

### 标点与省略号

- 中文后的 ASCII `?` / `!` 统一为 `？` / `！`，共 8,295 个连续符号序列；
- 保留 `?!` 的表达顺序，转换为 `？！`；
- 可译字符串中的 `…` 全部改为项目统一使用的 `...`；
- 源码英文注释中的 `…` 不改。

机械统一最终覆盖 12,429 条译文条目，逐文件数量见
`data/mechanical-repairs.json`。

## 范围边界

- AdanGC 模组文件 `zz_adangc_mod.rpy` 被明确排除，并在修复过程中从备份恢复。
- 未新增或删除剧情翻译块；结构前后均为 47,075 个故事块。
- 没有把整个作品的 47,075 个故事块重新译一遍。
- 没有把开放式“后期文风仍可继续润色”包装成逐句已完成。

## 最终校验

```text
files: 49
translated pairs checked: 49595
common UI: 315 strings, 308 localized, 7 intentional technical names
all DesertStalker 0.22.4 body-translation checks passed
```

详细检查项和基线见 `docs/quality-audit.md`。

## 交付验证记录

验证日期：2026-12-07

### 仓库检查与反向自测

| 命令 | 结果 |
|---|---|
| `python tools\check.py --game desertstalker-0224-body-zh` | 通过；52 个包内条目，覆盖断言 49,830 / 49,830 |
| `python tools\selftest.py --game desertstalker-0224-body-zh` | 24 / 24 个注入故障均被拦截，文件逐字节还原 |
| `python tools\check_links.py` | 122 个相对链接，0 断链 |

### 实际游戏同步

实际游戏目录：

```text
C:\Users\Savues\Desktop\DesertStalker-0.22.4-pc
```

`games\desertstalker-0224-body-zh\patch\game` 下的 51 个文件与游戏内对应文件逐一比对
SHA-256，全部一致：

- 49 个 `game/tl/schinese/**/*.rpy` 简中脚本；
- `game/scripts/01_variables.rpy`；
- `game/scripts/computer.rpy`。

`game/zz_desertstalker_zh_body.rpy` 是安装包用于识别安装的注释标记；手动测试游戏中
未加入该文件，不影响翻译。安装器会把它与上述 51 个文件一起安装，共 52 项。

### 安装器与 Release 包烟测

在 Git 忽略的 `work/` 临时目录中建立最小游戏骨架，分别验证仓库签出和 Release
解压包：

| 项目 | 结果 |
|---|---|
| 首次安装 | `Installed 52 files.` |
| 备份清单 | 52 条 |
| 原始文件备份 | SHA-256 与安装前一致 |
| 重复安装 | 不覆盖首次备份，清单仍为 52 条 |
| `.rpyc` | 被覆盖脚本的旧编译文件被删除 |
| 卸载 | 3 个抽样原文件逐字节还原，标记文件和备份目录被清除 |
| 无关文件 | 未改动 |
| 无效游戏目录 | 安装器拒绝，退出码 1 |
| Release 包路径 | 解压后 `tools\install.ps1` / `uninstall.ps1` 可独立完成安装与回滚 |

### Release 包

```text
dist\desertstalker-0224-body-zh-schinese-patch-v1.zip
```

| 项目 | 结果 |
|---|---|
| 大小 | 2.79 MB |
| 条目 | 60 |
| 游戏文件 | 52（49 个简中脚本 + 2 个名称源脚本 + 1 个注释标记） |
| 工具 | 6 |
| AdanGC / `.rpyc` / 校验脚本 | 均不在包内 |
| SHA-256 | `9ac54ebef12ca9a74e3e01ce2302918228da454b6169dd0d8c9c347957484108` |
| 重复构建 | 哈希相同，包可确定性重建 |

### Ren'Py 引擎

使用游戏自带运行时执行：

```powershell
.\lib\py3-windows-x86_64\python.exe .\DesertStalker.py . lint
```

结果：

- lint 退出码 0；
- `schinese` 识别 47,075 个对白块；
- 简体中文脚本无解析或编译错误；
- 启动游戏触发相关 `.rpyc` 重新生成，`log.txt` 无加载错误；
- lint 报告原版 `game/scripts/day22.rpy` 的 7 条缺失标签和多语种既有孤儿翻译。
  未改动这些原版脚本或翻译 ID，本轮不把其算作简中补丁修复。

完整 lint 输出保存在被 Git 忽略的 `work/desertstalker-lint.txt`，不作为发布包内容。
