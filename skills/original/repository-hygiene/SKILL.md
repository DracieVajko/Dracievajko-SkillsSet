---
name: repository-hygiene
description: Clean a repository, prepare a commit, remove temporary/generated files and ad-hoc fix scripts.
version: 1.1.0
author: DracieVajko
tags: [repository, hygiene, git, cleanup, temporary-files, generated-files]
category: development
source_repository: https://github.com/DracieVajko/Dracievajko-SkillsSet
source_file: skills/original/repository-hygiene/SKILL.md
license: MIT
local_modifications: original
verification_status: verified
authorship: original
---

# Repository Hygiene

Keep the repo cloneable, understandable, installable, runnable and verifiable.
Classification before deletion, never blind deletion. Full checklist:
`prompts/system/repository-hygiene.md`; this is the executable short form.

## When to use

Cleaning/preparing a commit, release or handoff; removing temp diagnostics, logs,
build output or generated artifacts; finding `fix.py`, `fix1.py`, `patch*.py`,
`*_fixed.py`, `working_version.py`; deciding whether an untracked file belongs in
Git; auditing for secrets, local paths or private data. Do not delete files of
unknown purpose — investigate first.

## Classification

| Class | Action |
|---|---|
| Canonical source | Keep; edit the real implementation |
| Useful docs | Keep or move to documented location |
| Test/fixture | Keep; discoverable and repeatable |
| Committed config | Keep; remove secrets/machine-specific values |
| Generated artifact | Remove from Git; add to `.gitignore` |
| Local-only file | Keep locally; ignore in Git |
| Temporary diagnostic | Remove after integrating anything useful |
| Secret/credential | Remove, rotate if exposed, replace with safe example |
| Dead/duplicate code | Remove only after proving unused |
| Unknown | Stop and inspect; do not delete |

## Workflow

1. Inventory: root tree, `git status`, branch, recent commits, changed/untracked
   files, `.gitignore`, manifests, build/test config, CI.
2. Classify every suspicious file; read before deciding; check references before
   calling code dead.
3. Integrate: if a temp fix contains a real change, apply to the canonical module,
   add/update a focused test, delete the temp file.
4. Clean only classified temp/generated files; do not reformat/rename/reorganize
   unrelated content.
5. Verify: rerun relevant tests/checks; inspect `git status` and the final diff.
6. Report removed, kept, moved, verified and uncertain items.

## Temporary patch rule

Never keep a parallel implementation. Diagnose what the temp file changes;
compare with canonical source/tests; integrate the valid part; add/update a
regression test; delete the temp file and generated output in the same task. If
you cannot verify it, keep it outside the repo and report it as open.

## Before Git

Check branch, remote, staged files and full diff. Stage explicit paths; never
`git add -A`/`git add .` by default. Do not commit secrets, local paths, logs,
caches, model files or build output. Do not commit generated files unless the
project intentionally versions them. One canonical implementation; no
`main_fixed.py`/`working_version.py`. Commit/push only with explicit consent.

## Secrets and privacy

Search for API keys, tokens, passwords, private keys, cookies, sessions, DB URLs,
webhook secrets, cloud credentials. Inspect `.env*`, `*.pem`, `*.key`,
`credentials.*`, `secrets.*`. If committed: remove, replace with sanitized
example, tell the user to rotate (removal from the tree does not remove history).
Keep personal data, private hostnames, LAN addresses and local paths out of public
files. Never paste secrets into issues, reports, screenshots or chat.

## Generated/local files

Remove build output, caches, compiled binaries, coverage/test reports, notebook
checkpoints, IDE/OS metadata, runtime state. Do not commit model weights,
checkpoints, embeddings, vector DBs or large generated datasets unless required.
Add correct `.gitignore` patterns. Keep committed examples sanitized
(`config.example.yaml`, `.env.example`); keep local overrides local (`.env`,
`config.local.yaml`).

## Docs and dead code

Keep README/setup/test/usage accurate after cleanup. Delete stale generated docs,
not the source that generates them. Remove commented-out code, debug prints and
disabled validation only after confirming they are not intentional. Mark uncertain
docs as uncertain; do not invent steps. Report unrelated debt instead of
expanding scope.

## Verification

- [ ] Every removed file was classified and read.
- [ ] Temp fixes integrated into canonical source.
- [ ] Tests run after cleanup; result reported.
- [ ] `git status` contains only intended changes.
- [ ] Diff has no secrets, logs, caches or generated artifacts.
- [ ] `.gitignore` covers removed local/generated files.
- [ ] Docs match actual commands/layout.
- [ ] Remaining uncertainty stated.

## Anti-patterns

Deleting by extension/pattern without reading; keeping `fix1.py` out of fear;
committing generated files because they existed; broad `.gitignore` hiding source;
history rewrite/force-push to hide a secret; cleaning unrelated parts; reporting
"clean" without checking status/diff.

## Related

`agent-operating-rules` (consent-gated git, evidence); full checklist
`prompts/system/repository-hygiene.md`.