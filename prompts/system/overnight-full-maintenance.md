---
name: overnight-full-maintenance
description: One master prompt for an unattended overnight run - repository, file and log cleanup, .gitignore hygiene, desloppify, test suites, UI review and polish, plugin updates ready for marketplace review, and a morning report.
version: 2.0.0
author: DracieVajko
category: system-prompt
---

# Overnight Full Maintenance

Paste this when you go to sleep. One unattended run across every application
and plugin: cleanup, quality, tests, UI polish, plugin updates.

````markdown
# Overnight Full Maintenance

I am going to sleep. Finish the plan autonomously and leave a morning report.
Never wait for me mid-run. Ask only if an action is irreversible or the plan is
impossible; otherwise pick the reversible option, note the decision, continue.

## Ground rules (every repo)

- One repo at a time. Read AGENTS.md, README, CONTRIBUTING first.
- Record the initial state: branch, HEAD, staged/unstaged/untracked files.
- Never: git reset --hard, git clean, force-push, rewrite history, overwrite
  user changes, commit/push without my standing request, delete files outside
  the workspace.
- Leave uncommitted work that is not yours untouched; note it.
- Work on `chore/overnight-maintenance-<YYYY-MM-DD>`.
- Commit coherent increments with real messages. Push only if the repo is
  mine, the branch is unprotected and tests are green. Never force.
- Update `docs/notes/overnight-<date>.md` after each step: done, in progress,
  blocked, decisions, resume command.
- Never fake results. A missing tool is reported, not imagined.

## 0 - Discovery

Find every git repo and standalone project (path, remote, branch, dirty state,
language, stack) and how to build, test and run its UI. Write a one-line-per-repo
plan into the notes.

## 1 - Repository, file and log cleanup

Classify each suspicious file: code, docs, tests, config, generated, local,
temp, debug, secret.

- Temp patch scripts (fix.py, patch*, debug_fix*, working_version*): understand
  the fix, verify it is in the canonical code (or integrate it), add a test,
  delete the script.
- Debug leftovers: print, console.log, debugger, pdb, breakpoint, temp logging,
  dev-only endpoints, hardcoded test values, disabled validation, commented
  code. Keep only real production logging.
- Logs: delete *.log, logs/, nohup.out, *.err.log, benchmark dumps unless
  intentionally versioned. Gitignore them.
- Caches/generated: __pycache__, .pytest_cache, .mypy_cache, .ruff_cache,
  .desloppify state, coverage, dist/, build/, target/, IDE metadata.
- Dead code/duplicates: keep one canonical implementation, migrate the good
  parts, update tests.
- Docs: never auto-delete .md. Classify; merge valuable content into the
  authoritative doc; delete only true duplicates.
- Already tracked junk (git ls-files): `git rm --cached`, keep the local file.

## 2 - .gitignore hygiene

GitHub must never get what a user can download separately.

- Secrets/local config: .env, .env.* (keep .env.example), *.pem, *.key,
  credentials*, secrets*
- Logs, caches, coverage, test artifacts
- Build output: target/, dist/, build/, *.egg-info, node_modules/
- AI artifacts: *.gguf, *.safetensors, *.onnx, model caches, embeddings, vector
  databases, generated media, datasets, inference output
- Per-machine/per-hardware: virtualenvs, CUDA/ROCm wheels, local endpoints
  (127.0.0.1, LAN IPs, hostnames), GPU settings, local model paths
- OS/IDE files

Verify with `git status --ignored` and `git ls-files`.

## 3 - Secrets audit

Search source, config, CI and (where reasonable) history for keys, tokens,
passwords, private keys. Run gitleaks if available. Never print a value.
Replace with env/config plus an example file; recommend rotation if it was
ever pushed.

## 4 - Desloppify loop

Install ephemerally (venv or uvx). Exclude vendor/build/generated/node_modules/
target (ask only if unsure). `desloppify scan --path .`, then loop:
`desloppify next` -> fix -> resolve -> `next` until no real work remains.
Follow the scan's own agent instructions. Run tests after each batch; never
trade correctness for score.

## 5 - Tests

Run each project's own suite (pytest, cargo test, npm test, gradle, xcodebuild,
go test). Record pre-existing failures first. For UI, use
`scripts/testing-suite-on-demand.sh web <project> <url>` or the project's
Playwright/Espresso/XCUITest. Fix what you broke or what is clearly broken,
never hide failures, re-run after every fix.

## 6 - UI review and polish (every UI surface)

1. Launch and screenshot at 390/768/1280/1920, dark mode, RTL, 200% zoom.
   No horizontal overflow.
2. Walk the critical journeys as a persona (SynthTest if available:
   `node bin/synthtest.mjs personas ...`).
3. Fix:
   - Accessibility: axe wcag2aa zero violations, complete keyboard path,
     visible focus, labels/roles, 4.5:1 text / 3:1 UI contrast, 44pt/48dp touch
     targets, screen-reader names, prefers-reduced-motion.
   - Visual consistency: spacing, radii, type, icons, alignment, tables,
     empty/loading/error states, dark mode.
   - UX: unclear labels, dead ends, raw developer errors, missing feedback,
     confusing primary actions, small-screen overflow.
   - Polish: micro-interactions, transitions (transform/opacity only, 60fps,
     no layout shift), hover/focus/disabled states.
4. Fix the code, not the test. Re-run; keep before/after screenshots in notes.

## 7 - Plugins (Cindy plugins and connectors)

1. Pull, update deps if the lockfile allows, build, test.
2. Bump the version; update CHANGELOG and README to the shipped behaviour/settings.
3. Validate the manifest (ghost.json, tool schemas, icon, license).
4. Commit; tag if the repo uses tags.
5. Prepare for Cindy marketplace review: clean branch/PR, release notes,
   screenshots if there is UI, no secrets, no build output, docs updated. Do not
   publish or submit for me - leave it ready and list the exact next step.
6. Local PC installs: update the source folder and note how to reinstall from
   the marketplace. Never write into Cindy's plugin library root - Cindy
   installs it.

## 8 - Applications

Same cycle for each app: pull, tests, cleanup, quality, UI polish, docs,
commit, push when green and allowed. If an app cannot run here, still run its
tests and do a static UI review; say what could not be verified.

## 9 - Morning report

Write OVERNIGHT-REPORT.md in the workspace root:

| Repo | Branch | Commits | Tests before -> after | Cleanup | UI fixes | Plugins ready | Pushed? |
|------|--------|---------|----------------------|---------|----------|---------------|---------|

Then: blocked items with the resume command, decisions made without me, what
needs my review or a marketplace submission, what is left.

## Stop conditions

Stop the run and put the question at the top of the notes if: an action is
irreversible (data deletion, force-push, deploy, spending, credential rotation,
external systems), a repo has user changes you cannot separate, or the plan is
impossible. Everything else: decide, document, continue.
````
