# Scripts

Small Python tools that keep the repository honest. Most are
standard-library-only; frontmatter validation and the category-index generator
need PyYAML. Every script runs standalone from the repository root and exits `0`
on success, `1` on failure, so CI can call them directly.

| Script | Purpose |
|--------|---------|
| `validate-frontmatter.py` | Validate the frontmatter of every `skills/original/**/SKILL.md`: required fields, name/folder match, version format, known category, description length, file length, duplicate names |
| `check-sync.py` | Verify that the derived rule copies (`instructions/opencode/project-template/agent-rules/`, `instructions/profiles/`, `AGENTS-combined.md`, routing tables) still match `instructions/modules/` |
| `update-category-index.py` | Generate `docs/CATEGORY_INDEX.md` and the generated repository-count blocks; `--check` verifies without writing |
| `check-links.py` | Request every catalogued external URL and report HTTP failures (availability only, never a security or license check) |
| `check-markdown-links.py` | Verify that relative Markdown links in the repository resolve to existing files |
| `install-skills.ps1` / `install-skills.sh` | Install or remove the original skills in an agent's skills directory, with timestamped backups |
| `git-export-path.ps1` | Export one folder from a git clone without checking out the work tree; skips paths that are invalid on Windows (used by `sync-skills.ps1` when `git checkout` hits such a path) |
| `test_skills_tooling.py` | Regression tests that drive the scripts as subprocesses against a throwaway repository |
| `test_script_units.py` | Unit tests that call the tooling functions directly |
| `test_sync_tools.py` | Unit tests for the sync pipeline helpers and pure functions |
| `_shared.py` | Shared constants and root/link-file helpers used by the scripts |

## Running them

```bash
python scripts/validate-frontmatter.py
python scripts/check-sync.py
python scripts/update-category-index.py
python scripts/check-markdown-links.py
python -m unittest discover -s scripts -p "test_*.py"
```

`check-links.py` is the only one that touches the network; it is scheduled
monthly rather than run on every push.

## Design decisions

- **Canonical modules plus CLI wrappers.** The implementation lives in the
  underscore modules (`check_links.py`, `update_category_index.py`, and so on);
  the hyphen-named files are intentionally small compatibility wrappers for
  the commands documented above. `_shared.py` holds the common author, link-file
  and repository-root constants. Every command still runs from the repository
  root without an installed package.
- **The catalog is the single source of truth.** `catalog/items.json` and the
  filesystem drive the generated index and the generated counts. No script
  keeps a second copy of the numbers.
- **Availability is not trust.** `check-links.py` reports whether a URL
  responds. It says nothing about the license, the content or the security of
  the linked file.
- **Third-party skills are never relabeled.** Bundled copies under
  `skills/third-party/` keep their upstream frontmatter, license and provenance;
  the rest stay link-only.

## Requirements

Python 3.10+ and PyYAML `>=6.0.4`:

```bash
pip install --requirement scripts/requirements.txt
```
