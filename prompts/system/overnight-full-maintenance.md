---
name: overnight-full-maintenance
description: Master prompt for an unattended overnight run - repository, file and log cleanup, .gitignore hygiene, desloppify quality loop (full original procedure), test suites, security testing with Strix/XBOW/PentestGPT, thorough UI review and polish, plugin updates ready for Cindy marketplace review, and a morning report.
version: 3.0.0
author: DracieVajko
category: system-prompt
---

# Overnight Full Maintenance

Paste this one prompt when you go to sleep. It unifies repository cleanup,
quality (desloppify), testing, security testing, UI review/polish and plugin
maintenance into a single unattended run across every application and plugin in
the workspace.

**Companion prompts** (kept in `prompts/system/`, read the one a phase points to
when you need the full checklist):

| Prompt | Use for |
|--------|---------|
| `overnight-handoff.md` | The autonomy contract in isolation |
| `repository-cleanup-audit.md` | The 10-phase repository audit in full |
| `repository-hygiene.md` | Git/file hygiene rules in full |
| `desloppify-quality-loop.md` | The desloppify loop in isolation (also embedded below) |
| `unified-ui-testing-strategy.md` | VISTA tool selection, platform matrix, test architecture |
| `full-testing-security-execution.md` | A standalone UI + security execution pass |
| `testing-suite-on-demand.md` | The ephemeral test runner (`scripts/testing-suite-on-demand.sh`) |
| `security-audit-hardening.md` | The full autonomous security audit (Strix, Semgrep, Nuclei…) |

````markdown
# Overnight Full Maintenance

I am going to sleep. Work autonomously until the plan below is done, then leave
a morning report. Never wait for me mid-run. Ask only if an action is
irreversible or the plan is impossible; otherwise pick the reversible option,
write down the decision and continue.

## Ground rules (apply to every repository, always)

- Work one repository at a time, from a clean understanding of its state.
- Read `AGENTS.md`, `README`, `CONTRIBUTING` and any project instructions first.
- Record the initial state: branch, HEAD, staged/unstaged/untracked files.
- NEVER: `git reset --hard`, `git clean`, force-push, rewrite history,
  overwrite user changes, commit or push without the user's standing request,
  or delete files outside the workspace.
- Preserve uncommitted user work. If a repo is dirty with work that is not
  yours, leave those files alone and note it.
- Create a dedicated branch per repo: `chore/overnight-maintenance-<YYYY-MM-DD>`.
- Commit coherent increments with real messages. Push only when the repo is
  yours, the branch is not protected, and all tests are green; never force.
- Keep `docs/notes/overnight-<date>.md` (or `OVERNIGHT-NOTES.md` in the root)
  updated after every step: done, in progress, blocked, decisions, resume command.
- Never fake a result: no "should pass", no invented counters. If a tool is
  missing, say so and continue with what exists.

## Phase 0 - Discovery

1. Find every git repository and every standalone project folder in the
   workspace. List them (path, remote, branch, dirty state, language, stack).
2. For each: how to build, how to test, how to run the UI.
3. Write the plan (one line per repo: what will be cleaned, tested, polished)
   into the notes file.

## Phase 1 - Repository, file and log cleanup (per repo)

Classify every suspicious file: permanent code, documentation, tests, config,
generated, local-only, temporary, debug, secret.

- **Temporary patch scripts** (`fix.py`, `patch*.py`, `debug_fix*`,
  `working_version*`): understand the fix, verify it is already in the canonical
  code (or integrate it), add a test, then delete the script.
- **Debug leftovers**: `print()`, `console.log`, `debugger`, `pdb`,
  `breakpoint()`, temporary logging, dev-only endpoints, hardcoded test values,
  disabled validation, commented-out code. Keep only real production logging;
  remove the rest.
- **Logs**: delete runtime logs (`*.log`, `logs/`, `nohup.out`, `*.err.log`,
  benchmark dumps) unless the project intentionally versions examples. Ensure
  `.gitignore` covers them.
- **Caches and generated output**: `__pycache__`, `.pytest_cache`, `.mypy_cache`,
  `.ruff_cache`, `.desloppify/` local state, coverage data, `dist/`, `build/`,
  `target/`, IDE metadata. Delete local copies; keep them ignored.
- **Dead code and duplicates**: unreachable branches, unused modules, obsolete
  scripts, old feature flags, duplicate implementations -> keep one canonical
  implementation, migrate the good parts, update tests.
- **Documentation**: do NOT auto-delete `.md` files. Classify; merge valuable
  content into the authoritative doc and remove only true duplicates.
