# -*- coding: utf-8 -*-
"""Verify the DesertStalker 0.22.4 body-translation repair package."""
from __future__ import annotations

import collections
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PATCH = ROOT / "patch" / "game"
TL = PATCH / "tl" / "schinese"

STRING_RE = re.compile(r'^(\s+)(old|new)\s+"((?:[^"\\]|\\.)*)"\s*$')
SAY_RE = re.compile(r'^(?:[A-Za-z][A-Za-z0-9_]*\s+)?"((?:[^"\\]|\\.)*)"$')
QUOTED_RE = re.compile(r'"((?:[^"\\]|\\.)*)"')
TAG_RE = re.compile(r"\{[^{}]+\}")
VAR_RE = re.compile(r"\[[^\]]+\]")
CJK_RE = re.compile(r"[\u3400-\u9fff]")
LATIN_WORD_RE = re.compile(r"[A-Za-z]{2,}")
BAD_CJK_PUNCT_RE = re.compile(r"(?<=[\u3400-\u9fff])[?!]")

COMMON_KEEP = {
    "DejaVu Sans",
    "Opendyslexic",
    "%b %d, %H:%M",
    "⬆",
    "⬇",
    "60",
    "30",
}

SCRIPT_KEEP = {
    "[fairy_name]",
    "[kitty_name]",
    "[ivy_name]",
    "???",
    "<",
    ">",
    "[preferences.desktop_rollback_side!tc]",
    '\\"[persistent.player_name]\\"',
    '\\"...\\"',
    "...",
}

QUEST_TITLES = {
    "Till death do us part": "至死不渝",
    "Friends in low places": "底层之交",
    "Pride and prejudice": "傲慢与偏见",
    "We are different": "我们不一样",
    "Extension of politics": "政治的延伸",
    "The Nordling": "北境来客",
    "Broken": "破碎",
    "Old souls": "旧日灵魂",
    "Courting the Crown": "向王冠求爱",
    "Freedom or duty": "自由还是责任",
    "All in the family": "家族之内",
    "Will curiosity kill the Kat?": "好奇心会害死卡特吗？",
    "Center of attention": "众人焦点",
    "Her majesty": "女王陛下",
    "History or heresy": "历史还是异端",
}

NAME_CHECKS = {
    "Keen": "基恩",
    "Towser": "陶瑟",
}

problems: list[str] = []


def fail(message: str) -> None:
    problems.append(message)


def files() -> list[Path]:
    return sorted(TL.rglob("*.rpy"))


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8-sig")


def unquote(line: str) -> str | None:
    matches = QUOTED_RE.findall(line)
    return matches[-1] if matches else None


def collect_pairs(path: Path) -> list[tuple[str, str, int]]:
    """Return (source, translation, line number) pairs."""
    pairs: list[tuple[str, str, int]] = []
    block = None
    old = None
    last_comment = None
    for number, line in enumerate(read(path).splitlines(), 1):
        stripped = line.strip()
        if not stripped:
            continue
        if stripped.startswith("#"):
            comment = stripped[1:].strip()
            if SAY_RE.match(comment):
                last_comment = unquote(comment)
            continue
        match = re.match(r"^translate\s+\S+\s+(\S+):", stripped)
        if match:
            block = match.group(1)
            old = None
            last_comment = None
            continue
        match = STRING_RE.match(line)
        if match:
            kind, value = match.group(2), match.group(3)
            if kind == "old":
                old = value
            elif old is not None:
                pairs.append((old, value, number))
                old = None
            continue
        if block != "strings" and SAY_RE.match(stripped):
            value = unquote(stripped)
            if value is not None and last_comment is not None:
                pairs.append((last_comment, value, number))
            last_comment = None
    return pairs


def all_pairs() -> tuple[list[tuple[str, str, str, int]], dict[str, list[tuple[str, str, int]]]]:
    flat = []
    by_name = {}
    for path in files():
        relative = path.relative_to(TL).as_posix()
        pairs = collect_pairs(path)
        by_name[relative] = pairs
        flat.extend((relative, old, new, number) for old, new, number in pairs)
    return flat, by_name


def tag_stack(text: str) -> list[str]:
    paired = {"i", "b", "u", "s", "a", "color", "size"}
    stack = []
    for token in TAG_RE.findall(text):
        if token.startswith("#"):
            continue
        if token.startswith("/"):
            name = token[1:].split("=", 1)[0]
            if name in paired:
                if not stack or stack[-1] != name:
                    return ["<mismatched:%s>" % token]
                stack.pop()
        else:
            name = token.split("=", 1)[0]
            if name in paired:
                stack.append(name)
    return stack


def plain_text(text: str) -> str:
    text = TAG_RE.sub("", text)
    text = VAR_RE.sub("", text)
    text = re.sub(r"\\(.)", r"\1", text)
    return text.strip()


