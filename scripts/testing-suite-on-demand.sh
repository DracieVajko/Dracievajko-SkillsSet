#!/usr/bin/env bash
# =============================================================================
# Testing Suite On Demand
# Installs what a test run needs into a throwaway sandbox, runs it, then
# removes everything. Nothing is added to your project permanently.
#
# Usage:
#   ./scripts/testing-suite-on-demand.sh web       <project-dir> <url>
#   ./scripts/testing-suite-on-demand.sh android   <project-dir>
#   ./scripts/testing-suite-on-demand.sh ios       <project-dir>
#   ./scripts/testing-suite-on-demand.sh security  <project-dir>
#   ./scripts/testing-suite-on-demand.sh all       <project-dir> [url]
#
# Options:
#   --keep      keep the sandbox and copy artifacts to <project-dir>/test-artifacts/
#   --headed    show the browser (web mode)
#
# Requirements: bash, node/npm (web), python3 (security), adb+emulator (android),
# xcodebuild (ios). Missing tools are reported and that mode is skipped.
# =============================================================================
set -uo pipefail

MODE="${1:-}"
PROJECT_DIR="${2:-.}"
URL="${3:-}"
KEEP=0
HEADED=0
for arg in "$@"; do
  [[ "$arg" == "--keep" ]] && KEEP=1
  [[ "$arg" == "--headed" ]] && HEADED=1
done

PROJECT_DIR="$(cd "$PROJECT_DIR" 2>/dev/null && pwd)" || { echo "Project dir not found"; exit 2; }
SANDBOX="$(mktemp -d "${TMPDIR:-/tmp}/ui-test-suite.XXXXXX")"
BROWSERS_DIR="$SANDBOX/pw-browsers"
ARTIFACTS="$PROJECT_DIR/test-artifacts"
FAILED=0
RAN=()

