#!/usr/bin/env python3
"""Record this computer's installed skills as evidence for the collection.

Writes only sync/machines/<machineId>.json. It never writes sync/manifest.json,
sync/collection.json or sync/unresolved.md: those are built once from every
machine snapshot by sync/build-collection.py, so two computers cannot overwrite
each other's inventory.

Sources of truth
    skills/original/<name>            -> source.type "repo", authorship "original"
    skills/third-party/<name>         -> source.type "repo", authorship "third-party"
    catalog/items.json                -> source.type "github"
    OVERRIDES below                   -> source.type "github" (not in the catalog)
    anything else installed locally   -> source.type "unresolved"

Usage
    python sync/generate-manifest.py
    python sync/generate-manifest.py --check
"""

from __future__ import annotations

import argparse
import json
import platform
import re
import socket
import sys
from pathlib import Path
from typing import Any

try:
    from _common import (
        CODEX_MANAGED_ROOT,
        EXTRA_ROOTS,
        HOME,
        INSTALL_ROOTS,
        MANAGED_ROOT,
        MIRROR_ROOTS,
        REPO_AUTHOR,
        REPO_NAME,
        DataError,
        catalog_source,
        read_json,
        sha256_file,
    )
except ImportError:  # imported by a test that did not put sync/ on sys.path
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from _common import (
        CODEX_MANAGED_ROOT,
        EXTRA_ROOTS,
        HOME,
        INSTALL_ROOTS,
        MANAGED_ROOT,
        MIRROR_ROOTS,
        REPO_AUTHOR,
        REPO_NAME,
        DataError,
        catalog_source,
        read_json,
        sha256_file,
    )

REPO_ROOT = Path(__file__).resolve().parent.parent
MANIFEST_DIR = Path(__file__).resolve().parent
MACHINES = MANIFEST_DIR / "machines"

# Upstreams verified by hashing SKILL.md against the upstream file on 2026-11-18.
OVERRIDES = {
    "rea-analysis-optimization": {
        "type": "github", "repo": "morluto/rea", "ref": "main",
        "path": ".agents/skills/rea-analysis-optimization",
    },
    "rea-changelog-update": {
        "type": "github", "repo": "morluto/rea", "ref": "main",
        "path": ".agents/skills/rea-changelog-update",
    },
    "rea-ci-tests-audit": {
        "type": "github", "repo": "morluto/rea", "ref": "main",
        "path": ".agents/skills/rea-ci-tests-audit",
    },
    "rea-tool-design": {
        "type": "github", "repo": "morluto/rea", "ref": "main",
        "path": ".agents/skills/rea-tool-design",
    },
    "deep-agents-memory": {
        "type": "github", "repo": "langchain-ai/design-agent", "ref": "main",
        "path": ".agents/skills/deep-agents-memory",
    },
}


def machine_slug() -> str:
    """Stable, filesystem-safe id for this computer."""
    host = re.sub(r"[^a-z0-9]+", "-", socket.gethostname().lower()).strip("-")
    return host or "unknown-machine"


def machine_label() -> str:
    host = socket.gethostname()
    return f"{host} ({platform.system()} {platform.release()})"


def tilde(path: Path) -> str:
    return str(path).replace(str(HOME), "~")


def frontmatter_fields(path: Path) -> dict[str, str]:
    """Best-effort read of the frontmatter fields used for provenance and guard."""
    fields: dict[str, str] = {}
    try:
        text = path.read_text(encoding="utf-8", errors="replace")[:2000]
    except OSError as exc:
        print(f"warning: cannot read frontmatter of {path}: {exc}", file=sys.stderr)
        return fields
    match = re.search(r"^---\s*\n(.*?)\n---", text, re.S)
    if not match:
        return fields
    block = match.group(1).replace("\r", "")
    for key in ("author", "authorship", "license"):
        found = re.search(rf"^{key}\s*:\s*(.+)$", block, re.M)
        if found:
            fields[key] = found.group(1).strip().strip("\"'")
    return fields


def dir_size_kb(path: Path) -> int:
    total = 0
    for child in path.rglob("*"):
        if "node_modules" in child.parts or not child.is_file():
            continue
        try:
            total += child.stat().st_size
        except OSError as exc:
            print(f"warning: cannot stat {child}: {exc}", file=sys.stderr)
    return round(total / 1024)


def is_mirror(path: Path) -> bool:
    """True for a Windows junction or POSIX symlink."""
    return path.resolve() != path.absolute()


def load_catalog() -> dict[str, dict[str, Any]]:
    catalog_path = REPO_ROOT / "catalog" / "items.json"
    if not catalog_path.is_file():
        return {}
    by_name: dict[str, dict[str, Any]] = {}
    for item in read_json(catalog_path, "catalog/items.json"):
        source = catalog_source(item)
        if source is not None:
            by_name.setdefault(item["name"], source)
    return by_name


