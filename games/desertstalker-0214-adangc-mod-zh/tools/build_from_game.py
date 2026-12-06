# -*- coding: utf-8 -*-
"""Rebuild the AdanGC mod Chinese catalog from an installed game copy.

The catalog is deliberately source-string based: the mod's scripts stay
untouched, and Ren'Py applies these strings only when the game language is
Simplified Chinese.

Example:

    python tools/build_from_game.py \
        --mod "C:/Games/DesertStalker/game" \
        --tl  "C:/Games/DesertStalker/game/tl/schinese" \
        --out patch/game/tl/schinese/zz_adangc_mod.rpy
"""
import argparse
import ast
import collections
import io
import json
import os
import re

HINT_VARS = set(
    "adangreen adanred adanrec "
    "shanihp3 shanihptwo shanihp shanisf shanisftwo shanisf3 shanisk shanift "
    "emiliapointl emilia2pointsl emiliapointsub "
    "queensb queendm mcdomqueen mcsubqueen "
    "fairypointh fairy2pointsh fairypointb fairy2pointsb "
    "ashaaffpoint ashaaff2points kyraaffpoint kyraaff2points"
    .split()
)
COLOR_TAGS = ("adangreen", "adanred")
STRING_RE = re.compile(r'"((?:\\.|[^"\\])*)"')
TAG_RE = re.compile(r"\[([A-Za-z_][A-Za-z0-9_]*)\]")
HINT_TAG_RE = re.compile(
    r"\[(?:%s)\]" % "|".join(sorted(HINT_VARS))
)

# These are wording the mod adds after the source sentence. The official
# translation does not contain them, so they are translated here.
ANNOTATIONS = [
    ("(Optional)", "（可选）"),
    ("(First)", "（第一）"),
    ("(Second)", "（第二）"),
    ("(Third)", "（第三）"),
    ("(Check Bedroom Again)", "（再次检查卧室）"),
    ("(Last and go to the bedroom again)", "（最后，再回卧室）"),
    ("(Game Over)", "（游戏结束）"),
    ("(To The Kitchen again)", "（再回厨房）"),
    ("(MC is equal to Queen)", "（男主与女王地位相当）"),
    ("(MC dominates Queen)", "（男主支配女王）"),
    ("(You can see both scenes)", "（可观看两个场景）"),
    ("(Asha Affection -1)", "（阿莎好感 -1）"),
    ("(Asha Affection -2)", "（阿莎好感 -2）"),
]

# The one source line that has an annotation inside the official source text.
MANUAL = {
    "Investigate the apartment":
        "探查公寓",
}

# The official schinese pack has a missing closing quote in this one menu
# string. The MOD uses the same source sentence, so repair it only in our
# overlay rather than copying the publisher defect.
TRANSLATION_OVERRIDES = {
    '"I\'m getting us a new car"':
        '"我要给我们搞辆新车。"',
    '"Sure, they won\'t mind us."':
        '"当然，他们不会介意的。"',
    "Compliment her":
        "赞美她",
    "Take the offer":
        "接受这份提议",
    "Feel her up":
        "爱抚她",
}


def decode(value):
    try:
        return ast.literal_eval('"' + value + '"')
    except (SyntaxError, ValueError):
        return value


def load_translations(root):
    pairs = []
    for dirpath, _, files in os.walk(root):
        for name in files:
            if not name.endswith(".rpy"):
                continue
            path = os.path.join(dirpath, name)
            lines = io.open(path, encoding="utf-8-sig",
                            errors="replace").read().splitlines()
            for idx, line in enumerate(lines):
                old_match = re.match(
                    r'\s*old\s+("(?:\\.|[^"\\])*")\s*$', line)
                if not old_match or idx + 1 >= len(lines):
                    continue
                new_match = re.match(
                    r'\s*new\s+("(?:\\.|[^"\\])*")\s*$',
                    lines[idx + 1])
                if not new_match:
                    continue
                try:
                    old = ast.literal_eval(old_match.group(1))
                    new = ast.literal_eval(new_match.group(1))
                except (SyntaxError, ValueError):
                    continue
                pairs.append((os.path.basename(path), old, new))
    return pairs


def hint_rows(mod_root):
    rows = []
    for dirpath, _, files in os.walk(mod_root):
        for name in sorted(files):
            if not name.endswith(".rpy"):
                continue
            path = os.path.join(dirpath, name)
            rel = os.path.relpath(path, mod_root).replace("\\", "/")
            for lineno, line in enumerate(
                    io.open(path, encoding="utf-8-sig",
                            errors="replace"), 1):
                for match in STRING_RE.finditer(line):
                    raw = match.group(1)
                    tags = [tag for tag in TAG_RE.findall(raw)
                            if tag in HINT_VARS]
                    if not tags:
                        continue
                    rows.append((rel, lineno, decode(raw), tags))
    return rows


