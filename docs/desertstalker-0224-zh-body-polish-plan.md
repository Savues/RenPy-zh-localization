# DesertStalker 0.22.4 本体简中润色方案与首轮问题清单

## 结论

这次工作应定位为 **对游戏本体现有官方简中的润色与补漏**，不是从英文重新汉化，也不是把模组汉化包冒充成本体汉化。

首轮审计显示：主体译文大多可读，但后期内容存在明显的漏译、人物名按词义误译、角色称谓/术语不统一、少量变量与格式标签损坏，以及若干上下文理解错误。按“先修可验证错误，再做分批润色”的方式处理，风险最低。

> **执行后记（2026-12-07）**：P0、P1 与可机械验证的 P2 问题已处理，人工语义修复
> 74 条，机械统一 12,429 条。最终计数、逐项修复、安装器/Release 包烟测与 Ren'Py
> lint 结果见
> [`games/desertstalker-0224-body-zh/docs/repair-log.md`](../games/desertstalker-0224-body-zh/docs/repair-log.md)
> 和
> [`quality-audit.md`](../games/desertstalker-0224-body-zh/docs/quality-audit.md)。
> 本文保留为首轮审计方案，不再作为最终完成状态。

## 审计基线

| 项目 | 数据 |
|---|---|
| 游戏版本 | DesertStalker 0.22.4 |
| 脚本版本 | Ren'Py 8.4.1 |
| 简中目录 | `game/tl/schinese/` |
| 简中剧情文件 | 56 个 `.rpy` |
| 翻译块 | 47,130 个 |
| 字符串条目 | 3,056 组 `old` / `new` |
| 首轮抽样重点 | `day1`、`day10`、`day13`、`day18`～`day22` |
| 本轮是否改动游戏文件 | 否，仅做审计文档 |

说明：本轮是全量结构扫描加前中后期定点抽样，不等于已经逐句完成 47,130 个翻译块的语义复核。

## 问题分级

### P0：会直接显示错误或缺失内容

| 编号 | 问题 | 位置 | 证据与处理 |
|---|---|---|---|
| P0-01 | 右侧 Codex 的人物条目仍有整段英文未翻译 | `game/tl/schinese/scripts/codex_content.rpy:54`、`:58`、`:110`、`:126` | Emilia、Fairy、Kyra、Fangs 四条长篇人物档案的 `new` 仍等于英文原文。需要按现有中文人物风格补译。 |
| P0-02 | 任务日志的任务标题仍有 15 条英文 | `game/tl/schinese/scripts/quests.rpy:18` 等 | `Till death do us part`、`Friends in low places`、`Pride and prejudice`、`We are different`、`Extension of politics`、`The Nordling`、`Broken`、`Old souls`、`Courting the Crown`、`Freedom or duty`、`All in the family`、`Will curiosity kill the Kat?`、`Center of attention`、`Her majesty`、`History or heresy`。 |
| P0-03 | 两处插值变量中间多了空格，可能无法正确取到角色名 | `game/tl/schinese/scripts/day13.rpy:5829`、`:8235` | `[persistent. mom]` 应为 `[persistent.mom]`；`[persistent. player_name]` 应为 `[persistent.player_name]`。 |
| P0-04 | 两个后期对白块仍未翻译 | `game/tl/schinese/scripts/basement.rpy:1558`、`:1564` | `Now that you're ready, you approach her...` 与 `Z "[A], stand up."` 仍为英文原文。 |
| P0-05 | 人物名 Keen / Towser 被按词义译成“热心 / 大狗” | `game/tl/schinese/scripts/01_variables.rpy:537`～`:543`，并扩散到 `day10.rpy`、`day17.rpy` | 源码 `game/scripts/01_variables.rpy:255-256` 明确把两者定义为角色名。当前译文会让读者误以为是形容词和动物。建议使用固定音译，例如 `Keen = 基恩`、`Towser = 陶瑟`，并全库统一。 |

### P1：语义错误、人物名不统一、格式风险

