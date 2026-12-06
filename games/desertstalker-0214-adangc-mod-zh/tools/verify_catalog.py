# -*- coding: utf-8 -*-
"""Validate the shipped AdanGC mod translation catalog."""
import ast
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "patch" / "game" / "tl" / "schinese" / "zz_adangc_mod.rpy"
HINTS = ROOT / "patch" / "zz_adangc_zh_hints.rpy"
EXPECTED = 301

OLD_RE = re.compile(r'^\s*old\s+("(?:\\.|[^"\\])*")\s*$')
NEW_RE = re.compile(r'^\s*new\s+("(?:\\.|[^"\\])*")\s*$')
TAG_RE = re.compile(r"\[([A-Za-z_][A-Za-z0-9_]*)\]")


def fail(message):
    print("FAIL " + message)
    return 1


def main():
    problems = 0
    lines = CATALOG.read_text(encoding="utf-8-sig").splitlines()
    pairs = []
    i = 0
    while i + 1 < len(lines):
        old_match = OLD_RE.match(lines[i])
        new_match = NEW_RE.match(lines[i + 1])
        if old_match and new_match:
            pairs.append((
                ast.literal_eval(old_match.group(1)),
                ast.literal_eval(new_match.group(1)),
                i + 1,
            ))
            i += 2
        else:
            i += 1

    if len(pairs) != EXPECTED:
        problems += fail("expected %d pairs, found %d" % (EXPECTED, len(pairs)))

    old_values = [old for old, _, _ in pairs]
    if len(set(old_values)) != len(old_values):
        problems += fail("catalog contains duplicate old strings")

    for old, new, line in pairs:
        if not new.strip():
            problems += fail("empty translation at line %d" % line)
        if "\ufffd" in new:
            problems += fail("replacement character at line %d" % line)
        old_tags = set(TAG_RE.findall(old))
        new_tags = set(TAG_RE.findall(new))
        missing = sorted(old_tags - new_tags)
        if missing:
            problems += fail(
                "line %d dropped tags %s" % (line, ", ".join(missing)))
        body = re.sub(r"\[[^\]]*\]|\{[^}]*\}", "", new)
        if re.search(r"[A-Za-z]{2,}", body):
            problems += fail("English text remains at line %d: %r" % (line, new))

    hint_text = HINTS.read_text(encoding="utf-8-sig")
    assignments = re.findall(r"^\s{4}([A-Za-z_][A-Za-z0-9_]*)\s*=",
                             hint_text, re.MULTILINE)
    if len(assignments) != 25 or len(set(assignments)) != 25:
        problems += fail(
            "expected 25 unique hint variables, found %d" % len(assignments))

    if problems:
        return 1
    print("catalog: %d pairs, %d unique keys, 25 hint variables -- OK" %
          (len(pairs), len(set(old_values))))
    return 0


if __name__ == "__main__":
    sys.exit(main())
