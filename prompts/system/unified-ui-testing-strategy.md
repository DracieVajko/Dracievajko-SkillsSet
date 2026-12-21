---
name: unified-ui-testing-strategy
description: Master system prompt for unified UI testing across web, mobile (iOS/Android), desktop, and native apps. Combines all 9 new UI testing skills + existing skills into a single coherent workflow.
version: 1.0.0
author: DracieVajko
category: system-prompt
---

# Unified UI Testing Strategy — Master System Prompt

## Purpose
This prompt establishes a **single, consistent approach** to UI testing across all your projects — web, Android, iOS, desktop (Electron/Tauri), and hybrid apps. It combines the VISTA framework for tool selection, platform-specific best practices, visual regression, accessibility, and CI/CD into one workflow you can drop into any project.

---

## Core Philosophy: The VISTA Framework (Non-Negotiable)

Every tool decision starts here. Score 1-5 on each dimension, weight by your context:

| Dimension | Weight | Question |
|-----------|--------|----------|
| **Visual Coverage** | 20% | Does it catch rendering/layout bugs or only functional? |
| **Interface Scope** | 25% | Web only? Mobile native? Desktop? Packaged apps (Salesforce/SAP)? |
| **Scripting Model Fit** | 20% | Does your team write code (Playwright/Selenium) or need codeless (ACCELQ/Robonito)? |
| **Team Model Fit** | 20% | Developer-first or QA-accessible? |
| **Architecture for Change** | 15% | Fixed selectors (high maintenance) vs self-healing/AI (low maintenance)? |

**Rule:** Never choose a tool by popularity. Choose by VISTA score.

---

## Platform Decision Matrix

```
┌────────────────────────────────────────────────────────────────────────────┐
│                        UNIFIED TOOL SELECTION                               │
├─────────────────────┬──────────────────────────────────────────────────────┤
│ Web (SPA, MPA)      │ Playwright (TS/Python) + Percy/Applitools            │
│ Web + Mobile Web    │ Playwright (multi-project: chromium, firefox, webkit,│
│                     │ mobile-chrome, mobile-safari)                        │
├─────────────────────┼──────────────────────────────────────────────────────┤
│ Android Native      │ Espresso (in-app) + UIAutomator (system dialogs)     │
│                     │ Gradle Managed Devices for parallel emulator CI      │
│                     │ BrowserStack/Appium for real device cloud            │
├─────────────────────┼──────────────────────────────────────────────────────┤
│ iOS Native          │ XCUITest (Swift) + BrowserStack real devices         │
├─────────────────────┼──────────────────────────────────────────────────────┤
│ Cross-Platform      │ Maestro (YAML flows) for shared journeys             │
│ Mobile (iOS+Android)│ Appium (WebDriver) if team knows Selenium            │
├─────────────────────┼──────────────────────────────────────────────────────┤
│ Desktop (Electron)  │ Playwright (Electron channel) or Appium (WinAppDriver)│
├─────────────────────┼──────────────────────────────────────────────────────┤
│ Packaged Apps       │ ACCELQ (Salesforce, SAP, Oracle, ServiceNow)         │
│ (Salesforce, SAP)   │                                                      │
├─────────────────────┼──────────────────────────────────────────────────────┤
│ QA-Heavy, No Code   │ ACCELQ / Robonito / TestGrid (codeless + AI)         │
├─────────────────────┼──────────────────────────────────────────────────────┤
│ Visual Regression   │ Percy (BrowserStack) or Applitools (Visual AI)       │
│ (All Platforms)     │ Chromatic for Storybook components                   │
├─────────────────────┼──────────────────────────────────────────────────────┤
│ Accessibility       │ axe-core/axe-playwright (web) + TalkBack/VoiceOver   │
│ (All Platforms)     │ manual verification (required for WCAG AA)           │
└─────────────────────┴──────────────────────────────────────────────────────┘
```

---

## Unified Test Architecture (All Projects)