def variable_loss_allowed(relative: str, source: str, variable: str) -> bool:
    if relative == "scripts/quest_log.rpy" and variable.startswith("[renpy.substitute("):
        return True
    if (
        relative == "scripts/quests.rpy"
        and variable == "[A]"
        and source.startswith("[A] has been contemplating")
    ):
        return True
    return False


def check_mechanics() -> None:
    for path in files():
        relative = path.relative_to(TL).as_posix()
        text = read(path)
        for number, line in enumerate(text.splitlines(), 1):
            if line.lstrip().startswith("#"):
                continue
            if "妳" in line:
                fail(f"{relative}:{number}: residual 妳")
            if "[persistent. " in line:
                fail(f"{relative}:{number}: malformed persistent interpolation")
            if BAD_CJK_PUNCT_RE.search(line):
                fail(f"{relative}:{number}: ASCII ?/! after CJK")
            for quote in QUOTED_RE.findall(line):
                if "…" in quote:
                    fail(f"{relative}:{number}: Unicode ellipsis remains in text")


def check_translation_content(flat) -> None:
    for relative, old, new, number in flat:
        if relative == "style_update.rpy":
            continue
        if relative == "common.rpy" and old in COMMON_KEEP:
            if new != old:
                fail(f"{relative}:{number}: common kept string changed: {old!r}")
            continue
        clean = plain_text(new)
        has_latin = re.search(r"[A-Za-z]", clean) is not None
        if (
            new == old
            and has_latin
            and new not in SCRIPT_KEEP
            and relative != "common.rpy"
        ):
            fail(f"{relative}:{number}: untranslated string remains: {old!r}")

        if has_latin and not CJK_RE.search(clean):
            technical = (
                new in COMMON_KEEP
                or new in SCRIPT_KEEP
                or (relative == "scripts/01_variables.rpy" and VAR_RE.fullmatch(new))
            )
            if not technical:
                fail(f"{relative}:{number}: English-only translation remains: {new!r}")

        old_tags = collections.Counter(TAG_RE.findall(old))
        new_tags = collections.Counter(TAG_RE.findall(new))
        for tag, count in old_tags.items():
            if new_tags[tag] >= count:
                continue
            fail(f"{relative}:{number}: source tag {tag!r} lost")

        old_variables = collections.Counter(VAR_RE.findall(old))
        new_variables = collections.Counter(VAR_RE.findall(new))
        for variable, count in old_variables.items():
            if new_variables[variable] >= count:
                continue
            if variable_loss_allowed(relative, old, variable):
                continue
            fail(f"{relative}:{number}: source interpolation {variable!r} lost")

def mapping(pairs: list[tuple[str, str, int]]) -> dict[str, str]:
    return {old: new for old, new, _ in pairs}


def check_targets(by_name) -> None:
    source_vars = PATCH / "scripts" / "01_variables.rpy"
    source = read(source_vars)
    for expected in (
        'default persistent.player_name = "扎顿"',
        'default persistent.W_name = "扎赫拉"',
        'default persistent.S_name = "莎妮"',
        'default persistent.A_name = "艾因"',
        'default ivy_name = "常青藤"',
        'default fairy_name = "仙女"',
        'default kitty_name = "小猫咪"',
    ):
        if expected not in source:
            fail(f"scripts/01_variables.rpy: missing {expected!r}")

    computer = read(PATCH / "scripts" / "computer.rpy")
    if '$ ivy_name = "尤娜"' not in computer:
        fail("scripts/computer.rpy: Yuna default name is not localized")

    variables = mapping(by_name["scripts/01_variables.rpy"])
    for old, expected in NAME_CHECKS.items():
        if variables.get(old) != expected:
            fail(f"01_variables: {old!r} should be {expected!r}, got {variables.get(old)!r}")
    if variables.get(" (whispering)") != "（低声）":
        fail("01_variables: whispered speaker suffix is not localized")

    quests = mapping(by_name["scripts/quests.rpy"])
    for old, expected in QUEST_TITLES.items():
        if quests.get(old) != expected:
            fail(f"quests: {old!r} should be {expected!r}, got {quests.get(old)!r}")

    codex = mapping(by_name["scripts/codex_content.rpy"])
    for old, expected in {"Ivy": "常青藤", "Kitty": "小猫咪"}.items():
        if codex.get(old) != expected:
            fail(f"codex: {old!r} should be {expected!r}")
    for prefix in (
        "She is a slave who appears to be quite content",
        "I found her in chains",
        "Brash, aggressive, intelligent and voracious",
        "Only recently have I found out",
    ):
        matches = [new for old, new in codex.items() if old.startswith(prefix)]
        if not matches or not CJK_RE.search(matches[0]) or matches[0].startswith(prefix):
            fail(f"codex: long entry still untranslated: {prefix!r}")

    basement = mapping(by_name["scripts/basement.rpy"])
    if basement.get("Fairy") != "仙女":
        fail("basement: Fairy title mismatch")
    basement_pairs = by_name["scripts/basement.rpy"]
    for old in ("Now that you're ready, you approach her...", "[A], stand up."):
        translated = [new for source, new, _ in basement_pairs if source == old]
        if not translated or translated[0] == old:
            fail(f"basement: English dialogue remains: {old!r}")

    for relative in ("scripts/day10.rpy", "scripts/day8.rpy", "scripts/day17.rpy"):
        text = read(TL / relative)
        for banned in ("热心", "大狗"):
            if banned in text:
                fail(f"{relative}: old character-name translation {banned!r} remains")

    day20 = read(TL / "scripts" / "day20.rpy")
    for expected in (
        "杀了我两个儿子的女人",
        "我的手下正在教训他们",
        "我的手下不准动我的战利品",
        "而不是分给手下们",
    ):
        if expected not in day20:
            fail(f"day20: missing repair {expected!r}")

