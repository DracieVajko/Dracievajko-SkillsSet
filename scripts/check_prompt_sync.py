#!/usr/bin/env python3
"""
Drift check for the duplicated security prompt bodies.

overnight-full-maintenance.md -> Part H mirrors security-audit-hardening.md,
but is nested one heading level deeper (so its headings carry one extra '#')
and intentionally adds the H.9 tool-usage subsection. This script normalizes
heading depth and reports whether the shared security core is still in sync.

Usage
    python scripts/check_prompt_sync.py
    python scripts/check_prompt_sync.py --root <repository-root>

Exit codes
    0 = shared core is synchronized
    1 = content drift detected (beyond expected heading-level / H.9 differences)
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _shared import resolve_root

OVERNIGHT_REL = Path('prompts/system/overnight-full-maintenance.md')
SECURITY_REL = Path('prompts/system/security-audit-hardening.md')


def read_text(path: Path) -> str:
    return path.read_text(encoding='utf-8')


def strip_frontmatter(text: str) -> str:
    if text.startswith('---\n'):
        parts = text.split('---', 2)
        if len(parts) == 3:
            return parts[2]
    return text


def normalize_lines(text: str) -> list[str]:
    """Lowercase, strip leading '#' and whitespace, drop empty lines."""
    out = []
    for line in text.splitlines():
        line = line.lstrip('#').strip().lower()
        if line:
            out.append(line)
    return out


def extract_part_h_body(text: str) -> str:
    """Return the Part H section body from overnight (from '# Part H' to before '# Part I')."""
    lines = text.splitlines()
    start = None
    for i, line in enumerate(lines):
        if line.startswith('# Part H:'):
            start = i
            break
    if start is None:
        return ''
    end = None
    for i in range(start + 1, len(lines)):
        if lines[i].startswith('# Part I:'):
            end = i
            break
    if end is None:
        end = len(lines)
    # Skip the '# Part H:' wrapper heading itself; keep the section body.
    return '\n'.join(lines[start + 1:end])


def main(argv: list[str] | None = None) -> int:
    # Force UTF-8 output so non-ASCII (e.g. Slovak diacritics) prints on Windows consoles.
    try:
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    except Exception:
        pass
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', default=None, help='Repository root (defaults to parent of this script).')
    args = parser.parse_args(argv)
    root = resolve_root(args.root)

    overnight = root / OVERNIGHT_REL
    security = root / SECURITY_REL
    for p in (overnight, security):
        if not p.is_file():
            print(f"ERROR: missing file: {p}")
            return 1

    part_h_body = extract_part_h_body(read_text(overnight))
    security_body = strip_frontmatter(read_text(security))

    part_h_norm = normalize_lines(part_h_body)
    security_norm = normalize_lines(security_body)

    # Exclude blocks that are intentional by design, so the check only flags
    # real (unintentional) drift of the shared security core.
    part_h_core = _drop_notes_and_h9(part_h_norm)
    security_core = [line for line in security_norm if not _is_note_line(line)]

    import difflib
    diff = list(difflib.unified_diff(security_core, part_h_core, lineterm='', n=1))
    real_diff = [d for d in diff if d.startswith(('+', '-')) and not d.startswith(('+++', '---'))]

    if not real_diff:
        print(f"OK: security-audit-hardening.md core is synchronized with overnight-full-maintenance.md Part H")
        return 0

    print(f"DRIFT: {len(real_diff)} line(s) differ between security-audit-hardening.md and overnight Part H "
          "(excluding intentional cross-reference notes and the H.9 tool-usage section)")
    for d in real_diff[:40]:
        print(d)
    print("If the diff is only rewording you intended, update both files. Otherwise restore the shared core.")
    return 1


def _is_note_line(line: str) -> bool:
    """Cross-reference note lines (start with '>' and mention 'poznámka')."""
    return line.startswith('>') and 'poznámka' in line


def _drop_notes_and_h9(lines: list[str]) -> list[str]:
    """Drop cross-reference note lines and the intentional H.9 section from Part H."""
    out = []
    skip_h9 = False
    for line in lines:
        if _is_note_line(line):
            continue
        if line.startswith('h.9 detailed tool usage'):
            skip_h9 = True
            continue
        if skip_h9:
            if line and line[0].isdigit() and '. ' in line[:5]:
                skip_h9 = False
            else:
                continue
        out.append(line)
    return out


if __name__ == '__main__':
    sys.exit(main())
