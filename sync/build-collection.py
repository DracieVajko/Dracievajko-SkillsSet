#!/usr/bin/env python3
"""Compatibility wrapper for sync/build_collection.py."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_collection import main

if __name__ == "__main__":
    sys.exit(main())
