# -*- coding: utf-8 -*-
"""Build machine-readable repair records from the frozen baseline."""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


STR_RE = re.compile(r'^(\s+)(old|new)\s+"((?:[^"\\]|\\.)*)"\s*$')
SAY_RE = re.compile(r'^(?:[A-Za-z][A-Za-z0-9_]*\s+)?"((?:[^"\\]|\\.)*)"$')
Q_RE = re.compile(r'"((?:[^"\\]|\\.)*)"')
PUNCT_RE = re.compile(r"(?<=[\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff])([?!]+)")


def normalize(text: str) -> str:
    text = text.replace("妳", "你")
    text = PUNCT_RE.sub(
        lambda match: "".join("？" if ch == "?" else "！" for ch in match.group(1)),
        text,
    )
    return text.replace("……", "...").replace("…", "...")


def collect(path: Path) -> list[dict]:
    out = []
    block = None
    old = None
    comment = None
    for number, line in enumerate(path.read_text(encoding="utf-8-sig").splitlines(), 1):
        stripped = line.strip()
        if not stripped:
            continue
        if stripped.startswith("#"):
            text = stripped[1:].strip()
            if SAY_RE.match(text):
                comment = Q_RE.findall(text)[-1]
            continue
        match = re.match(r"^translate\s+\S+\s+(\S+):", stripped)
        if match:
            block = match.group(1)
            old = None
            comment = None
            continue
        match = STR_RE.match(line)
        if match:
            kind, value = match.group(2), match.group(3)
            if kind == "old":
                old = value
            elif old is not None:
                out.append({"line": number, "old": old, "new": value})
                old = None
            continue
        if block != "strings" and SAY_RE.match(stripped):
            value = Q_RE.findall(stripped)[-1]
            if comment is not None:
                out.append({"line": number, "old": comment, "new": value})
            comment = None
    return out


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("game_dir", type=Path)
    parser.add_argument("baseline_dir", type=Path)
    parser.add_argument("output_dir", type=Path)
    args = parser.parse_args()

    baseline_tl = args.baseline_dir / "tl-schinese"
    current_tl = args.game_dir / "game" / "tl" / "schinese"
    manual = []
    common = []
    mechanical_by_file: dict[str, int] = {}
    mechanical_entries = 0
    skipped = []

    for current in sorted(current_tl.rglob("*.rpy")):
        if current.name == "zz_adangc_mod.rpy":
            continue
        relative = current.relative_to(current_tl).as_posix()
        baseline = baseline_tl / relative
        if not baseline.exists():
            skipped.append(f"{relative}: no baseline")
            continue
        old_rows = collect(baseline)
        new_rows = collect(current)
        if len(old_rows) != len(new_rows):
            skipped.append(f"{relative}: pair count {len(old_rows)} -> {len(new_rows)}")
            continue
        for before, after in zip(old_rows, new_rows):
            if before["old"] != after["old"]:
                skipped.append(f"{relative}:{after['line']}: source text moved")
                continue
            if before["new"] == after["new"]:
                continue
            auto_expected = normalize(before["new"])
            record = {
                "file": relative,
                "line": after["line"],
                "source": before["old"],
                "before": before["new"],
                "after": after["new"],
            }
            if relative == "common.rpy":
                common.append(record)
            elif after["new"] == auto_expected:
                mechanical_entries += 1
                mechanical_by_file[relative] = mechanical_by_file.get(relative, 0) + 1
            else:
                manual.append(record)

    args.output_dir.mkdir(parents=True, exist_ok=True)
    (args.output_dir / "manual-repairs.json").write_text(
        json.dumps(manual, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    (args.output_dir / "common-ui-repairs.json").write_text(
        json.dumps(common, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    (args.output_dir / "mechanical-repairs.json").write_text(
        json.dumps({
            "entries": mechanical_entries,
            "by_file": dict(sorted(mechanical_by_file.items())),
            "rules": ["妳 -> 你", "CJK-following ?/! -> ？/！", "… -> ..."],
        }, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    if skipped:
        (args.output_dir / "export-warnings.txt").write_text(
            "\n".join(skipped) + "\n",
            encoding="utf-8",
        )

    print(f"manual semantic repairs: {len(manual)}")
    print(f"common UI repairs: {len(common)}")
    print(f"mechanical repairs: {mechanical_entries}")
    print(f"alignment warnings: {len(skipped)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
