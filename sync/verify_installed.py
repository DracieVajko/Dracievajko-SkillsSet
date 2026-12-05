#!/usr/bin/env python3
"""Check that every installed skill matches the version recorded in the collection.

Reads `sync/manifest.json` (the collection in installer schema) and compares the
installed `SKILL.md` of each skill with the recorded hash, line endings
normalised, so a CRLF checkout is not reported as a difference.

Exit codes
    0 = every installed skill matches the collection
    1 = at least one skill is missing or differs, or the manifest cannot be read

Usage
    python sync/verify-installed.py
    python sync/verify-installed.py --json
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

try:
    from _common import INSTALL_ROOTS, DataError, read_json, sha256_file
except ImportError:  # imported by a test that did not put sync/ on sys.path
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from _common import INSTALL_ROOTS, DataError, read_json, sha256_file

SYNC_DIR = Path(__file__).resolve().parent
MANIFEST = SYNC_DIR / "manifest.json"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="machine-readable output")
    args = parser.parse_args()

    if not MANIFEST.is_file():
        print(f"manifest not found: {MANIFEST}", file=sys.stderr)
        return 1

    try:
        collection = read_json(MANIFEST, "manifest.json")
    except DataError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    ok, differs, missing = [], [], []
    for skill in collection.get("skills", []):
        name = skill["name"]
        root = INSTALL_ROOTS.get(skill.get("root"), Path(skill.get("root", "")))
        skill_md = root / name / "SKILL.md"
        if not skill_md.is_file():
            missing.append(name)
            continue
        expected = skill.get("sha256") or ""
        if not expected:
            ok.append(name)  # nothing to compare against
            continue
        actual = sha256_file(skill_md)
        (ok if actual == expected else differs).append(name)

    result = {"ok": ok, "differs": differs, "missing": missing}
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        for name in differs:
            print(f"DIFFERS  {name}  (reinstall from the collection)")
        for name in missing:
            print(f"MISSING  {name}")
        print(
            f"{len(ok)} match, {len(differs)} differ, {len(missing)} missing "
            f"of {len(collection.get('skills', []))}"
        )
    return 0 if not differs and not missing else 1


if __name__ == "__main__":
    sys.exit(main())
