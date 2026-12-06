# DesertStalker 0.22.4 本体简中润色与补漏

这是对 **DesertStalker 0.22.4 随游戏提供的官方简体中文**所做的修复包。

它不是从英文重做整部作品的完整汉化，也不包含 AdanGC WT + Gallery 模组汉化。

## 这个包修了什么

- 补齐 Codex 中四条整段英文人物档案
- 补齐 15 条英文任务标题
- 修复会原样显示成 `[persistent. mom]` 的损坏变量
- 补齐地下室中两处英文对白和两处残留英文语气词
- 统一人名：`Keen = 基恩`、`Towser = 陶瑟`
- 同步默认名、Codex 标题、说话人标签和正文
- 修正后期 `my boys` 被译成亲属的问题
- 修复多处 `{i}`、`{size}`、`{w}`、`{nw}` 和缺失角色变量
- 补齐 Ren'Py 通用界面的英文文本：155 条采用 Ren'Py 官方简中，61 条人工补译
- 统一简体第二人称“你”、全角问号感叹号和 `...` 省略号

## 安装

1. **完全关闭游戏。**
2. 解压本压缩包。
3. 在解压目录打开 PowerShell，运行：

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File tools\install.ps1 "D:\Games\DesertStalker-0.22.4-pc"
```

把示例路径换成你的游戏目录。安装器不会联网，也不需要 Python。

4. 启动游戏，在语言设置中选择 **简体中文**。

安装器会把被覆盖的原文件保存到：

```text
game\.desertstalker_zh_body_backup\
```

## 卸载

先关闭游戏，再运行：

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File tools\uninstall.ps1 "D:\Games\DesertStalker-0.22.4-pc"
```

安装器会按清单恢复原文件，并删除本补丁新增的标记文件。

## 与模组汉化包共存

本包只修订游戏本体，不包含、也不会覆盖：

```text
game\tl\schinese\zz_adangc_mod.rpy
```

因此可以和 AdanGC WT + Gallery 模组汉化包同时使用。两者的安装顺序不限。

## 验证结果

- 49 个简体中文脚本、49,595 个可解析译文对通过结构校验
- 15 条任务标题无英文残留
- 四条 Codex 长档案无英文残留
- 无损坏的 `[persistent.*]` 插值
- 无中文后的 ASCII `?` / `!`
- 无残余 `妳`
- 通用界面 315 条：308 条中文，7 条技术名称按惯例保留

字体由游戏本体提供，本包不附带字体文件。

仅适用于 **DesertStalker 0.22.4 / Ren'Py 8.4.1**，不是 WildCats 模组补丁。