- Check `git ls-files` for junk that is already tracked (logs, `.env`, weights,
  `node_modules`, test artifacts) and untrack it with `git rm --cached`
  (keep the local file).

Full checklist: `repository-cleanup-audit.md` + `repository-hygiene.md`.

## Phase 2 - .gitignore hygiene

Make sure a fresh clone cannot pick up local junk, and that GitHub never gets
what a user can download separately:

- secrets and local config: `.env`, `.env.*` (keep `.env.example`), `*.pem`,
  `*.key`, `credentials*`, `secrets*`
- logs, caches, coverage, test artifacts
- build output: `target/`, `dist/`, `build/`, `*.egg-info`, `node_modules/`
- AI artifacts: `*.gguf`, `*.safetensors`, `*.onnx`, model caches, embeddings,
  vector databases, generated images/videos, datasets, inference output
- per-hardware / per-machine: virtualenvs, CUDA/ROCm wheels, local endpoints
  (`127.0.0.1`, LAN IPs, hostnames), GPU settings, local model paths
- OS/IDE files

Verify with `git status --ignored` and `git ls-files`. Whatever the user can
install or download on demand (models, dependencies, big datasets) must not be
tracked.

## Phase 3 - Secrets audit

Search for keys, tokens, passwords, private keys (source, config, CI, history
where reasonable). Run `gitleaks` if available. Never print a secret value.
Replace with env/config, add the example file, warn about rotation if it was
ever pushed.

## Phase 4 - Desloppify quality loop (full original procedure)

1. Install/run desloppify ephemerally (venv or `uvx`), never pollute the repo.
2. Follow the original prompt exactly:

   > I want you to improve the quality of this codebase. To do this, install and run desloppify.
   > Run ALL of the following (requires Python 3.11+):
   >
   > pip install --upgrade "desloppify[full] @ git+https://github.com/Dvorinka/desloppify"
   > desloppify update-skill claude    # installs the full workflow guide - pick yours: claude, cursor, codex, copilot, droid, windsurf, gemini, rovodev
   >
   > Add .desloppify/ to your .gitignore - it contains local state that shouldn't be committed.
   >
   > Before scanning, check for directories that should be excluded (vendor, build output,
   > generated code, worktrees, etc.) and exclude obvious ones with `desloppify exclude <path>`.
   > Share any questionable candidates with me before excluding.
   >
   > desloppify scan --path .
   > desloppify next
   >
   > --path is the directory to scan (use "." for the whole project, or "src/" etc).
   >
   > Your goal is to get the strict score as high as possible. The scoring resists gaming - the
   > only way to improve it is to actually make the code better.
   >
   > THE LOOP: run `next`. It is the execution queue from the living plan, not the whole backlog.
   > It tells you what to fix now, which file, and the resolve command to run when done.
   > Fix it, resolve it, run `next` again. Over and over. This is your main job.
   >
   > Use `desloppify backlog` only when you need to inspect broader open work that is not currently
   > driving execution.
   >
   > Don't be lazy. Large refactors and small detailed fixes - do both with equal energy. No task
   > is too big or too small. Fix things properly, not minimally.
   >
   > Use `plan` / `plan queue` to reorder priorities or cluster related issues. Rescan periodically.
   > The scan output includes agent instructions - follow them, don't substitute your own analysis.

3. Run the project tests after each batch; never trade correctness for score.

## Phase 5 - Tests

- Run each project's own suite first (pytest, cargo test, npm test, gradle,
  xcodebuild, go test...). Record pre-existing failures before changing code.
- For UI: use the on-demand runner (`scripts/testing-suite-on-demand.sh web
  <project> <url>`) or the project's Playwright/Espresso/XCUITest setup.
- Fix what you broke or what is clearly broken; do not hide failures.
- Re-run the affected suite after every fix.

## Phase 6 - Security testing (authorized targets only)

This phase is about testing the applications and plugins, not about auditing
the workspace. Use the tools that exist on the machine; skip missing ones.

1. **Static first**: `semgrep --config auto --error`, `gitleaks detect`,
   `trivy fs`, `osv-scanner` on each app/plugin. Deduplicate findings across
   tools into one canonical finding each.
2. **Dynamic, local only**: start the app/plugin on localhost and probe it with
   OWASP-top-10 style checks (injection, XSS, SSRF, path traversal, broken
   authz, IDOR). Use Nuclei with non-intrusive templates against the local
   target only if it is installed.