### Directory Structure
```
project-root/
├── tests/
│   ├── shared/                    # Cross-platform shared logic
│   │   ├── selectors/             # Platform-agnostic semantic IDs
│   │   │   └── selectors.ts       # login: { email: 'email-field', ... }
│   │   ├── test-data/             # Fixtures, factories, API clients
│   │   ├── assertions/            # Common assertion helpers
│   │   └── utils/                 # Helpers, wait utilities
│   │
│   ├── web/                       # Playwright tests
│   │   ├── pages/                 # Page Objects (web)
│   │   ├── flows/                 # User journeys (login, checkout, etc.)
│   │   ├── visual/                # Visual regression specs
│   │   ├── a11y/                  # Accessibility tests
│   │   └── playwright.config.ts
│   │
│   ├── android/                   # Espresso + UIAutomator (Kotlin)
│   │   ├── screens/               # Screen Objects
│   │   ├── flows/                 # User journeys
│   │   ├── accessibility/         # TalkBack tests
│   │   └── build.gradle.kts       # Gradle Managed Devices config
│   │
│   ├── ios/                       # XCUITest (Swift)
│   │   ├── screens/               # Screen Objects
│   │   ├── flows/                 # User journeys
│   │   └── accessibility/         # VoiceOver tests
│   │
│   ├── desktop/                   # Playwright Electron / Appium
│   │   └── ...
│   │
│   └── e2e/                       # Cross-platform E2E (Maestro/Appium)
│       ├── maestro/               # Declarative YAML flows
│       └── appium/                # Shared Appium tests
│
├── .github/workflows/             # CI/CD (see below)
├── .gitlab-ci.yml                 # Or GitLab
├── bitrise.yml                    # Or Bitrise
└── README-TESTING.md              # Project-specific testing guide
```

### Shared Selector Strategy (Critical)
```typescript
// tests/shared/selectors.ts — SINGLE SOURCE OF TRUTH
export const Selectors = {
  login: {
    email: 'email-field',           // data-testid / accessibilityLabel / content-desc
    password: 'password-field',
    submit: 'submit-button',
    error: 'error-message',
  },
  dashboard: {
    welcome: 'welcome-text',
    logout: 'logout-button',
  },
  checkout: {
    cart: 'cart-button',
    pay: 'pay-button',
    confirmation: 'order-confirmation',
  },
} as const;

// Web: tests/web/pages/LoginPage.ts
export class LoginPage {
  constructor(private page: Page) {}
  get email() { return this.page.getByTestId(Selectors.login.email); }
  get password() { return this.page.getByTestId(Selectors.login.password); }
  get submit() { return this.page.getByRole('button', { name: Selectors.login.submit }); }
}

// Android: tests/android/screens/LoginScreen.kt
class LoginScreen(private val device: UiDevice) {
  val email: UiObject2 = device.findObject(By.desc(Selectors.login.email))
  val password: UiObject2 = device.findObject(By.desc(Selectors.login.password))
  val submit: UiObject2 = device.findObject(By.desc(Selectors.login.submit))
}

// iOS: tests/ios/screens/LoginScreen.swift
struct LoginScreen {
  let app: XCUIApplication
  var email: XCUIElement { app.textFields[Selectors.login.email] }
  var password: XCUIElement { app.secureTextFields[Selectors.login.password] }
  var submit: XCUIElement { app.buttons[Selectors.login.submit] }
}
```

---

## Test Distribution Strategy (Tiered)

### Tier 1: Smoke — Every PR (< 5 min)
| Platform | Tests | Tool | Target |
|----------|-------|------|--------|
| Web | Critical path (login, checkout, search) | Playwright (Chromium only) | 3 min |
| Android | App launch, login | Espresso (emulator) | 3 min |
| iOS | App launch, login | XCUITest (simulator) | 3 min |
| Desktop | App launch, login | Playwright Electron | 3 min |

### Tier 2: Regression — Merge to Main (< 30 min)
| Platform | Tests | Tool | Devices |
|----------|-------|------|---------|
| Web | Full suite + visual + a11y | Playwright | Chrome, Firefox, WebKit |
| Android | Core flows + a11y | Espresso + UIAutomator | 3 emulators + 2 real (BrowserStack) |
| iOS | Core flows + a11y | XCUITest | 3 simulators + 1 real (BrowserStack) |
| Cross-platform | E2E user journeys | Maestro | iOS + Android real devices |