| 编号 | 问题 | 位置 | 证据与处理 |
|---|---|---|---|
| P1-01 | 后期 `my boys` 被误译为“我的孩子们”，实际是匪帮手下 | `game/tl/schinese/scripts/day20.rpy:342`、`:372`、`:378` | 前后文是 Bfa 在谈手下、战利品和惩罚；同作 `raiders.rpy`、`day10.rpy` 对 `my boys` 多译为“小子们/弟兄们”。应统一为“手下/弟兄们”，不能译成亲属关系。 |
| P1-02 | 角色标题与正文名字不一致 | `codex_content.rpy:70-71`、`:118-119`；`basement.rpy:9320-9321` | Codex 标题仍是 `Ivy`、`Kitty`、`Fairy`，正文却分别使用“常青藤”“小猫咪”“仙女”。需要决定保留现有意译还是全部音译，然后标题、说话人、输入默认名、正文一起改。 |
| P1-03 | 说话人标签仍有英文 `whispering` | `game/tl/schinese/scripts/01_variables.rpy:18-19` | 当前 `new " (whispering)"`，而同类条目已统一为“（低声）”。 |
| P1-04 | 少量格式标签丢失或改变 | `day4.rpy:5116`、`day5.rpy:13612`、`day22.rpy:7000`、`home.rpy:16`、`harem.rpy:5230` | 涉及 `{i}`、`{/i}`、`{size=-5}`、`{w=1}`、`{nw}` 和 `[persistent.dad]`。有些可能是有意省略，需要逐条在游戏内确认，不能批量替换。 |
| P1-05 | 其余英文字符串未覆盖 | `custom_screens.rpy:14`、`:18`；`screens.rpy:330`、`:338` | `Confirm`、`Edit Details`、`Page Up`、`Page Down` 等 UI 文本仍是英文。相比剧情文本优先级低，但属于本体可见文本。 |

### P2：统一性与阅读体验

| 编号 | 问题 | 观察 | 建议 |
|---|---|---|---|
| P2-01 | 第二人称代词混用 | 简中文本中“妳”约 8,188 处、“你”约 12,695 处，另有“您”约 783 处 | 先决定目标风格：若按大陆简体规范，应统一用“你”；若保留现有译者风格，则要保证同一角色、同一语境一致。 |
| P2-02 | 标点和省略号风格不统一 | 中文句末大量使用 ASCII `?`、`!`、`...`，同时也有少量全角标点和 `…` | 建议在游戏字体和文本框实测通过后统一；不要在没有字体验证时全量替换。 |
| P2-03 | 人物名意译/音译混用 | `Keen`、`Towser`、`Red`、`Pepper`、`Fangs`、`Chili`、`Ivy`、`Kitty`、`Fairy` 的处理规则不一致 | 建立专名表：明确哪些是角色名、哪些是绰号；角色名优先音译，明确绰号可意译。 |
| P2-04 | 后期长句有直译痕迹 | 以 `day18`～`day22` 为重点 | 在不改变信息量的前提下拆分长句、减少英语式定语堆叠，保留人物语气和成人内容语域。 |

## 已确认的典型样例

### 1. Keen / Towser 人物名

源码定义：

```renpy
define Ke = Character(_("Keen"), color="#90b949")
define To = Character(_("Towser"), color="#295206")
```

当前译文：

```renpy
old "Keen"
new "热心"

old "Towser"
new "大狗"
```

这会让 `Towser and Keen died...` 变成“大狗和热心的死……”，读者无法判断这是人名，语义和情绪都受损。

### 2. 后期 `my boys`

源码：

```renpy
Bfa "Right now, my boys are dealing with them."
Bfa "My boys are not allowed to take my spoils, unless I give them permission."
```

当前译文：

```renpy
Bfa "现在，我的孩子们正在教训他们。"
Bfa "我的孩子们不准动我的战利品，除非我允许。"
```

这里的 `boys` 是匪帮手下，不是子女。应统一为“手下”或“弟兄们”。

### 3. 缺失/损坏的插值

当前文本：

```renpy
A "所以，[persistent. mom]，我们晚些时候要去服装店，是吗?"
Q "即便如此，[persistent. player_name]，你也不该随意指责。..."
```

应改为：

```renpy
A "所以，[persistent.mom]，我们晚些时候要去服装店，是吗?"
Q "即便如此，[persistent.player_name]，你也不该随意指责。..."
```

这类错误不能靠肉眼只看中文发现，必须用占位符审计脚本逐块比对。

## 术语与风格初稿

以下先按“保留现有正文意译，补齐并统一标签”的保守方案列出；如果决定全库音译，再单独做一次专名迁移。

