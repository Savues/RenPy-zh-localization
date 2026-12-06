# DesertStalker 0.21.4 — AdanGC WT + Gallery 模组汉化包

> **这不是《DesertStalker》游戏本体的汉化。**
>
> 本包只汉化第三方 **AdanGC Mods & Ripson 的 WT + Gallery Mod 0.21.4**。
> 游戏本体剧情继续使用 DesertStalker 官方简体中文语言包。

| 项目 | 数值 |
|---|---|
| 包类型 | 第三方模组汉化包 |
| 适配模组 | AdanGC WT + Gallery Mod 0.21.4 |
| 汉化内容 | 300 条攻略提示选项 + 1 条 Gallery 标题 |
| MOD 词条覆盖 | **301 / 301（100%）** |
| 字体 | 使用游戏客户端自带的官方中文字体 |
| 安装器 | PowerShell，Windows 自带 |

## 安装前确认

- 已安装 AdanGC WT + Gallery Mod 0.21.4
- 游戏目录中存在 `game\ModOptions.rpy`
- 游戏内已启用官方简体中文（`schinese`）

如果原 MOD 尚未安装，请先安装原 MOD；本包不会替你安装模组本体。

## 安装

1. 完全关闭游戏。
2. 解压本压缩包。
3. 在解压后的目录打开 PowerShell，执行：

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File tools\install.ps1 "<游戏根目录>"
```

例如：

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File tools\install.ps1 "D:\Games\DesertStalker"
```

4. 启动游戏并选择简体中文。

安装器会放入以下两个文件：

```text
game\zz_adangc_zh_hints.rpy
game\tl\schinese\zz_adangc_mod.rpy
```

覆盖前的原文件会备份到：

```text
game\.adangc_zh_backup\
```

本包不会替换 MOD 原始脚本，也不会修改游戏本体剧情文件。

## 手动安装

关闭游戏后，把包内文件按下列路径复制：

```text
game\zz_adangc_zh_hints.rpy
  -> <游戏目录>\game\zz_adangc_zh_hints.rpy

game\tl\schinese\zz_adangc_mod.rpy
  -> <游戏目录>\game\tl\schinese\zz_adangc_mod.rpy
```

如果目标位置存在同名 `.rpyc`，删除后再启动。

## 卸载

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File tools\uninstall.ps1 "<游戏根目录>"
```

卸载器会恢复安装前的文件。手动安装的用户直接删除上述两个覆盖文件即可。

## 常见问题

**安装器提示找不到 `ModOptions.rpy`**

原 MOD 没有安装到该游戏目录，或者传入的不是游戏根目录。

**提示文字仍是英文**

确认游戏语言是简体中文，并删除以下同名编译文件后重启：

```text
game\zz_adangc_zh_hints.rpyc
game\tl\schinese\zz_adangc_mod.rpyc
```

**更换了 MOD 版本**

本包按 0.21.4 的原始字符串精确匹配。新版本新增或改写的提示可能仍显示英文，但不会改坏 MOD。

## 验证状态

- 301 条 MOD 文案全部中文化
- 颜色标签、角色变量和数值提示标签全部保留
- 安装、重复安装、备份与卸载已验证
- 用户已在实际游戏环境测试通过

## 版权

DesertStalker 与 AdanGC WT + Gallery Mod 的版权归各自作者所有。本包是非官方同人汉化补丁，不包含游戏本体、MOD 原始脚本、图像、音频或字体。