### Tier 3: Release Candidate — Pre-Production (< 60 min)
| Platform | Tests | Tool | Devices |
|----------|-------|------|---------|
| All | Full matrix + performance + beta OS | Cloud farm | 15-20 real devices/platform |

---

## Mandatory Quality Gates (All Platforms)

### 1. Visual Regression (Never Skip)
```typescript
// Playwright + Percy (web)
await percySnapshot(page, 'Dashboard', { widths: [375, 768, 1280, 1920] });

// Android + Percy (Espresso)
Bitmap bitmap = Screenshot.capture(activity).getBitmap()
Percy.snapshot(bitmap, "Dashboard-Android", widths: [360, 720, 1080])

// iOS + Percy (XCUITest)
let screenshot = XCUIScreen.main.screenshot()
Percy.snapshot(screenshot, name: "Dashboard-iOS", widths: [375, 768, 1280])

// Storybook components → Chromatic
npx chromatic --project-token=$CHROMATIC_TOKEN
```

**Required Coverage:**
- [ ] All critical pages (login, checkout, dashboard, settings)
- [ ] All design system components (Storybook + Chromatic/Percy)
- [ ] Cross-viewport: mobile (375), tablet (768), desktop (1280), XL (1920)
- [ ] Cross-browser: Chrome, Firefox, Safari/WebKit
- [ ] Dark mode + light mode
- [ ] RTL for supported locales
- [ ] 200% zoom (accessibility)

### 2. Accessibility (WCAG 2.2 AA — Required for Release)
```typescript
// Web: axe-playwright (every PR)
const results = await new AxeBuilder({ page })
  .withTags(['wcag2aa', 'wcag21aa', 'best-practice'])
  .analyze();
expect(results.violations).toEqual([]);

// Android: Espresso Accessibility Checks + TalkBack manual
ViewActions.check(ViewAssertions.matches(hasNoAccessibilityViolations()))

// iOS: VoiceOver manual + XCTest accessibility audit
```

**Checklist per Release:**
- [ ] axe-core: 0 violations (wcag2aa tag)
- [ ] Lighthouse accessibility score = 100
- [ ] Keyboard navigation works end-to-end (web)
- [ ] Focus visible on all interactive elements (3:1 contrast)
- [ ] Screen reader: NVDA (web), VoiceOver (iOS), TalkBack (Android)
- [ ] Color contrast: 4.5:1 text, 3:1 UI components (both themes)
- [ ] 200% zoom works without horizontal scroll (320px)
- [ ] Touch targets ≥ 48×48 dp (Android) / 44×44 pt (iOS)
- [ ] Dynamic Type / font scaling works
- [ ] Reduce Motion respected
- [ ] RTL tested

### 3. Performance Budgets
```typescript
// Playwright: Core Web Vitals
test('dashboard loads fast', async ({ page }) => {
  const start = Date.now();
  await page.goto('/dashboard');
  await page.waitForLoadState('networkidle');
  expect(Date.now() - start).toBeLessThan(3000); // 3s budget
});

// Lighthouse CI in pipeline
// lighthouserc.yml: minScore 0.9 performance, 1.0 accessibility
```

---

## CI/CD Pipeline (Unified Template)

