# AdanGC WT + Gallery Mod 简中汉化记录

## 范围

- 目标是 **AdanGC Mods & Ripson 的 WT + Gallery Mod 0.21.4**，不是 DesertStalker 游戏本体的完整汉化。
- 游戏本体已有官方简体中文；本包只补充 MOD 新增的攻略提示和 Gallery 文案。
- 共 301 条：300 条带提示的选项文本、1 条 Gallery 标题。

## 做法

- 保留 MOD 原始脚本，不覆盖 `ModOptions.rpy` 或 `scripts/*.rpy`。
- `patch/zz_adangc_zh_hints.rpy` 在 `init 1` 覆盖 MOD 定义的提示变量，将颜色标签后的英文提示改为中文。
- `patch/game/tl/schinese/zz_adangc_mod.rpy` 用 Ren'Py `translate schinese strings` 精确匹配 MOD 选项原文。
- MOD 文案的基础译名参考 DesertStalker 0.22.4 官方简体中文语言包；MOD 才有的注释、推荐选项和残缺文案单独人工处理。

## 术语

| 英文 | 中文 |
|---|---|
| Shani | 莎妮 |
| Emilia | 艾米莉亚 |
| Fairy | 仙女 |
| Asha | 阿莎 |
| Kyra | 凯拉 |
| Queen | 女王 |
| Recommended | 推荐选项 |
| Affection | 好感 |

## 修正

- 补回官方简中语言包中 `"I'm getting us a new car"` 缺失的结尾引号。
- 去掉 `(Optional)` 自动注释重复出现的“（可选）”。
- 将 “Submissive Queen / Dominant Queen” 的提示写明为“女王顺从 / 女王强势”，避免误解为玩家服从女王。
- 区分 “Accept the offer” 与 “Take the offer”的译法。

## 验证

- `tools/verify_catalog.py` 校验 301 条翻译、唯一键、非空中文和提示变量保留。
- 安装器已通过安装、重复安装、备份和卸载测试。
- 用户在实机游戏环境测试通过。
