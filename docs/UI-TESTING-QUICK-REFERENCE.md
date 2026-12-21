---
name: ui-testing-quick-reference
description: Quick reference card for unified UI testing — commands, skills, device matrix, CI/CD, and troubleshooting
version: 1.0.0
category: reference
---

# UI Testing Quick Reference Card

## 🎯 One-Line Summary
**Use VISTA framework to pick tools → Shared selectors across platforms → Tiered tests (smoke/regression/visual/a11y) → CI/CD gates → Real devices for release**

---

## 🛠 Tool Selection (VISTA Framework)

| Your Context | Recommended Tool |
|--------------|------------------|
| Web (SPA/MPA) | **Playwright** (TS/Python) + Percy/Applitools |
| Web + Mobile Web | Playwright multi-project (chromium, firefox, webkit, mobile-chrome, mobile-safari) |
| Android Native | **Espresso** (in-app) + **UIAutomator** (system) + Gradle Managed Devices |
| iOS Native | **XCUITest** (Swift) + BrowserStack |
| Cross-Platform Mobile | **Maestro** (YAML) or **Appium** (WebDriver) |
| Desktop (Electron) | Playwright (Electron) or Appium (WinAppDriver) |
| Packaged Apps (Salesforce/SAP) | **ACCELQ** |
| QA-Heavy, No Code | ACCELQ / Robonito / TestGrid |
| Visual Regression (All) | **Percy** (BrowserStack) or **Applitools** (Visual AI) |
| Accessibility (All) | **axe-core/axe-playwright** + manual VoiceOver/TalkBack |

---

## 🏷 Test Tags & When They Run

| Tag | Scope | Trigger | Target Time |
|-----|-------|---------|-------------|
| `@smoke` | Login, checkout, search | Every PR | < 5 min |
| `@regression` | Full feature coverage | Merge to main | < 30 min |
| `@visual` | Percy snapshots (4 viewports × 2 themes) | Merge to main | < 20 min |
| `@a11y` | axe-core (wcag2aa) | Merge to main | < 15 min |

---

## 📱 Device Matrix (90% Coverage)

| Platform | Devices | OS Versions |
|----------|---------|-------------|
| Web Desktop | Chrome, Firefox, Safari, Edge (latest/-1) | — |
| Web Mobile | iPhone 15, Pixel 8, Galaxy S24 | iOS 17+, Android 14+ |
| Android Native | Pixel 8, Galaxy S24, OnePlus 12, Foldable | Android 13, 14, 15 (API 33-35) |
| iOS Native | iPhone SE, 15, 15 Pro Max, iPad Pro | iOS 16, 17, 18 (current + beta) |
| Desktop | Windows 10/11, macOS 13/14 | Electron latest |

**Cloud:** BrowserStack (30k+ devices, self-healing, Percy, performance)

---

## ⚡ Quick Commands

```bash
# ─── Web (Playwright) ───
npm run test:web           # All tests
npm run test:web:smoke     # @smoke only (chromium)
npm run test:web:visual    # @visual (Percy)
npm run test:web:a11y      # @a11y (axe)
npx playwright test --project=chromium --grep @smoke

# ─── Android (Gradle) ───
./gradlew pixel8Api34_1DebugAndroidTest pixel8Api34_2DebugAndroidTest pixel8Api34_3DebugAndroidTest pixel8Api34_4DebugAndroidTest --parallel
./gradlew browserstackUpload && browserstack-sdk test --config browserstack.yml

# ─── iOS (Xcode) ───
xcodebuild test -scheme MyAppUITests -destination 'platform=iOS Simulator,name=iPhone 15,OS=18.0'

# ─── Cross-Platform (Maestro) ───
maestro test tests/e2e/maestro/login.yaml
maestro cloud tests/e2e/maestro/login.yaml --apiKey=$MAESTRO_API_KEY

# ─── Visual (Percy) ───
npx percy exec -- npx playwright test --project=chromium --grep @visual
```

---

## 🔑 Required CI Secrets

| Secret | Purpose | Get It From |
|--------|---------|-------------|
| `PERCY_TOKEN` | Visual regression | https://percy.io → Project Settings |
| `BROWSERSTACK_USERNAME` | Real device cloud | https://browserstack.com → Account Settings |
| `BROWSERSTACK_ACCESS_KEY` | Real device cloud | https://browserstack.com → Account Settings |
| `CHROMATIC_TOKEN` | Storybook visual | https://chromatic.com → Project Settings |
| `MAESTRO_API_KEY` | Maestro Cloud (optional) | https://maestro.mobile.dev → Settings |

---

## 🛡 Quality Gates (Must Pass for Release)

### Visual Regression
- [ ] All critical pages @visual (login, checkout, dashboard, settings)
- [ ] All design system components (Storybook + Chromatic/Percy)
- [ ] 4 viewports: 375, 768, 1280, 1920
- [ ] 3 browsers: Chrome, Firefox, WebKit
- [ ] Light + Dark mode
- [ ] RTL for supported locales
- [ ] 200% zoom (320px width)

