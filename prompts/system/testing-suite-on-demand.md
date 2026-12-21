---
name: testing-suite-on-demand
description: Run the full testing suite on any project at any time without polluting it - a script installs what is needed into a throwaway sandbox, runs the tests, then removes everything.
version: 1.0.0
author: DracieVajko
category: system-prompt
---

# Testing Suite On Demand

You cannot keep a whole testing suite installed in every project, and you should
not. Instead this skillset ships a **self-cleaning runner**: it installs what a
run needs into a temporary sandbox, runs the tests against your project, and
deletes the sandbox afterwards (keeping only the reports if you ask).

The script is `scripts/testing-suite-on-demand.sh` in this collection.

## Usage

```bash
# Web UI: Playwright + axe (WCAG 2.2 AA) + responsive overflow check
./scripts/testing-suite-on-demand.sh web     <project-dir> <url>

# Android instrumented tests (uses the project's own Gradle wrapper)
./scripts/testing-suite-on-demand.sh android <project-dir>

# iOS XCUITest via xcodebuild (macOS)
./scripts/testing-suite-on-demand.sh ios     <project-dir>

# Security: semgrep + gitleaks + trivy through ephemeral runners
./scripts/testing-suite-on-demand.sh security <project-dir>

# Everything the machine supports
./scripts/testing-suite-on-demand.sh all     <project-dir> [url]
```

Options:
- `--keep` - keep the sandbox and copy reports to `<project-dir>/test-artifacts/`
- `--headed` - show the browser during the web run

## What it installs, and where

| Mode | Tool | Where it is installed |
|------|------|-----------------------|
| web | `@playwright/test`, `@axe-core/playwright`, Chromium | temp sandbox (`mktemp -d`) - never in your project |
| security | `semgrep` | via `uvx` / `pipx` / temp venv |
| security | `gitleaks`, `trivy` | ephemeral `docker run --rm` containers |
| android | nothing - uses the project's Gradle wrapper | - |
| ios | nothing - uses `xcodebuild` | - |

Nothing is written to the project except, with `--keep`, a `test-artifacts/`
folder with the HTML report, screenshots and traces.

## Rules for the agent using this

1. Pick the mode from the project's stack; do not run `all` blindly.
2. Report exact commands and their output - never claim a test passed without it.
3. If a tool is missing, say so and continue with the modes that work.
4. On failure, use `--keep`, read the artifacts, fix the root cause, re-run.
5. Delete the kept sandbox and `test-artifacts/` when you are done, or leave them
   only if the user asked to keep the evidence.

## Why not just install the suite in the project?

Because it drifts, bloats the repo and breaks other projects' dependency
versions. An ephemeral sandbox gives you the latest tools on demand, with zero
permanent footprint. The same reasoning is why the shareable test templates live
in this collection as skills and prompts, not as a committed `node_modules/`.
