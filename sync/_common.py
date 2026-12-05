#!/usr/bin/env python3
"""Shared constants and small helpers for the sync/ pipeline.

The four sync tools are separate command-line programs, but they must agree on
the same install roots, the same CRLF-normalised hash, and the same translation
from a catalog record to an upstream source. Keeping those contracts here
prevents the drift that previously existed between build-collection.py and
generate-manifest.py.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, TypedDict

REPO_NAME = "DracieVajko/Dracievajko-SkillsSet"
REPO_AUTHOR = "DracieVajko"
HOME = Path.home()

# Canonical install roots: a skill lives in exactly one of these.
INSTALL_ROOTS: dict[str, Path] = {
    "opencode": HOME / ".config/opencode/skills",
    "agents": HOME / ".agents/skills",
}

# Junctions that expose install-root skills under another agent's directory.
MIRROR_ROOTS: dict[str, Path] = {
    "claude": HOME / ".claude/skills",
    "pi": HOME / ".pi/agent/skills",
}

# Roots owned by another agent; inventoried but never installed by this repo.
EXTRA_ROOTS: dict[str, Path] = {
    "qwen": HOME / ".qwen/skills",
}

ALL_ROOTS: dict[str, Path] = {**INSTALL_ROOTS, **MIRROR_ROOTS, **EXTRA_ROOTS}

MANAGED_ROOT = HOME / "AppData/Roaming/CindyGlobal/managed-agent-skills/cindy/skills"
CODEX_MANAGED_ROOT = HOME / ".codex/skills/.system"


class SkillSource(TypedDict, total=False):
    """Upstream or repository source descriptor used by collection and manifest."""

    type: str
    repo: str | None
    ref: str | None
    path: str | None
    sha256: str
    renameTo: str


class SkillRecord(TypedDict, total=False):
    """One skill in collection.json or manifest.json."""

    name: str
    enabled: bool
    authorship: str
    source: SkillSource
    author: str
    license: str
    install: dict[str, str]
    machines: list[str]
    sha256: dict[str, str]
    needsNodeModules: bool


class CollectionDocument(TypedDict, total=False):
    """Top-level collection.json document."""

    version: int
    generatedAt: str
    generatedBy: str
    machines: list[str]
    targets: dict[str, str]
    appManaged: dict[str, list[str]]
    cindyPlugins: list[dict[str, Any]]
    opencodePlugins: list[str]
    opendesignPlugins: list[str]
    skills: list[SkillRecord]


class ManifestDocument(TypedDict, total=False):
    """Top-level manifest.json document consumed by the installer."""

    version: int
    generatedAt: str
    generatedBy: str
    roots: dict[str, str]
    skills: list[SkillRecord]


class DataError(RuntimeError):
    """Raised when an authoritative data file cannot be read or parsed."""


def normalized_sha256(raw: bytes) -> str:
    """Hash bytes with CRLF normalised, so LF and CRLF checkouts compare equal."""
    return hashlib.sha256(raw.replace(b"\r\n", b"\n")).hexdigest()


def sha256_file(path: Path) -> str:
    """Hash a file with CRLF normalised."""
    return normalized_sha256(path.read_bytes())


def read_json(path: Path, label: str) -> Any:
    """Read JSON or raise DataError with the offending path, never a raw traceback."""
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except OSError as exc:
        raise DataError(f"cannot read {label} ({path}): {exc}") from exc
    except json.JSONDecodeError as exc:
        raise DataError(f"invalid JSON in {label} ({path}): {exc}") from exc


def catalog_source(item: dict[str, Any]) -> dict[str, Any] | None:
    """Translate one link-only catalog record into the shared source schema.

    Only ``link-only`` records may become upstream sources; ``original``
    records are installed from this repository and are resolved by name.
    The path comparison is case-insensitive because catalog data is maintained
    by hand and has contained ``skill.md`` spellings.
    """
    if item.get("authorship") != "link-only":
        return None
    repository = (item.get("repository") or "").rstrip("/")
    if "github.com/" not in repository:
        return None
    repo = repository.split("github.com/")[-1]
    if not repo:
        return None
    path = item.get("path") or ""
    lowered = path.lower()
    if lowered == "skill.md":
        folder = "."
    elif lowered.endswith("/skill.md"):
        folder = path[: -len("/SKILL.md")]
    else:
        folder = ""
    source: dict[str, Any] = {
        "type": "github",
        "repo": repo,
        "ref": item.get("branch") or "main",
        "path": folder,
    }
    if item.get("rename_to"):
        source["renameTo"] = item["rename_to"]
    if item.get("sha256"):
        source["sha256"] = item["sha256"]
    return source


def resolve_root(cli_root: str | None) -> Path:
    """Resolve --root or default to the repository root (parent of sync/scripts)."""
    if cli_root:
        return Path(cli_root).expanduser().resolve()
    return Path(__file__).resolve().parent.parent