### Accessibility (WCAG 2.2 AA)
- [ ] axe-core: 0 violations (wcag2aa tag)
- [ ] Lighthouse: 100 accessibility score
- [ ] Keyboard nav works (web)
- [ ] Focus visible 3:1 contrast
- [ ] Screen readers: NVDA, VoiceOver, TalkBack
- [ ] Contrast: 4.5:1 text, 3:1 UI (both themes)
- [ ] 200% zoom works
- [ ] Touch targets: 48×48dp (Android), 44×44pt (iOS)
- [ ] Dynamic Type / font scaling
- [ ] Reduce Motion respected

### Performance
- [ ] Page load < 3s (Core Web Vitals)
- [ ] Lighthouse performance ≥ 0.9

---

## 🚨 Anti-Patterns (Don't Do These)

| ❌ Don't | ✅ Do |
|----------|-------|
| Web-only tests for native app | Native Espresso/XCUITest for native |
| Single Appium suite for everything | Native for core, Appium/Maestro for cross-platform only |
| No real devices in CI | BrowserStack/Firebase every merge |
| Different selectors per platform | Shared semantic selectors (`tests/shared/selectors.ts`) |
| No visual testing on mobile | Percy/Applitools per platform |
| Ignoring beta OS | Test iOS/Android betas 2 weeks before release |
| `cy.wait(5000)` / `page.waitForTimeout()` | Auto-waiting locators |
| XPath/CSS selectors | Semantic locators (role, label, test-id) |

---

## 🔧 Skills to Invoke (In Agent Prompts)

| Task | Skills |
|------|--------|
| Pick UI testing tool | `ui-testing-tools-selection` |
| Mobile test planning | `mobile-ui-testing-best-practices` |
| Android implementation | `android-automation-testing-frameworks` + `skydoves-android-testing-skills-integration` |
| Web implementation | `web-ui-testing-frameworks` |
| Visual regression setup | `visual-regression-testing` |
| Accessibility compliance | `accessibility-testing` |
| Cross-platform strategy | `cross-platform-ui-testing-strategy` |
| CI/CD pipeline | `ci-cd-ui-test-integration` |
| Compose UI details | `compose-ui-testing-patterns` (third-party) |
| General UI audit | `better-interface`, `visual-consistency`, `better-accessibility` |

---

## 📂 Project Structure Template

```
tests/
├── shared/
│   ├── selectors.ts          # ← SINGLE SOURCE OF TRUTH
│   ├── test-data/
│   ├── assertions/
│   └── utils/
├── web/
│   ├── pages/                # Page Objects
│   ├── flows/                # @smoke, @regression
│   ├── visual/               # @visual (Percy)
│   ├── a11y/                 # @a11y (axe)
│   └── playwright.config.ts
├── android/
│   ├── screens/              # Screen Objects (Espresso + UIAutomator)
│   ├── flows/
│   └── build.gradle.kts      # Gradle Managed Devices
├── ios/
│   ├── screens/              # Screen Objects (XCUITest)
│   └── flows/
├── desktop/
└── e2e/
    ├── maestro/              # YAML flows (cross-platform)
    └── appium/               # Shared Appium tests
```

---

## 🔄 Maintenance Cadence

| Frequency | Action |
|-----------|--------|
| Every PR | Smoke tests (web + mobile) |
| Every Merge | Full regression + visual + a11y |
| Weekly | Flakiness report, device matrix review |
| Per Release | Beta OS testing (2 weeks prior), real user a11y |
| Quarterly | Device matrix update, tool VISTA re-eval, baseline review |
| Annually | Full strategy review, new tool assessment |

---

## 📚 Master Documentation

| File | Purpose |
|------|---------|
| `prompts/system/overnight-full-maintenance.md` | Complete master prompt (Appendix F is the UI strategy) |
| `scripts/setup-ui-testing.sh` / `.ps1` | Scaffold new project in 1 command |
| `README-TESTING.md` | Project-specific testing guide |
| `docs/UI-TESTING-QUICK-REFERENCE.md` | This card |

---

## 🆘 Troubleshooting Quick Fixes

| Symptom | Likely Cause | Fix |
|---------|--------------|-----|
| Test flaky | Timing, race condition | Add `test.flaky()`, create issue, fix in sprint |
| Visual diff in Percy | Design change or bug | Review in Percy → Approve (design) or Fix (bug) |
| A11y violation blocks merge | Missing label, contrast, ARIA | Fix immediately, re-run axe |
| Slow test (>30s) | Unnecessary waits, bad selectors | Profile, use semantic locators |
| Works on emulator, fails on device | Emulator gap | Add to device matrix, investigate |
| Keyboard nav broken | Missing focus styles, tab order | Add `:focus-visible`, fix DOM order |
| Touch targets too small | Fixed 44×44/48×48 not met | Use `min-height`, `min-width`, proper padding |

---

*Keep this card handy. When in doubt → VISTA framework → Platform matrix → Tiered tests → CI gates.*