def check_specific_text() -> None:
    checks = {
        "scripts/convis_ain.rpy": ("[persistent.mom!c]",),
        "scripts/day19.rpy": ("[persistent.player_name!c]",),
        "scripts/day5.rpy": ("{size=-5}",),
        "scripts/day22.rpy": ("{i}*深喉咕啾声*{/i}",),
        "scripts/home.rpy": ("{w=1}{nw}",),
        "scripts/day8.rpy": ("你射错目标了，[I]。",),
        "scripts/kitchen.rpy": ("很容易的，[Z]。",),
        "scripts/custom_screens.rpy": ('new "确认"', 'new "编辑资料"'),
        "scripts/screens.rpy": ('new "Page Up 键"', 'new "Page Down 键"'),
        "scripts/day13.rpy": (
            "[persistent.mom]",
            "[persistent.player_name]",
            "...作为一位{i}女王{/i}...",
        ),
    }
    for relative, needles in checks.items():
        text = read(TL / relative)
        for needle in needles:
            if needle not in text:
                fail(f"{relative}: expected repaired text missing: {needle!r}")

    day13 = read(TL / "scripts" / "day13.rpy")
    if "得到些许爱呢" in day13:
        fail("day13: hallucinated subtitle remains")
    day5 = read(TL / "scripts" / "day5.rpy")
    if "{size=-3}" in day5:
        fail("day5: size=-3 remains")

    harem = read(TL / "scripts" / "harem.rpy")
    if 'S "不用客气，[persistent.dad]..."' not in harem:
        fail("harem: dropped [persistent.dad] remains")
    if 'F "{i}*哼歌*{/i}"' not in harem:
        fail("harem: humming emphasis is incomplete")

    day4 = read(TL / "scripts" / "day4.rpy")
    if "{i}你和[W]同意" not in day4:
        fail("day4: missing {i} tag")

    credits = read(TL / "scripts" / "credits.rpy")
    for needle in ("{size=22}开发者:", "{size=30}{color=#9f8461}部{/color}{/size}"):
        if needle not in credits:
            fail(f"credits: missing tag repair {needle!r}")


def check_common(by_name) -> None:
    pairs = by_name.get("common.rpy", [])
    if len(pairs) != 315:
        fail(f"common.rpy: expected 315 strings, found {len(pairs)}")
    same = {old for old, new, _ in pairs if old == new}
    unexpected = same - COMMON_KEEP
    missing = COMMON_KEEP - same
    if unexpected:
        fail(f"common.rpy: untranslated leftovers: {sorted(unexpected)!r}")
    if missing:
        fail(f"common.rpy: expected verbatim UI strings missing: {sorted(missing)!r}")


def main() -> int:
    if not TL.is_dir():
        fail(f"missing translation tree: {TL}")
    else:
        if (TL / "zz_adangc_mod.rpy").exists():
            fail("body patch must not ship zz_adangc_mod.rpy")
        check_mechanics()
        flat, by_name = all_pairs()
        check_translation_content(flat)
        check_targets(by_name)
        check_specific_text()
        check_common(by_name)
        files_count = len(files())
        pairs_count = len(flat)
        if files_count < 45:
            fail(f"translation tree looks incomplete: only {files_count} .rpy files")
        if pairs_count < 49000:
            fail(f"translation coverage looks incomplete: only {pairs_count} pairs")

    if problems:
        print(f"{len(problems)} problem(s):")
        for problem in problems:
            print(f"- {problem}")
        return 1

    print(f"files: {files_count}")
    print(f"translated pairs checked: {pairs_count}")
    print("common UI: 315 strings, 308 localized, 7 intentional technical names")
    print("all DesertStalker 0.22.4 body-translation checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
