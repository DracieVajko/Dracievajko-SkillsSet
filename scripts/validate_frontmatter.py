#!/usr/bin/env python3
"""
Validate SKILL.md frontmatter across the collection's skill roots.

Discovery root (recursive, deterministic):
    skills/original/

Field classification (per creating-skills/SKILL.md: "YAML frontmatter
(name, description required)"):

    Required platform fields   -> name, description          (errors if absent/empty)
    Optional metadata          -> version, author, category, license,
                                  status, tags, compatibility
    Repository style advisories-> missing optional metadata, unknown category,
                                  non-semver version, long description,
                                  long SKILL.md                      (warnings)

Name collisions are errors when they occur inside the same discovery scope
(one skill bucket under skills/) and warnings when they occur across scopes,
where the same name may be a deliberate variant for a separate interface.

This script validates frontmatter structure only. It does NOT verify
licenses, upstream sources, URLs, or runtime behaviour.

The one provenance rule it does enforce: `skills/original/` may only contain
the repository owner's own work (`author` = REPO_AUTHOR, `authorship` =
original), and `skills/third-party/` may never claim that authorship. Third-
party work stays third-party so it is never presented as original.

Exit code 0 = no errors (warnings allowed).
Exit code 1 = at least one validation error.
"""

from __future__ import annotations

import argparse
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _shared import REPO_AUTHOR, resolve_root

import yaml

# --- configuration ---------------------------------------------------------

SKILL_ROOTS = [
    'skills/original',
]

# System prompts are validated more loosely than skills: frontmatter is
# expected but not mandatory (deep-research intentionally lacks it), and there
# is no name-vs-folder or authorship guard for prompts.
PROMPT_ROOTS = [
    'prompts/system',
]

# Authorship guard. skills/ is split into "mine" and "not mine"; a skill may
# only be in skills/original/ when it is the owner's own work.
ORIGINAL_ROOT = 'skills/original'
THIRD_PARTY_ROOT = 'skills/third-party'
ORIGINAL_AUTHORSHIP = 'original'
THIRD_PARTY_AUTHORSHIP = 'third-party'

# Directories that must never be part of skill discovery.
EXCLUDE_DIR_NAMES = {
    '_backups',
    '_source-backups',
    '_private-review',
    '.git',
    'node_modules',
}

REQUIRED_FIELDS = ('name', 'description')

# Reasonable superset of categories used by SKILL.md files and the catalog.
# Mirrors the documented table in docs/SKILL_SPEC.md; keep both lists aligned.
KNOWN_CATEGORIES = {
    'core', 'development', 'design', 'ai-ml', '3d-blender',
    'engineering-3d', 'productivity', 'web-automation',
    'thinking-frameworks', 'writing-docs', 'documents', 'security',
    'testing', 'knowledge', 'third-party', 'custom', 'investing',
    'research', 'local-ai-infra',
}

DESCRIPTION_STYLE_ADVISORY = 160   # repository style
DESCRIPTION_DOC_LIMIT = 500        # documented authoring guidance ("under 500 characters")
SKILL_LINES_DOC_LIMIT = 500        # documented guidance ("Keep SKILL.md under 500 lines")


# --- discovery -------------------------------------------------------------


def iter_skill_files(root: Path) -> tuple[list[Path], list[str]]:
    """Yield SKILL.md files under the configured roots, deterministically.

    Skips excluded directories and symlinks so discovery cannot escape the
    intended roots. Returns (skill_files, missing_roots).
    """
    found = []
    missing = []
    for root_name in SKILL_ROOTS:
        root_dir = root / root_name
        if not root_dir.is_dir():
            missing.append(root_name)
            continue
        for path in root_dir.rglob('SKILL.md'):
            if path.is_symlink():
                continue
            rel_parts = path.relative_to(root).parts
            if EXCLUDE_DIR_NAMES.intersection(rel_parts[:-1]):
                continue
            found.append(path)
    return sorted(found), missing


# --- validation ------------------------------------------------------------

def parse_frontmatter(skill_md: Path) -> tuple[dict | None, str, str | None]:
    """Read a SKILL.md and return (frontmatter, content, error_message)."""
    try:
        content = skill_md.read_text(encoding='utf-8')
    except OSError as exc:
        return None, '', f"Cannot read {skill_md}: {exc}"

    if not content.startswith('---'):
        return None, content, f"No YAML frontmatter found in {skill_md}"

    parts = content.split('---', 2)
    if len(parts) < 3:
        return None, content, f"Malformed frontmatter (missing closing '---') in {skill_md}"

    try:
        frontmatter = yaml.safe_load(parts[1])
    except yaml.YAMLError as exc:
        return None, content, f"Invalid YAML in {skill_md}: {exc}"

    if not isinstance(frontmatter, dict):
        return None, content, f"Frontmatter is not a mapping in {skill_md}"
    return frontmatter, content, None