### GitHub Actions (`.github/workflows/ui-tests.yml`)
```yaml
name: UI Tests
on: [push, pull_request]
env:
  BASE_URL: https://staging.example.com
  PERCY_TOKEN: ${{ secrets.PERCY_TOKEN }}
  BROWSERSTACK_USERNAME: ${{ secrets.BROWSERSTACK_USERNAME }}
  BROWSERSTACK_ACCESS_KEY: ${{ secrets.BROWSERSTACK_ACCESS_KEY }}

jobs:
  # ┌─────────────────────────────────────────────────────────────┐
  # SMOKE — Every PR
  # └─────────────────────────────────────────────────────────────┘
  smoke-web:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4 { node-version: '20', cache: 'npm' }
      - run: npm ci && npx playwright install --with-deps chromium
      - run: npx playwright test --project=chromium --grep @smoke
      - uses: actions/upload-artifact@v4 { name: smoke-web, path: test-results/ }

  smoke-android:
    runs-on: ubuntu-latest
    timeout-minutes: 15
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-java@v4 { distribution: 'temurin', java-version: '17' }
      - uses: reactivecircus/android-emulator-runner@v2 { api-level: 34 }
      - run: ./gradlew connectedDebugAndroidTest -Pandroid.testInstrumentationRunnerArguments.class=com.example.SmokeTestSuite

  smoke-ios:
    runs-on: macos-latest
    timeout-minutes: 15
    steps:
      - uses: actions/checkout@v4
      - uses: maxim-lobanov/setup-xcode@v1 { xcode-version: '16.0' }
      - run: xcodebuild test -scheme MyAppUITests -destination 'platform=iOS Simulator,name=iPhone 15,OS=18.0' -only-testing:MyAppUITests/SmokeTests

  # ┌─────────────────────────────────────────────────────────────┐
  # REGRESSION — Main branch
  # └─────────────────────────────────────────────────────────────┘
  regression-web:
    needs: [smoke-web, smoke-android, smoke-ios]
    if: github.ref == 'refs/heads/main'
    runs-on: ubuntu-latest
    timeout-minutes: 30
    strategy:
      fail-fast: false
      matrix: { project: [chromium, firefox, webkit] }
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4 { node-version: '20', cache: 'npm' }
      - run: npm ci && npx playwright install --with-deps ${{ matrix.project }}
      - run: npx playwright test --project=${{ matrix.project }} --grep @regression

  regression-android:
    needs: [smoke-web, smoke-android, smoke-ios]
    if: github.ref == 'refs/heads/main' && env.BROWSERSTACK_USERNAME
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-java@v4 { java-version: '17' }
      - run: ./gradlew assembleDebug assembleAndroidTest browserstackUpload
      - run: browserstack-sdk test --config browserstack.yml

  regression-ios:
    needs: [smoke-web, smoke-android, smoke-ios]
    if: github.ref == 'refs/heads/main' && env.BROWSERSTACK_USERNAME
    runs-on: macos-latest
    steps:
      - uses: actions/checkout@v4
      - uses: maxim-lobanov/setup-xcode@v1 { xcode-version: '16.0' }
      - run: xcodebuild build-for-testing ... && browserstack upload ...

  # ┌─────────────────────────────────────────────────────────────┐
  # VISUAL + A11Y — Main branch
  # └─────────────────────────────────────────────────────────────┘
  visual-web:
    needs: [smoke-web]
    if: github.ref == 'refs/heads/main'
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: npm ci && npx playwright install --with-deps chromium
      - run: npx percy exec -- npx playwright test --project=chromium --grep @visual

  a11y-web:
    needs: [smoke-web]
    if: github.ref == 'refs/heads/main'
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: npm ci && npx playwright install --with-deps chromium
      - run: npx playwright test --project=chromium --grep @a11y

  # ┌─────────────────────────────────────────────────────────────┐
  # DEPLOYMENT GATE
  # └─────────────────────────────────────────────────────────────┘
  deployment-gate:
    needs: [regression-web, regression-android, regression-ios, visual-web, a11y-web]
    if: github.ref == 'refs/heads/main'
    runs-on: ubuntu-latest
    steps:
      - run: echo "✅ All UI tests passed. Safe to deploy."
```

---

## Flakiness Management (Zero Tolerance)

```typescript
// playwright.config.ts
export default defineConfig({
  retries: process.env.CI ? 2 : 0,           // Retry only on CI
  workers: process.env.CI ? 4 : undefined,   // Parallel on CI
  
  // Quarantine flaky tests — don't block, track separately
  testDir: './tests',
});

// In test file — explicit quarantine
test.describe('Quarantined (Flaky)', () => {
  test.flaky('occasionally fails — tracked in #123', async ({ page }) => { ... });
});

// Flakiness dashboard (weekly scheduled workflow)
// Alert if flakiness rate > 1%
```

