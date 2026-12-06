# -*- coding: utf-8 -*-
"""Fill the untranslated Ren'Py common-interface strings.

Ren'Py ships an official Simplified Chinese translation for its own common
dialogue/UI. The strings removed or renamed since the version bundled with
DesertStalker 0.22.4 are translated below and reviewed in context.

Only entries whose current ``new`` value still equals ``old`` are touched.
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


MANUAL = {
    "DejaVu Sans": "DejaVu Sans",
    "Opendyslexic": "Opendyslexic",
    "Self-voicing support is limited when using a touch screen.":
        "使用触摸屏时，机器朗读支持有限。",
    "⬆": "⬆",
    "⬇": "⬇",
    "Translation identifier: [identifier]": "翻译标识：[identifier]",
    " translates [tl.filename]:[tl.linenumber]": " 对应 [tl.filename]:[tl.linenumber]",
    "\\n{color=#fff}Copied to clipboard.{/color}":
        "\\n{color=#fff}已复制到剪贴板。{/color}",
    "An error has occured:": "发生错误：",
    "Checking for updates.": "正在检查更新。",
    "Finishing up.": "正在收尾。",
    "Proceed": "继续",
    "An error occured when trying to download game data:":
        "尝试下载游戏数据时发生错误：",
    "Renderer": "渲染器",
    "Automatically Choose": "自动选择",
    "Force GL Renderer": "强制使用 GL 渲染器",
    "Force ANGLE Renderer": "强制使用 ANGLE 渲染器",
    "Force GLES Renderer": "强制使用 GLES 渲染器",
    "Force GL2 Renderer": "强制使用 GL2 渲染器",
    "Force ANGLE2 Renderer": "强制使用 ANGLE2 渲染器",
    "Force GLES2 Renderer": "强制使用 GLES2 渲染器",
    "Enable (No Blocklist)": "启用（不应用黑名单）",
    "Powersave": "节能模式",
    "Framerate": "帧率",
    "Screen": "屏幕",
    "60": "60",
    "30": "30",
    "Tearing": "画面撕裂",
    "Changes will take effect the next time this program is run.":
        "更改将在下次启动本程序时生效。",
    "Performance Warning": "性能警告",
    "This computer is using software rendering.": "此电脑正在使用软件渲染。",
    "This game requires use of GL2 that can't be initialised.":
        "本游戏需要 GL2，但无法初始化。",
    "This computer has a problem displaying graphics: [problem].":
        "此电脑的图形显示出现问题：[problem]。",
    "Its graphics drivers may be out of date or not operating correctly. This can lead to slow or incorrect graphics display.":
        "其显卡驱动可能已过期或工作不正常，这可能导致图形显示缓慢或错误。",
    "The {a=edit:1:log.txt}log.txt{/a} file may contain information to help you determine what is wrong with your computer.":
        "{a=edit:1:log.txt}log.txt{/a} 文件中可能包含有助于判断电脑问题的信息。",
    "More details on how to fix this can be found in the {a=[url]}documentation{/a}.":
        "更多修复方法的详细信息，请参阅{a=[url]}文档{/a}。",
    "Continue, Show this warning again": "继续，并再次显示此警告",
    "Continue, Don't show warning again": "继续，不再显示此警告",
    "Change render options": "更改渲染选项",
    "Select Gamepad to Calibrate": "选择要校准的游戏手柄",
    "No Gamepads Available": "没有可用的游戏手柄",
    "Calibrating [name] ([i]/[total])": "正在校准 [name]（[i]/[total]）",
    "Press or move the '[control!s]' [kind].": "请按下或移动“[control!s]”[kind]。",
    "Open": "打开",
    "Opens the traceback.txt file in a text editor.": "用文本编辑器打开 traceback.txt 文件。",
    "Copy BBCode": "复制 BBCode",
    "Copies the traceback.txt file to the clipboard as BBcode for forums like https://lemmasoft.renai.us/.":
        "将 traceback.txt 文件以 BBCode 格式复制到剪贴板，适用于 https://lemmasoft.renai.us/ 等论坛。",
    "Copy Markdown": "复制 Markdown",
    "Copies the traceback.txt file to the clipboard as Markdown for Discord.":
        "将 traceback.txt 文件以 Markdown 格式复制到剪贴板，适用于 Discord。",
    "An exception has occurred.": "发生了一个异常。",
    "Rollback": "回滚",
    "Attempts a roll back to a prior time, allowing you to save or choose a different choice.":
        "尝试回滚到之前的时间点，以便存档或选择其他选项。",
    "Ignore": "忽略",
    "Ignores the exception, allowing you to continue.": "忽略异常并继续运行。",
    "Ignores the exception, allowing you to continue. This often leads to additional errors.":
        "忽略异常并继续运行。这通常会导致更多错误。",
    "Reload": "重新加载",
    "Reloads the game from disk, saving and restoring game state if possible.":
        "尽可能保存并恢复游戏状态，然后从磁盘重新加载游戏。",
    "Console": "控制台",
    "Opens a console to allow debugging the problem.": "打开控制台以调试问题。",
    "Quits the game.": "退出游戏。",
    "Parsing the script failed.": "解析脚本失败。",
    "Click to play the video.": "点击播放视频。",
    "Mono Audio": "单声道音频",
    "Kerning": "字距调整",
    "Self-Voicing and Audio": "机器朗读与音频",
    "mono audio": "单声道音频",
    "font kerning": "字体字距",
    "An error has occurred:": "发生错误：",
    "%b %d, %H:%M": "%b %d, %H:%M",
}

STRING_RE = re.compile(r'^(\s+)(old|new)\s+"((?:[^"\\]|\\.)*)"\s*$')


def load_pairs(path: Path) -> dict[str, str]:
    pairs: dict[str, str] = {}
    old = None
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        match = STRING_RE.match(line)
        if not match:
            continue
        kind, value = match.group(2), match.group(3)
        if kind == "old":
            old = value
        elif old is not None:
            pairs[old] = value
            old = None
    return pairs


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--common", type=Path, required=True)
    parser.add_argument("--official", type=Path, required=True)
    parser.add_argument("--report", type=Path, required=True)
    args = parser.parse_args()

    official = load_pairs(args.official)
    lines = args.common.read_text(encoding="utf-8-sig").splitlines(keepends=True)
    old = None
    changes = []
    out = []

    for line in lines:
        match = STRING_RE.match(line.rstrip("\r\n"))
        if match:
            kind, value = match.group(2), match.group(3)
            if kind == "old":
                old = value
            elif old is not None:
                if value == old:
                    if old in MANUAL:
                        new = MANUAL[old]
                        source = "manual-8.4.1"
                    elif old in official and official[old] != old:
                        new = official[old]
                        source = "renpy-official-schinese"
                    else:
                        new = value
                        source = "kept-verbatim"
                    if new != value:
                        ending = line[len(line.rstrip("\r\n")):]
                        line = f'{match.group(1)}new "{new}"{ending}'
                        changes.append({
                            "old": old,
                            "new": new,
                            "source": source,
                        })
                old = None
        out.append(line)

    args.common.write_bytes("".join(out).encode("utf-8"))
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(
        json.dumps(changes, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"updated {len(changes)} common-UI strings")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