def validate_skill(
    skill_md: Path,
    frontmatter: dict,
    text: str,
) -> tuple[list[str], list[str]]:
    """Return (errors, warnings) for one skill."""
    errors = []
    warnings = []

    for field in REQUIRED_FIELDS:
        value = frontmatter.get(field)
        if field not in frontmatter:
            errors.append(f"Missing required field '{field}' in {skill_md}")
        elif value is None or str(value).strip() == '':
            errors.append(f"Empty required field '{field}' in {skill_md}")

    name = frontmatter.get('name')
    if name and name != skill_md.parent.name:
        errors.append(
            f"Skill name '{name}' does not match folder "
            f"'{skill_md.parent.name}' in {skill_md}"
        )

    for field in ('version', 'author', 'category'):
        if not frontmatter.get(field):
            warnings.append(f"Optional field '{field}' not set in {skill_md}")

    category = frontmatter.get('category')
    if category and category not in KNOWN_CATEGORIES:
        warnings.append(f"Unknown category '{category}' in {skill_md}")

    version = frontmatter.get('version')
    if version is not None:
        parts = str(version).split('.')
        if len(parts) != 3 or not all(p.isdigit() for p in parts):
            warnings.append(f"Version '{version}' is not MAJOR.MINOR.PATCH in {skill_md}")

    description = frontmatter.get('description') or ''
    if len(description) > DESCRIPTION_DOC_LIMIT:
        warnings.append(
            f"Description is {len(description)} chars, above the documented "
            f"{DESCRIPTION_DOC_LIMIT}-char guidance, in {skill_md}"
        )
    elif len(description) > DESCRIPTION_STYLE_ADVISORY:
        warnings.append(
            f"Description is {len(description)} chars, above the repository "
            f"{DESCRIPTION_STYLE_ADVISORY}-char style advisory, in {skill_md}"
        )

    line_count = len(text.splitlines())
    if line_count >= SKILL_LINES_DOC_LIMIT:
        warnings.append(
            f"SKILL.md is {line_count} lines, at or above the documented "
            f"{SKILL_LINES_DOC_LIMIT}-line guidance, in {skill_md}"
        )

    return errors, warnings


def iter_prompt_files(root: Path) -> tuple[list[Path], list[str]]:
    """Yield .md prompt files under prompts/system, deterministically."""
    found = []
    missing = []
    for root_name in PROMPT_ROOTS:
        root_dir = root / root_name
        if not root_dir.is_dir():
            missing.append(root_name)
            continue
        for path in sorted(root_dir.glob('*.md')):
            if path.is_symlink() or path.name == 'README.md':
                continue
            found.append(path)
    return sorted(found), missing


def validate_prompt(prompt_md: Path, frontmatter: dict | None, text: str) -> tuple[list[str], list[str]]:
    """Loose validation for a system prompt.

    Missing frontmatter is only a warning (deep-research intentionally lacks
    it). When frontmatter exists, all five platform fields must be present.
    """
    errors = []
    warnings = []

    if frontmatter is None:
        warnings.append(f"No YAML frontmatter in {prompt_md}")
        return errors, warnings

    for field in REQUIRED_FIELDS + ('version', 'author', 'category'):
        value = frontmatter.get(field)
        if field not in frontmatter:
            errors.append(f"Missing required field '{field}' in {prompt_md}")
        elif value is None or str(value).strip() == '':
            errors.append(f"Empty required field '{field}' in {prompt_md}")

    return errors, warnings


def check_name_collisions(records: list[dict]) -> tuple[list[str], list[str]]:
    """Return (errors, warnings) for duplicate skill names.

    A record is a dict with keys: name, scope, path.
    """
    errors = []
    warnings = []
    by_name = defaultdict(list)
    for record in records:
        by_name[record['name']].append(record)

    for name, recs in sorted(by_name.items()):
        if len(recs) < 2:
            continue
        by_scope = defaultdict(list)
        for rec in recs:
            by_scope[rec['scope']].append(rec)
        for scope, scoped in sorted(by_scope.items()):
            if len(scoped) > 1:
                paths = ', '.join(str(r['path']) for r in scoped)
                errors.append(
                    f"Duplicate skill name '{name}' in scope '{scope}': {paths}"
                )
        if len(by_scope) > 1:
            scopes = ', '.join(sorted(by_scope))
            warnings.append(
                f"Name '{name}' appears in multiple scopes ({scopes}); "
                "treat as a deliberate variant unless unintended"
            )
    return errors, warnings


