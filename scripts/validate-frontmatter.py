#!/usr/bin/env python3
"""Compatibility wrapper for scripts/validate_frontmatter.py (SKILL.md validation)."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from validate_frontmatter import main

if __name__ == '__main__':
    sys.exit(main())
