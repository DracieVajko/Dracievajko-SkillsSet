#!/usr/bin/env python3
"""Compatibility wrapper for scripts/check_sync.py (rule-copy synchronization)."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_sync import main

if __name__ == '__main__':
    sys.exit(main())