def check_authorship(root):
    """Return errors when a skill sits in the wrong authorship bucket.

    skills/original/        must be author=REPO_AUTHOR, authorship=original
    skills/third-party/     must not be author=REPO_AUTHOR, nor claim
                            authorship=original
    """
    errors = []

    original_root = root / ORIGINAL_ROOT
    if original_root.is_dir():
        for skill_md in sorted(original_root.rglob('SKILL.md')):
            if any(part in EXCLUDE_DIR_NAMES for part in skill_md.parts):
                continue
            frontmatter, _text, error = parse_frontmatter(skill_md)
            if error:
                continue  # already reported by the structural pass
            author = str(frontmatter.get('author') or '').strip()
            authorship = str(frontmatter.get('authorship') or '').strip()
            rel = skill_md.relative_to(root)
            if author != REPO_AUTHOR:
                errors.append(
                    f"{rel}: skills/original/ is for the owner's own work, but "
                    f"author is '{author or 'unset'}'; move it to "
                    f"{THIRD_PARTY_ROOT}/"
                )
            if authorship != ORIGINAL_AUTHORSHIP:
                errors.append(
                    f"{rel}: expected authorship: {ORIGINAL_AUTHORSHIP} under "
                    f"skills/original/ (found '{authorship or 'unset'}'); if this "
                    f"skill is not the owner's work, move it to {THIRD_PARTY_ROOT}/"
                )

    third_party_root = root / THIRD_PARTY_ROOT
    if third_party_root.is_dir():
        for skill_md in sorted(third_party_root.rglob('SKILL.md')):
            if any(part in EXCLUDE_DIR_NAMES for part in skill_md.parts):
                continue
            frontmatter, _text, error = parse_frontmatter(skill_md)
            if error:
                continue
            author = str(frontmatter.get('author') or '').strip()
            authorship = str(frontmatter.get('authorship') or '').strip()
            rel = skill_md.relative_to(root)
            if author == REPO_AUTHOR:
                errors.append(
                    f"{rel}: author is {REPO_AUTHOR} inside {THIRD_PARTY_ROOT}/; "
                    f"the owner's own skills belong in {ORIGINAL_ROOT}/"
                )
            if authorship == ORIGINAL_AUTHORSHIP and author != REPO_AUTHOR:
                errors.append(
                    f"{rel}: authorship: {ORIGINAL_AUTHORSHIP} on third-party "
                    f"content is not allowed; record the upstream author"
                )
    return errors


# --- entry point -----------------------------------------------------------

def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        '--root', default=None,
        help='Repository root (defaults to the parent of this script).',
    )
    args = parser.parse_args(argv)

    root = resolve_root(args.root)
    if not root.is_dir():
        print(f"Repository root not found: {root}")
        return 1

    skill_files, missing_roots = iter_skill_files(root)

    errors = []
    warnings = []
    records = []

    for root_name in missing_roots:
        errors.append(f"Missing required skill root '{root_name}/' under {root}")

    for skill_md in skill_files:
        frontmatter, text, error = parse_frontmatter(skill_md)
        if error:
            errors.append(error)
            continue
        skill_errors, skill_warnings = validate_skill(skill_md, frontmatter, text)
        errors.extend(skill_errors)
        warnings.extend(skill_warnings)
        records.append({
            'name': frontmatter.get('name'),
            'scope': _scope(root, skill_md),
            'path': skill_md.relative_to(root),
        })

    collision_errors, collision_warnings = check_name_collisions(records)
    errors.extend(collision_errors)
    warnings.extend(collision_warnings)

    errors.extend(check_authorship(root))

    # --- prompts (loose validation) ---------------------------------------
    prompt_files, prompt_missing = iter_prompt_files(root)
    for root_name in prompt_missing:
        warnings.append(f"Missing prompt root '{root_name}/' under {root}")
    for prompt_md in prompt_files:
        frontmatter, text, error = parse_frontmatter(prompt_md)
        if error:
            if 'No YAML frontmatter found' in (error or ''):
                warnings.append(f"No YAML frontmatter in {prompt_md}")
            else:
                errors.append(error)
            continue
        prompt_errors, prompt_warnings = validate_prompt(prompt_md, frontmatter, text)
        errors.extend(prompt_errors)
        warnings.extend(prompt_warnings)

    print(f"Validated {len(skill_files)} skills under {root}")
    print(f"  roots: {', '.join(SKILL_ROOTS)}")
    print(f"Validated {len(prompt_files)} system prompts under {root}")
    print(f"  roots: {', '.join(PROMPT_ROOTS)}")
    for warning in warnings:
        print(f"WARNING: {warning}")
    for error in errors:
        print(f"ERROR: {error}")

    if errors:
        print(f"FAILED: {len(errors)} errors, {len(warnings)} warnings")
        return 1
    print(f"OK: 0 errors, {len(warnings)} warnings")
    return 0


def _scope(root: Path, skill_md: Path) -> str:
    """Discovery scope = skill bucket under the repo root (e.g. skills/third-party)."""
    rel = skill_md.relative_to(root)
    root_name = rel.parts[0] if rel.parts else ''
    branch = rel.parts[1] if len(rel.parts) > 3 else ''
    return f"{root_name}/{branch}" if branch else root_name


if __name__ == '__main__':
    sys.exit(main())