| 英文 | 现译 | 建议 |
|---|---|---|
| Zone | 「禁区」 | 保留，统一加「」 |
| Wasteland | 废土 | 保留，避免与“荒地/荒野”混用 |
| Decayed | 尸鬼 | 保留 |
| Raiders | 掠夺者 | 保留 |
| Mutants | 变种人 | 保留 |
| Stalker | 潜行者 | 保留 |
| Hive | 蜂巢 | 保留 |
| Elder | 长老 | 保留 |
| Legate | 特使 | 保留，后续核对头衔语境 |
| Queen Merneith | 梅莉奈茨女王 | 保留 |
| Zeta | 泽塔 | 保留 |
| Keen | 热心 | 改为音译（待定：基恩） |
| Towser | 大狗 | 改为音译（待定：陶瑟） |
| Ivy | 常青藤 | 保留正文意译，标题/说话人同步 |
| Kitty | 小猫咪 | 保留正文意译，标题/说话人同步 |
| Fairy | 仙女 | 保留正文意译，标题/输入默认名同步 |

## 执行方案

### 阶段 0：冻结基线

- 固定游戏版本为 0.22.4，记录 `script_version.txt`、文件哈希和简中目录清单。
- 不直接覆盖原游戏文件；在独立工作副本中修改，保留原文件用于回滚。
- 先建立“问题清单 + 术语表 + 占位符检查”三项基线。

### 阶段 1：修 P0，不动长文

- 补齐 4 条 Codex 人物档案。
- 补齐 15 条任务标题。
- 修复 P0-03 的两个插值空格错误。
- 补齐 `basement.rpy` 的两个英文对白块。
- 统一 Keen / Towser 的译名；同步所有出现位置。

此阶段只做“确定的错误”，不进行大范围文风改写，便于回归和逐项验收。

### 阶段 2：后期重点润色

优先顺序：

1. `day20`、`day19`、`day22`：先修上下文误译和长句。
2. `day18`、`day17`、`day13`：处理人物关系、战斗和任务对话。
3. `day10`、`day11`：处理 Hive、Keen/Towser 相关剧情。
4. 最后再处理前期章节和 Codex 长文。

每个章节按“场景批次”交付，不按单句零散修改，避免人物语气和上下文断裂。

### 阶段 3：统一术语、人物名与格式

- 依据术语表批量定位，但逐条人工确认，不使用无上下文全局替换。
- 统一 `[persistent.*]`、`{i}`、`{/i}`、`{w=...}`、`{nw}` 等变量和标签。
- 统一说话人 label、Codex 标题、任务标题和正文用名。
- 统一 `你/妳`、`您` 和标点风格；先做小样本实机确认。

### 阶段 4：QA

- 结构检查：翻译块数量、空译文、残留英文、重复译文、变量和标签完整性。
- 语义抽查：每章至少抽查开场、关键选择、转折、结局和成人场景各一段。
- 实机检查：文本框换行、选项长度、任务日志、Codex、读档/存档界面。
- 回归检查：修改 `.rpy` 后确认 `.rpyc` 已重新编译，且安装/卸载路径正确。

### 阶段 5：交付

- 产物命名明确写“DesertStalker 0.22.4 本体简中润色”，不要与 AdanGC 模组汉化包混用。
- 同时提供安装、卸载和回滚说明。
- 发布说明只声称完成的范围和章节，不写“全量重译”或“完整汉化”这种无法验证的表述。

## 验收标准

- 4 条 Codex 人物档案不再出现整段英文。
- 15 条任务标题不再出现英文。
- `basement.rpy` 的两个对白块为中文。
- 所有 `[persistent.*]` 插值可正常解析，无多余空格。
- `my boys` 等上下文词按角色身份译对。
- Keen / Towser 等人物名全库一致。
- Codex 标题、说话人标签、正文用名一致。
- 抽样章节实机无文本框溢出、无变量原样显示、无标签错误。

## 开工建议

默认按以下方案开始，除非另有指定：

- 保留现有正文的意译名（常青藤、小猫咪、仙女），先修标题和标签不一致。
- Keen / Towser 采用音译并全库统一。
- 第二人称暂保留现有 `妳`，但要建立统一规则，避免同一句中“你/妳”混用。
- 先完成 P0，再开始 `day20`、`day19`、`day22` 的后期润色。