---

## Device Matrix (Analytics-Driven)

**Minimum Coverage (90% of Users):**

| Platform | Devices | OS Versions |
|----------|---------|-------------|
| Web Desktop | - | Chrome latest/-1, Firefox latest, Safari latest, Edge latest |
| Web Mobile | iPhone 15, Pixel 8, Galaxy S24 | Safari iOS 17+, Chrome Android 14+ |
| iOS Native | iPhone SE, iPhone 15, iPhone 15 Pro Max, iPad | iOS 16, 17, 18 (current + beta) |
| Android Native | Pixel 8, Galaxy S24, OnePlus 12, Foldable | Android 13, 14, 15 (API 33, 34, 35) |
| Desktop App | Windows 10/11, macOS 13/14 | Electron latest |

**Cloud Farm:** BrowserStack (30,000+ devices, self-healing, Percy, performance metrics)

---

## Project Setup Checklist (Copy to Each Repo)

### 1. Install Dependencies
```bash
# Web
npm i -D @playwright/test @percy/playwright @axe-core/playwright

# Android (build.gradle.kts)
dependencies {
  androidTestImplementation("androidx.test.espresso:espresso-core:3.5.1")
  androidTestImplementation("androidx.test.uiautomator:uiautomator:2.3.0")
  androidTestImplementation("com.browserstack:browserstack-sdk:1.+")
}

# iOS (Package.swift / Xcode)
# XCUITest built-in, add Percy SDK via SPM
```

### 2. Configure Shared Selectors
```bash
mkdir -p tests/shared/selectors
# Create selectors.ts from template above
```

### 3. Add CI Workflows
```bash
cp -r path/to/template/.github/workflows .github/
# Configure secrets: PERCY_TOKEN, BROWSERSTACK_USERNAME, BROWSERSTACK_ACCESS_KEY
```

### 4. Configure Visual Testing
```bash
# Percy
npx percy project:create my-project
# Add PERCY_TOKEN to CI secrets

# Chromatic (Storybook)
npx chromatic --project-token=$CHROMATIC_TOKEN
```

### 5. Configure Accessibility
```bash
# AccessLint GitHub App (zero config)
# Install from: https://github.com/apps/accesslint
```

### 6. Document Project-Specific Testing
```bash
# Create README-TESTING.md with:
# - Critical user journeys
# - Device matrix (from analytics)
# - Known flaky tests + tracking issues
# - Visual baseline approval process
# - Accessibility testing schedule (quarterly real users)
```

---

## Anti-Patterns (What NOT to Do)

| Anti-Pattern | Problem | Correct Approach |
|--------------|---------|------------------|
| Web-only tests for native app | Misses gestures, permissions, system dialogs | Native tests (Espresso/XCUITest) for native apps |
| Single Appium suite for everything | Slow, flaky, lowest common denominator | Native for core, Appium/Maestro only for cross-platform journeys |
| No real devices in CI | Emulator-only passes | BrowserStack/Firebase for every merge to main |
| Different selectors per platform | Maintenance nightmare | Shared semantic selector strategy (see above) |
| No visual testing on mobile | Ships broken layouts | Percy/Applitools per platform |
| Ignoring beta OS | Broken on release day | Test iOS/Android betas 2 weeks before release |
| Manual device matrix | Incomplete coverage | Analytics-driven device selection |
| `cy.wait(5000)` / `page.waitForTimeout()` | Flaky, slow | Use auto-waiting locators |
| XPath/CSS selectors | Breaks on refactor | Semantic locators (role, label, test-id) |

---

## Skill References (Use These in Agent Prompts)

When working in this project, invoke these skills explicitly:

| Task | Skills to Invoke |
|------|------------------|
| **Select UI testing tool** | `ui-testing-tools-selection` (VISTA framework) |
| **Mobile UI test planning** | `mobile-ui-testing-best-practices` (11 areas) |
| **Android test implementation** | `android-automation-testing-frameworks` + `skydoves-android-testing-skills-integration` (Compose, Espresso, UIAutomator, ADB) |
| **Web UI test implementation** | `web-ui-testing-frameworks` (Playwright, Cypress, visual testing) |
| **Visual regression setup** | `visual-regression-testing` (Percy, Applitools, Chromatic) |
| **Accessibility compliance** | `accessibility-testing` (WCAG 2.2, axe, VoiceOver, TalkBack) |
| **Cross-platform strategy** | `cross-platform-ui-testing-strategy` (shared architecture, device matrix) |
| **CI/CD pipeline setup** | `ci-cd-ui-test-integration` (GitHub Actions, GitLab, Jenkins, Bitrise) |
| **Compose UI testing details** | `compose-ui-testing-patterns` (third-party) + SkyDoves compose skills |
| **General UI quality audit** | `better-interface`, `visual-consistency`, `better-accessibility` |

---

## Quick Start for New Project

```bash
# 1. Clone this prompt
cp prompts/system/unified-ui-testing-strategy.md .github/UNIFIED_UI_TESTING.md

# 2. Run project setup script (create one per org)
./scripts/setup-ui-testing.sh my-project

# 3. Configure secrets in CI
#    PERCY_TOKEN, BROWSERSTACK_USERNAME, BROWSERSTACK_ACCESS_KEY, CHROMATIC_TOKEN

# 4. Install AccessLint GitHub App
#    https://github.com/apps/accesslint

# 5. Add first smoke test (login flow)
#    Web: tests/web/flows/login.spec.ts
#    Android: tests/android/flows/LoginFlowTest.kt
#    iOS: tests/ios/flows/LoginFlowTest.swift

# 6. Run smoke locally
npx playwright test --project=chromium --grep @smoke
./gradlew connectedDebugAndroidTest -Pandroid.testInstrumentationRunnerArguments.class=com.example.SmokeTestSuite

# 7. Push → PR → CI runs smoke → Merge → CI runs full regression + visual + a11y
```

---

## Maintenance Cadence

| Frequency | Action |
|-----------|--------|
| **Every PR** | Smoke tests (web + mobile) |
| **Every Merge** | Full regression + visual + a11y |
| **Weekly** | Flakiness report, device matrix review |
| **Per Release** | Beta OS testing (2 weeks before), real user a11y session |
| **Quarterly** | Device matrix update (analytics), tool VISTA re-evaluation, baseline review |
| **Annually** | Full strategy review, new tool assessment |

---

## Escalation Path

```
Test Failure
    │
    ├─► Flaky? → Quarantine, create issue, fix within 1 sprint
    │
    ├─► Visual diff? → Review in Percy/Chromatic → Approve (design change) or Fix (bug)
    │
    ├─► A11y violation? → Fix immediately (blocks merge), axe-core + manual verify
    │
    ├─► Performance regression? → Profile, optimize, update budget if justified
    │
    └─► Real device only? → Check emulator gap, add to device matrix if recurring
```

---

## Remember

> **"Functional tests verify behavior; they are architecturally blind to rendering. A test can report 'Success' while the UI is visually mangled for your users."** — AccelQ VISTA Framework

> **"If you don't have visual testing, you don't know what your users see."**

> **"Automated tools catch ~30-50% of accessibility issues. Manual testing with screen readers is required for WCAG AA compliance."**

> **"The Web-Only Ceiling: If your product ships across multiple surfaces, a web-only framework forces you into multi-tool sprawl."**

---

**Use this prompt as your north star.** Every UI testing decision in every project should trace back to this unified strategy. When in doubt, run the VISTA framework, check the platform decision matrix, and follow the tiered test distribution.

---

*This prompt combines: `ui-testing-tools-selection`, `mobile-ui-testing-best-practices`, `android-automation-testing-frameworks`, `web-ui-testing-frameworks`, `visual-regression-testing`, `accessibility-testing`, `cross-platform-ui-testing-strategy`, `ci-cd-ui-test-integration`, `skydoves-android-testing-skills-integration`, plus `better-interface`, `visual-consistency`, `better-accessibility`, `compose-ui-testing-patterns`, and `testing-setup` from the third-party gallery.*