cleanup() {
  if [[ "$KEEP" -eq 1 ]]; then
    mkdir -p "$ARTIFACTS"
    cp -r "$SANDBOX"/reports/* "$ARTIFACTS"/ 2>/dev/null || true
    echo "Sandbox kept: $SANDBOX"
    echo "Artifacts copied to: $ARTIFACTS"
  else
    rm -rf "$SANDBOX"
    echo "Sandbox removed."
  fi
}
trap cleanup EXIT

have() { command -v "$1" >/dev/null 2>&1; }
note() { printf '\n\033[1;36m== %s\033[0m\n' "$*"; }
warn() { printf '\033[1;33m!! %s\033[0m\n' "$*"; }

mkdir -p "$SANDBOX/reports"

# ─────────────────────────────────────────────────────────────────────────────
# WEB: Playwright + axe, installed into the sandbox only
# ─────────────────────────────────────────────────────────────────────────────
run_web() {
  local target="${URL:-http://localhost:3000}"
  if ! have npx; then warn "npx/node not found - skipping web"; return 1; fi
  note "Web UI tests against $target"
  RAN+=("web")

  cd "$SANDBOX" || return 1
  npm init -y >/dev/null 2>&1
  npm install --no-audit --no-fund @playwright/test @axe-core/playwright >/dev/null 2>&1 || {
    warn "npm install failed - skipping web"; return 1; }

  PLAYWRIGHT_BROWSERS_PATH="$BROWSERS_DIR" npx playwright install chromium >/dev/null 2>&1 || {
    warn "Browser download failed - skipping web"; return 1; }

  mkdir -p tests
  cat > tests/ui.spec.ts <<'EOF'
import { test, expect } from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';

const URL = process.env.TARGET_URL!;

test('page loads without console errors', async ({ page }) => {
  const errors: string[] = [];
  page.on('pageerror', e => errors.push(String(e)));
  const res = await page.goto(URL, { waitUntil: 'networkidle' });
  expect(res?.status() ?? 0).toBeLessThan(400);
  expect(errors).toEqual([]);
});

test('no WCAG 2.2 AA axe violations', async ({ page }) => {
  await page.goto(URL, { waitUntil: 'networkidle' });
  const results = await new AxeBuilder({ page })
    .withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22a', 'wcag22aa'])
    .analyze();
  expect(results.violations).toEqual([]);
});

test('responsive smoke: no horizontal overflow', async ({ page }) => {
  for (const width of [390, 768, 1280]) {
    await page.setViewportSize({ width, height: 844 });
    await page.goto(URL, { waitUntil: 'networkidle' });
    const overflow = await page.evaluate(
      () => document.documentElement.scrollWidth - document.documentElement.clientWidth);
    expect(overflow, `horizontal overflow at ${width}px`).toBeLessThanOrEqual(1);
  }
});
EOF
  cat > playwright.config.ts <<'EOF'
import { defineConfig } from '@playwright/test';
export default defineConfig({
  testDir: './tests',
  timeout: 60000,
  retries: 1,
  reporter: [['list'], ['html', { outputFolder: 'reports/html', open: 'never' }]],
  use: { headless: !process.env.HEADED, screenshot: 'only-on-failure', trace: 'retain-on-failure' },
});
EOF
  TARGET_URL="$target" HEADED="$HEADED" PLAYWRIGHT_BROWSERS_PATH="$BROWSERS_DIR" \
    npx playwright test --reporter=list,html || FAILED=1
  mkdir -p reports
  mv playwright-report reports/html 2>/dev/null || true
  cp -r test-results reports/ 2>/dev/null || true
}

# ─────────────────────────────────────────────────────────────────────────────
# ANDROID: uses the project's own Gradle wrapper, no installs
# ─────────────────────────────────────────────────────────────────────────────
run_android() {
  note "Android instrumented tests"
  if [[ ! -x "$PROJECT_DIR/gradlew" && ! -f "$PROJECT_DIR/gradlew.bat" ]]; then
    warn "No Gradle wrapper in $PROJECT_DIR - skipping android"; return 1
  fi
  if ! have adb || [[ -z "$(adb devices | awk 'NR>1 && $2 == "device" {print $1; exit}')" ]]; then
    warn "No adb/emulator connected - run ./gradlew <managedDevice>DebugAndroidTest or start an emulator"
  fi
  RAN+=("android")
  cd "$PROJECT_DIR" || return 1
  if [[ -x ./gradlew ]]; then ./gradlew connectedDebugAndroidTest || FAILED=1
  else ./gradlew.bat connectedDebugAndroidTest || FAILED=1; fi
}

# ─────────────────────────────────────────────────────────────────────────────
# iOS: XCUITest via xcodebuild (macOS only)
# ─────────────────────────────────────────────────────────────────────────────
run_ios() {
  note "iOS UI tests"
  if ! have xcodebuild; then warn "xcodebuild not found (macOS only) - skipping ios"; return 1; fi
  RAN+=("ios")
  cd "$PROJECT_DIR" || return 1
  local scheme
  scheme="$(xcodebuild -list -json 2>/dev/null | python3 -c 'import json,sys; d=json.load(sys.stdin); s=d.get("project") or d.get("workspace") or {}; print((s.get("schemes") or ["App"])[0])' 2>/dev/null)"
  xcodebuild test -scheme "${scheme:-App}" -destination 'platform=iOS Simulator,name=iPhone 15' || FAILED=1
}

# ─────────────────────────────────────────────────────────────────────────────
# SECURITY: semgrep / gitleaks / trivy via ephemeral runners
# ─────────────────────────────────────────────────────────────────────────────
run_security() {
  note "Security scan of $PROJECT_DIR"
  RAN+=("security")
  cd "$PROJECT_DIR" || return 1

  if command -v uvx >/dev/null 2>&1; then
    uvx semgrep --config auto --quiet --error . > "$SANDBOX/reports/semgrep.txt" 2>&1 || FAILED=1
  elif command -v pipx >/dev/null 2>&1; then
    pipx run semgrep --config auto --quiet --error . > "$SANDBOX/reports/semgrep.txt" 2>&1 || FAILED=1
  elif have python3; then
    python3 -m venv "$SANDBOX/venv"
    "$SANDBOX/venv/bin/pip" -q install semgrep &&
      "$SANDBOX/venv/bin/semgrep" --config auto --quiet --error . > "$SANDBOX/reports/semgrep.txt" 2>&1 || FAILED=1
  else
    warn "No uvx/pipx/python3 - skipping semgrep"
  fi

  if have docker; then
    docker run --rm -v "$PROJECT_DIR:/repo" zricethezav/gitleaks:latest detect \
      --source /repo --no-banner > "$SANDBOX/reports/gitleaks.txt" 2>&1 || FAILED=1
    docker run --rm -v "$PROJECT_DIR:/repo" aquasec/trivy fs \
      --quiet --exit-code 1 /repo > "$SANDBOX/reports/trivy.txt" 2>&1 || FAILED=1
  else
    warn "docker not found - skipping gitleaks/trivy"
  fi

  [[ -f "$SANDBOX/reports/semgrep.txt" ]] && tail -20 "$SANDBOX/reports/semgrep.txt"
}

# ─────────────────────────────────────────────────────────────────────────────
# Dispatch
# ─────────────────────────────────────────────────────────────────────────────
SKIPPED=""
case "$MODE" in
  web)      run_web || SKIPPED="$MODE" ;;
  android)  run_android || SKIPPED="$MODE" ;;
  ios)      run_ios || SKIPPED="$MODE" ;;
  security) run_security || SKIPPED="$MODE" ;;
  all)
    run_web || SKIPPED="$SKIPPED web"
    run_android || SKIPPED="$SKIPPED android"
    run_ios || SKIPPED="$SKIPPED ios"
    run_security || SKIPPED="$SKIPPED security" ;;
  *)
    echo "Usage: $0 {web|android|ios|security|all} <project-dir> [url] [--keep] [--headed]"
    exit 2 ;;
esac

echo
echo "Modes run: ${RAN[*]:-none}"
if [[ ${#RAN[@]} -eq 0 ]]; then
  echo "RESULT: NOTHING RAN - every requested mode was skipped; see the warnings above."
  exit 2
fi
if [[ "$FAILED" -ne 0 ]]; then
  [[ "$KEEP" -eq 1 ]] && echo "RESULT: FAILURES - see the output above (artifacts kept)" || echo "RESULT: FAILURES - see the output above"
  exit 1
fi
if [[ "$MODE" != "all" && -n "$SKIPPED" ]]; then
  echo "RESULT: SKIPPED - $MODE did not run; see the warnings above."
  exit 1
fi
[[ -n "$SKIPPED" ]] && echo "Note: skipped modes:$SKIPPED"
echo "RESULT: OK"