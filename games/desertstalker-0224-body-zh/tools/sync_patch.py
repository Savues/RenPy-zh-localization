# -*- coding: utf-8 -*-
"""Copy the repaired DesertStalker body files into patch/game/.

The baseline directory is the untouched 2026-12-06 snapshot:

    work/desertstalker-0224-zh-original-20261206/

Only files that differ from that snapshot are shipped. The AdanGC mod files
are deliberately excluded: they belong to a separate package.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import shutil
from pathlib import Path


SKIP_NAMES = {"zz_adangc_mod.rpy"}


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("game_dir", type=Path)
    parser.add_argument("baseline_dir", type=Path)
    args = parser.parse_args()

    game = args.game_dir / "game"
    tl = game / "tl" / "schinese"
    if not tl.is_dir():
        parser.error(f"missing {tl}")

    root = Path(__file__).resolve().parents[1]
    patch_game = root / "patch" / "game"
    records = []

    source_pairs = [
        (game / "scripts" / "01_variables.rpy",
         args.baseline_dir / "01_variables.rpy",
         "scripts/01_variables.rpy"),
        (game / "scripts" / "computer.rpy",
         args.baseline_dir / "computer.rpy",
         "scripts/computer.rpy"),
    ]
    entries = []
    for current, baseline, rel in source_pairs:
        if current.read_bytes() != baseline.read_bytes():
            entries.append((current, rel))

    baseline_tl = args.baseline_dir / "tl-schinese"
    for current in sorted(tl.rglob("*.rpy")):
        if current.name in SKIP_NAMES:
            continue
        baseline = baseline_tl / current.relative_to(tl)
        rel = "tl/schinese/" + current.relative_to(tl).as_posix()
        if not baseline.exists() or current.read_bytes() != baseline.read_bytes():
            entries.append((current, rel))

    for current, rel in entries:
        destination = patch_game / Path(rel)
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(current, destination)
        records.append({
            "path": rel,
            "sha256": digest(destination),
            "bytes": destination.stat().st_size,
        })

    manifest = root / "data" / "patch-manifest.json"
    manifest.parent.mkdir(parents=True, exist_ok=True)
    manifest.write_text(
        json.dumps(records, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"synced {len(records)} changed body files")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
