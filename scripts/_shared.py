#!/usr/bin/env python3
"""Constants and root resolution shared by the scripts/ tooling."""

from __future__ import annotations

from pathlib import Path

REPO_AUTHOR = "DracieVajko"
REPO_NAME = "DracieVajko/Dracievajko-SkillsSet"
USER_AGENT = (
    "DracieVajko-SkillsSet-LinkCheck/1.0 "
    "(+https://github.com/DracieVajko/Dracievajko-SkillsSet)"
)
LINK_FILES = ("skill-links.txt", "pinned-links.txt")


def resolve_root(cli_root: str | None) -> Path:
    """Resolve --root or default to the repository root (parent of scripts/)."""
    if cli_root:
        return Path(cli_root).expanduser().resolve()
    return Path(__file__).resolve().parent.parent
