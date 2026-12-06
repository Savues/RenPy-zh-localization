# -*- coding: utf-8 -*-
"""Apply the approved Simplified Chinese mechanical normalizations.

This tool never edits comments. It only rewrites text inside quoted strings in
game/tl/schinese/**/*.rpy:

* ``妳`` -> ``你``
* ASCII ``?`` / ``!`` after a CJK character -> full-width ``？`` / ``！``
* Unicode ellipsis -> the project's preferred three ASCII dots

Run without ``--write`` for a dry run.
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path


CJK = re.compile(r"[\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff]")
PUNCT = re.compile(r"(?<=[\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff])([?!]+)")


def rewrite_text(text: str) -> str:
    text = text.replace("妳", "你")
    text = PUNCT.sub(
        lambda m: "".join("？" if ch == "?" else "！" for ch in m.group(1)),
        text,
    )
    return text.replace("……", "...").replace("…", "...")


def rewrite_quoted(line: str) -> str:
    out: list[str] = []
    i = 0
    while i < len(line):
        if line[i] == "#":
            out.append(line[i:])
            break
        if line[i] not in "\"'":
            out.append(line[i])
            i += 1
            continue

        quote = line[i]
        out.append(quote)
        i += 1
        buf: list[str] = []
        while i < len(line):
            ch = line[i]
            if ch == "\\" and i + 1 < len(line):
                buf.append(line[i : i + 2])
                i += 2
                continue
            if ch == quote:
                break
            buf.append(ch)
            i += 1
        out.append(rewrite_text("".join(buf)))
        if i < len(line):
            out.append(line[i])
            i += 1
    return "".join(out)


def normalize_file(path: Path, write: bool) -> tuple[int, int, int]:
    raw = path.read_bytes()
    bom = raw.startswith(b"\xef\xbb\xbf")
    text = raw.decode("utf-8-sig")
    old_you = text.count("妳")
    old_punct = len(PUNCT.findall(text))
    old_ellipsis = text.count("…")

    lines = text.splitlines(keepends=True)
    changed = []
    for line in lines:
        if line.lstrip().startswith("#"):
            changed.append(line)
        else:
            changed.append(rewrite_quoted(line))
    new_text = "".join(changed)

    if write and new_text != text:
        data = new_text.encode("utf-8")
        if bom:
            data = b"\xef\xbb\xbf" + data
        path.write_bytes(data)
    return old_you, old_punct, old_ellipsis


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("game_dir", type=Path)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()

    tl = args.game_dir / "game" / "tl" / "schinese"
    if not tl.is_dir():
        parser.error(f"not a DesertStalker game directory with game/tl/schinese: {args.game_dir}")

    totals = [0, 0, 0]
    # The AdanGC mod has its own package and must not be folded into a body patch.
    files = sorted(p for p in tl.rglob("*.rpy") if p.name != "zz_adangc_mod.rpy")
    for path in files:
        counts = normalize_file(path, args.write)
        totals = [a + b for a, b in zip(totals, counts)]

    mode = "updated" if args.write else "dry run"
    print(f"{mode}: {len(files)} files")
    print(f"妳 -> 你: {totals[0]}")
    print(f"CJK ?!/! -> full-width: {totals[1]}")
    print(f"ellipsis -> ...: {totals[2]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
