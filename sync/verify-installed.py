#!/usr/bin/env python3
"""Compatibility wrapper for sync/verify_installed.py."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_installed import main

if __name__ == "__main__":
    sys.exit(main())