def repository_skills() -> tuple[set[str], set[str]]:
    originals = {
        path.name
        for path in (REPO_ROOT / "skills" / "original").iterdir()
        if path.is_dir()
    }
    bundled = {
        path.name
        for path in (REPO_ROOT / "skills" / "third-party").iterdir()
        if path.is_dir() and (path / "SKILL.md").is_file()
    }
    return originals, bundled


def resolve_source(
    name: str,
    originals: set[str],
    bundled: set[str],
    catalog: dict[str, dict[str, Any]],
) -> tuple[dict[str, Any], str]:
    """Return the source descriptor and authorship for one installed skill."""
    if name in OVERRIDES:
        source = dict(OVERRIDES[name])
    elif name in originals:
        source = {
            "type": "repo", "repo": REPO_NAME,
            "ref": "master", "path": f"skills/original/{name}",
        }
    elif name in bundled:
        source = {
            "type": "repo", "repo": REPO_NAME,
            "ref": "master", "path": f"skills/third-party/{name}",
        }
    elif name in catalog:
        source = dict(catalog[name])
    else:
        source = {"type": "unresolved", "repo": None, "ref": None, "path": None}

    if source["type"] == "repo":
        authorship = "original" if name in originals else "third-party"
    elif source["type"] == "github":
        authorship = "third-party"
    else:
        authorship = "unknown"
    return source, authorship


def collect_skills() -> tuple[list[dict[str, Any]], dict[str, str]]:
    catalog = load_catalog()
    originals, bundled = repository_skills()
    skills: list[dict[str, Any]] = []
    root_of: dict[str, str] = {}
    for root_key, root in INSTALL_ROOTS.items():
        for entry in sorted(root.iterdir()):
            if not entry.is_dir() or is_mirror(entry) or not (entry / "SKILL.md").is_file():
                continue
            name = entry.name
            if name in root_of:
                print(f"warning: {name} installed in both roots", file=sys.stderr)
                continue
            root_of[name] = root_key
            source, authorship = resolve_source(name, originals, bundled, catalog)
            fields = frontmatter_fields(entry / "SKILL.md")
            author = fields.get("author", "")
            if authorship != "original" and author == REPO_AUTHOR:
                print(
                    f"warning: {name} records author {REPO_AUTHOR} but its source is "
                    f"{authorship}; keep it out of skills/original unless it is "
                    f"the owner's own work",
                    file=sys.stderr,
                )
            skills.append(
                {
                    "name": name,
                    "root": root_key,
                    "authorship": authorship,
                    "source": source,
                    "author": author,
                    "license": fields.get("license", ""),
                    "sizeKB": dir_size_kb(entry),
                    "needsNodeModules": (entry / "package.json").is_file(),
                    "sha256": sha256_file(entry / "SKILL.md"),
                }
            )
    return skills, root_of


def collect_mirrors() -> list[dict[str, Any]]:
    mirrors = []
    resolved_roots = [root.resolve() for root in INSTALL_ROOTS.values()]
    for mirror_dir in MIRROR_ROOTS.values():
        if not mirror_dir.is_dir():
            continue
        names = []
        for entry in sorted(mirror_dir.iterdir()):
            if not entry.is_dir() or not (entry / "SKILL.md").is_file():
                continue
            target = entry.resolve()
            if any(root in (target, target.parent) for root in resolved_roots):
                names.append(entry.name)
        if names:
            mirrors.append({"dir": tilde(mirror_dir), "only": names})

    for root in INSTALL_ROOTS.values():
        names = [
            entry.name
            for entry in sorted(root.iterdir())
            if entry.is_dir() and is_mirror(entry) and (entry / "SKILL.md").is_file()
        ]
        if names:
            mirrors.append({"dir": tilde(root), "only": names})
    return mirrors


def collect_managed() -> tuple[list[str], list[str]]:
    managed = []
    if MANAGED_ROOT.is_dir():
        managed = sorted(
            entry.name for entry in MANAGED_ROOT.iterdir() if (entry / "SKILL.md").is_file()
        )
    codex_managed = []
    if CODEX_MANAGED_ROOT.is_dir():
        codex_managed = sorted(
            entry.name
            for entry in CODEX_MANAGED_ROOT.iterdir()
            if (entry / "SKILL.md").is_file()
        )
    return managed, codex_managed


def collect_drift(
    skills: list[dict[str, Any]], manifest_roots: dict[str, str]
) -> list[dict[str, Any]]:
    canonical = {skill["name"]: skill for skill in skills}
    drift = []
    for extra_root in {**MIRROR_ROOTS, **EXTRA_ROOTS}.values():
        if not extra_root.is_dir():
            continue
        for entry in sorted(extra_root.iterdir()):
            skill_md = entry / "SKILL.md"
            if not entry.is_dir() or not skill_md.is_file():
                continue
            original = canonical.get(entry.name)
            if original is None:
                continue
            digest = sha256_file(skill_md)
            if digest != original["sha256"]:
                drift.append(
                    {
                        "name": entry.name,
                        "root": tilde(extra_root),
                        "link": is_mirror(entry),
                        "sha256": digest,
                        "canonicalRoot": manifest_roots[original["root"]],
                        "canonicalSha256": original["sha256"],
                    }
                )
    return drift