def translate_one(source, tags, by_file, all_pairs, filename):
    prefix = ""
    prefix_tag = None
    body = source
    for tag in COLOR_TAGS:
        marker = "[%s]" % tag
        if body.startswith(marker):
            prefix = marker
            prefix_tag = tag
            body = body[len(marker):]
            break
    body = re.sub(r"\s+", " ", HINT_TAG_RE.sub("", body)).strip()

    translated = by_file.get(filename, {}).get(body) or all_pairs.get(body)
    annotations = ""
    if translated is None:
        stripped = body
        for english, chinese in ANNOTATIONS:
            stripped = stripped.replace(english, "")
        stripped = re.sub(r"\s+", " ", stripped).strip()
        translated = (by_file.get(filename, {}).get(stripped)
                      or all_pairs.get(stripped)
                      or MANUAL.get(stripped))
        if translated is not None:
            for english, chinese in ANNOTATIONS:
                if english in body:
                    annotations += chinese
    if translated is None:
        return None

    translated = TRANSLATION_OVERRIDES.get(body, translated)

    for english, chinese in ANNOTATIONS:
        translated = translated.replace(english, chinese)

    if body.count('"') != translated.count('"'):
        raise ValueError(
            "unbalanced quotes after translating %r -> %r" %
            (body, translated))

    result = prefix + translated
    for tag in tags:
        if tag in COLOR_TAGS and tag != prefix_tag:
            result += " [%s]" % tag
    result += annotations
    for tag in tags:
        if tag not in COLOR_TAGS:
            result += " [%s]" % tag
    return re.sub(r"[ \t]+", " ", result).strip()


def build(mod_root, tl_root):
    pairs = load_translations(tl_root)
    by_file = collections.defaultdict(dict)
    all_pairs = {}
    for filename, old, new in pairs:
        by_file[filename].setdefault(old, new)
        all_pairs.setdefault(old, new)

    entries = []
    seen = set()
    problems = []
    for rel, lineno, source, tags in hint_rows(mod_root):
        if source in seen:
            continue
        seen.add(source)
        new = translate_one(source, tags, by_file, all_pairs,
                            os.path.basename(rel))
        if new is None:
            problems.append((rel, lineno, source, tags))
            continue
        entries.append({
            "source": rel + ":" + str(lineno),
            "old": source,
            "new": new,
            "tags": ",".join(tags),
        })
    if problems:
        for rel, lineno, source, tags in problems:
            print("UNTRANSLATED %s:%d %r %r" % (rel, lineno, source, tags))
        raise SystemExit("%d mod strings could not be matched" % len(problems))

    if "Breeding the Queen" not in all_pairs:
        entries.append({
            "source": "mod gallery title",
            "old": "Breeding the Queen",
            "new": "女王受孕",
            "tags": "gallery",
        })
    return entries


def write_catalog(entries, out_path):
    lines = [
        "# Generated by tools/build_from_game.py.",
        "# Source strings belong to AdanGC Mods & Ripson.",
        "",
        "translate schinese strings:",
        "",
    ]
    for entry in entries:
        lines += [
            "    # %s" % entry["source"],
            "    old %s" % json.dumps(entry["old"], ensure_ascii=False),
            "    new %s" % json.dumps(entry["new"], ensure_ascii=False),
            "",
        ]
    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    io.open(out_path, "w", encoding="utf-8", newline="\n").write(
        "\n".join(lines))


def write_audit(entries, out_path):
    lines = ["source\told\tnew\ttags"]
    for entry in entries:
        fields = [entry["source"], entry["old"], entry["new"], entry["tags"]]
        lines.append("\t".join(
            field.replace("\t", "\\t").replace("\n", "\\n")
            for field in fields))
    io.open(out_path, "w", encoding="utf-8", newline="\n").write(
        "\n".join(lines) + "\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mod", required=True,
                        help="the installed mod's game/ directory")
    parser.add_argument("--tl", required=True,
                        help="the game's game/tl/schinese/ directory")
    parser.add_argument("--out", required=True,
                        help="output zz_adangc_mod.rpy")
    parser.add_argument("--audit", default=None,
                        help="optional TSV audit file")
    args = parser.parse_args()

    entries = build(args.mod, args.tl)
    write_catalog(entries, args.out)
    if args.audit:
        write_audit(entries, args.audit)
    print("wrote %d catalog entries to %s" % (len(entries), args.out))


if __name__ == "__main__":
    main()
