#!/usr/bin/env python3
"""Compatibility wrapper for scripts/update_category_index.py (generated index)."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from update_category_index import main

if __name__ == '__main__':
    sys.exit(main())