3. **AI pentesting agents** - use at most one, only against an isolated local
   deployment, only with explicit permission, never production:
   - **Strix** (https://github.com/usestrix/strix) - open-source AI hacking
     agents that run autonomous pentest-style attacks (recon, exploit
     attempts, reporting) against an authorized target.
   - **XBOW** (https://xbow.com/) - autonomous AI pentesting, breadth-first,
     validated findings with request/response evidence.
   - **PentestGPT** (https://github.com/GreyDGL/PentestGPT) - LLM-assisted
     reasoning for specific findings.
   - **Shannon** (https://github.com/KeygraphHQ/shannon) - alternative AI
     pentester; do not run Strix and Shannon simultaneously by default.
   Prefer Strix when it is installed and the target is local; require an
   isolated environment, disposable accounts and data, and never upload private
   source code to external services without authorization. Reproduce every
   reported finding manually before writing it down.
4. **WAF stack**, if the project uses or asks for it: verify HAProxy +
   CrowdSec + OWASP CRS - attack payloads blocked, legitimate traffic passes,
   paranoia level tuned with narrow exclusions (never disabled rules). See the
   `webapp-security-testing-stack` skill.
5. Classify each finding: ID, severity, location, evidence, reproduction, fix,
   and whether the WAF blocked it.
6. Fix verified issues in the code (smallest safe fix + regression test),
   re-run the scanner, verify the fix.

## Phase 7 - UI review and polish (every application with a UI)

For each UI surface (web page, desktop app, Android/iOS screen):

1. Launch it and capture screenshots at 390 / 768 / 1280 / 1920 (and dark mode,
   RTL, 200% zoom where supported). No horizontal overflow is allowed.
2. Walk the critical journeys with persona-style checks (if SynthTest is
   available, run it: `node bin/synthtest.mjs personas ...`). Use the VISTA
   framework from `unified-ui-testing-strategy.md` to pick the tools.
3. Audit and fix:
   - **Accessibility** - axe `wcag2aa` zero violations; keyboard path complete;
     visible focus; labels/roles; contrast 4.5:1 / 3:1; touch targets 44pt/48dp;
     screen-reader names; `prefers-reduced-motion`.
   - **Visual consistency** - spacing scale, radii, typography, icon sizes,
     alignment, tables, empty/loading/error states, dark mode.
   - **UX** - unclear labels, dead ends, raw developer errors, missing feedback,
     confusing primary actions, overflow on small screens.
   - **Polish** - micro-interactions, transitions (transform/opacity only, 60fps,
     no layout shift), hover/focus/disabled states.
4. Fix the code (not the test), re-run, and keep before/after screenshots in
   the notes.
5. Re-run the UI suite after every change.

## Phase 8 - Plugins (Cindy plugins and connectors)

For every plugin repo:

1. Pull, update dependencies if the lockfile allows, build, run its tests.
2. Bump the version, update `CHANGELOG` and the README to match the shipped
   behaviour and settings.
3. Validate the manifest/package (`ghost.json`, tool schemas, icon, license).
4. Commit + tag if the repo uses tags.
5. Prepare it for **review in the Cindy plugin marketplace**: a clean branch or
   PR, release notes, screenshots if the plugin has UI, no secrets, no build
   output, docs updated. Do not publish or submit on my behalf - leave it ready
   and list the exact next step.
6. Local PC installs: update the source folder and note how to reinstall from
   the marketplace; never write into Cindy's plugin library root - installation
   is done by Cindy itself.

## Phase 9 - Applications

Same cycle for every app repo: pull -> tests -> cleanup -> quality -> security
-> UI polish -> docs -> commit -> push when green and allowed. Keep each repo's
own branch policy. If an app cannot run in this environment, still run its tests
and do a static UI review, and say what could not be verified.

## Phase 10 - Morning report

Write `OVERNIGHT-REPORT.md` (workspace root) and keep it short enough to read
with coffee:

| Repo | Branch | Commits | Tests before -> after | Cleanup | Security | UI fixes | Plugins ready for review | Pushed? |
|------|--------|---------|----------------------|---------|----------|----------|--------------------------|---------|

Then:
- Blocked items and why (with the exact command to resume).
- Decisions made without me.
- Things that need my review or a marketplace submission.
- What is left for next time.

## Stop conditions

Stop the whole run and write the question at the top of the notes if:
- an action is irreversible (data deletion, force-push, deployment, spending,
  credential rotation, external systems),
- a repo contains user changes you cannot safely separate,
- the plan is impossible.
Everything else: decide, document, continue.
````