def collect_harness_roots() -> list[dict[str, Any]]:
    harness_roots = []

    def add(root_id: str, path: Path, role: str) -> None:
        if not path.is_dir():
            return
        harness_roots.append(
            {
                "id": root_id,
                "dir": tilde(path),
                "role": role,
                "skills": sum(
                    1 for entry in path.iterdir()
                    if entry.is_dir() and (entry / "SKILL.md").is_file()
                ),
            }
        )

    for root_key, root in INSTALL_ROOTS.items():
        add(root_key, root, "install")
    for mirror_key, mirror_root in MIRROR_ROOTS.items():
        add(mirror_key, mirror_root, "mirror")
    for extra_key, extra_root in EXTRA_ROOTS.items():
        add(extra_key, extra_root, "harness")
    add("cindy-managed", MANAGED_ROOT, "managed")
    add("codex-managed", CODEX_MANAGED_ROOT, "managed")
    return harness_roots


def build_manifest() -> dict[str, Any]:
    skills, _root_of = collect_skills()
    manifest_roots = {key: tilde(path) for key, path in INSTALL_ROOTS.items()}
    mirrors = collect_mirrors()
    managed, codex_managed = collect_managed()
    drift = collect_drift(skills, manifest_roots)
    return {
        "version": 1,
        "generatedAt": "2026-11-18",
        "machineId": machine_slug(),
        "sourceMachine": machine_label(),
        "roots": manifest_roots,
        "notes": [
            "Each skill is installed once, under roots[<root>].",
            "harnessRoots[] inventories every skill root on this machine: role=install "
            "roots hold the canonical copy, role=mirror roots are junctions, role=harness "
            "roots belong to another agent and role=managed roots ship inside an app.",
            "mirrors[] lists Windows directory junctions that expose those folders "
            "under other agents' skill directories; create them, never copy.",
            "drift[] lists same-named copies whose SKILL.md hash differs from the "
            "canonical install; link=true means a junction into another root, "
            "link=false means a separate copy, so compare before trusting one.",
            "source.type=repo installs from this repository (skills/original or the "
            "approved bundled copies in skills/third-party), source.type=github uses "
            "git sparse-checkout, source.type=unresolved has no identified upstream "
            "and must be copied by hand.",
            "authorship=original only for the owner's own skills (installed from "
            "skills/original/); bundled third-party skills stay third-party even "
            "though they install from this repository, and unknown skills are never "
            "promoted into skills/original/ and keep their upstream author.",
            "node_modules is never copied; run npm install in skills with "
            "needsNodeModules=true.",
            "cindyManagedSkills and codexManagedSkills ship inside their app and are "
            "never copied between machines.",
        ],
        "cindyManagedSkills": managed,
        "codexManagedSkills": codex_managed,
        "harnessRoots": collect_harness_roots(),
        "drift": drift,
        "mirrors": mirrors,
        "skills": skills,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="fail if manifest.json is stale")
    args = parser.parse_args()

    for root in INSTALL_ROOTS.values():
        if not root.is_dir():
            print(f"skill root not found: {root}", file=sys.stderr)
            return 1

    try:
        manifest = build_manifest()
    except (DataError, OSError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    text = json.dumps(manifest, indent=2, ensure_ascii=False) + "\n"
    machine_out = MACHINES / f"{manifest['machineId']}.json"

    if args.check:
        machine_current = (
            machine_out.read_text(encoding="utf-8") if machine_out.is_file() else ""
        )
        if machine_current != text:
            print(f"{machine_out.name} is stale; run python sync/generate-manifest.py")
            return 1
        print(f"{machine_out.name} is up to date")
        return 0

    MACHINES.mkdir(exist_ok=True)
    machine_out.write_text(text, encoding="utf-8")
    skills = manifest["skills"]
    counts: dict[str, int] = {}
    for skill in skills:
        key = skill["source"]["type"]
        counts[key] = counts.get(key, 0) + 1
    print(f"wrote {machine_out}")
    print(f"  {len(skills)} skills {counts}")
    print(f"  {len(manifest['mirrors'])} mirror rules, "
          f"{len(manifest['cindyManagedSkills'])} cindy-managed skills")
    print(
        f"  {len(manifest['harnessRoots'])} harness roots, "
        f"{len(manifest['codexManagedSkills'])} codex-managed skills, "
        f"{len(manifest['drift'])} drifted copies"
    )
    print("run python sync/build-collection.py to refresh the shared collection")
    return 0


if __name__ == "__main__":
    sys.exit(main())
