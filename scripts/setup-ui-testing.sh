#!/usr/bin/env bash
# =============================================================================
# Unified UI Testing Setup Script
# Run this in each new project to scaffold the complete testing infrastructure
# =============================================================================

set -euo pipefail

PROJECT_NAME="${1:-my-project}"
PROJECT_ROOT="$(pwd)"

echo "🚀 Setting up Unified UI Testing for: $PROJECT_NAME"
echo "=================================================="

# ─────────────────────────────────────────────────────────────────────────────
# 1. Directory Structure
# ─────────────────────────────────────────────────────────────────────────────
echo "📁 Creating directory structure..."
mkdir -p tests/shared/{selectors,test-data,assertions,utils}
mkdir -p tests/web/{pages,flows,visual,a11y}
mkdir -p tests/android/{screens,flows,accessibility}
mkdir -p tests/ios/{screens,flows,accessibility}
mkdir -p tests/desktop
mkdir -p tests/e2e/{maestro,appium}
mkdir -p .github/workflows

# ─────────────────────────────────────────────────────────────────────────────
# 2. Shared Selectors Template
# ─────────────────────────────────────────────────────────────────────────────
cat > tests/shared/selectors.ts << 'EOF'
// =============================================================================
// SHARED SEMANTIC SELECTORS — Single Source of Truth for All Platforms
// =============================================================================
// Use: data-testid (web), accessibilityLabel (iOS), content-desc (Android)
// =============================================================================

export const Selectors = {
  // Authentication
  login: {
    email: 'email-field',
    password: 'password-field',
    submit: 'submit-button',
    error: 'error-message',
    forgotPassword: 'forgot-password-link',
    signup: 'signup-link',
  },

  // Dashboard / Home
  dashboard: {
    welcome: 'welcome-text',
    userMenu: 'user-menu-button',
    logout: 'logout-button',
    navigation: 'main-navigation',
  },

  // Checkout / Purchase Flow
  checkout: {
    cart: 'cart-button',
    cartCount: 'cart-count-badge',
    proceedToCheckout: 'checkout-button',
    shippingAddress: 'shipping-address-form',
    paymentMethod: 'payment-method-selector',
    placeOrder: 'place-order-button',
    confirmation: 'order-confirmation',
    orderNumber: 'order-number',
  },

  // Forms (Generic)
  form: {
    submit: 'form-submit',
    cancel: 'form-cancel',
    fieldError: 'field-error',
    requiredIndicator: 'required-indicator',
  },

  // Modals / Dialogs
  modal: {
    container: 'modal-container',
    close: 'modal-close',
    confirm: 'modal-confirm',
    cancel: 'modal-cancel',
  },

  // Navigation
  nav: {
    back: 'back-button',
    home: 'home-button',
    search: 'search-input',
    menu: 'menu-button',
  },

  // Data Display
  table: {
    container: 'data-table',
    row: 'table-row',
    cell: 'table-cell',
    sortHeader: 'sort-header',
    pagination: 'pagination',
  },

  // Feedback
  toast: 'toast-notification',
  loading: 'loading-indicator',
  emptyState: 'empty-state',
} as const;

export type Selectors = typeof Selectors;
EOF

# ─────────────────────────────────────────────────────────────────────────────
# 3. Package.json Additions (Web)
# ─────────────────────────────────────────────────────────────────────────────
if [[ -f package.json ]]; then
  echo "📦 Adding test dependencies to package.json..."
  # Note: User should run these manually or use a node script
  cat << 'EOF'

# Run these manually:
npm i -D @playwright/test@latest @percy/playwright@latest @axe-core/playwright@latest
npm i -D @playwright/test @percy/playwright @axe-core/playwright
npx playwright install --with-deps
EOF
fi

# ─────────────────────────────────────────────────────────────────────────────
# 4. Playwright Config (Web)
# ─────────────────────────────────────────────────────────────────────────────
cat > tests/web/playwright.config.ts << 'EOF'
import { defineConfig, devices } from '@playwright/test';

export default defineConfig({
  testDir: './tests/web',
  fullyParallel: true,
  forbidOnly: !!process.env.CI,
  retries: process.env.CI ? 2 : 0,
  workers: process.env.CI ? 4 : undefined,
  reporter: [['html', { outputFolder: 'playwright-report' }], ['json', { outputFile: 'test-results/results.json' }]],
  
  use: {
    baseURL: process.env.BASE_URL || 'http://localhost:3000',
    trace: 'on-first-retry',
    screenshot: 'only-on-failure',
    video: 'retain-on-failure',
    actionTimeout: 15000,
    navigationTimeout: 30000,
  },

  projects: [
    { name: 'chromium', use: { ...devices['Desktop Chrome'] } },
    { name: 'firefox', use: { ...devices['Desktop Firefox'] } },
    { name: 'webkit', use: { ...devices['Desktop Safari'] } },
    { name: 'mobile-chrome', use: { ...devices['Pixel 7'] } },
    { name: 'mobile-safari', use: { ...devices['iPhone 15'] } },
    { name: 'tablet', use: { ...devices['iPad Pro'] } },
  ],

  webServer: {
    command: 'npm run dev',
    url: 'http://localhost:3000',
    reuseExistingServer: !process.env.CI,
    timeout: 120000,
  },

  expect: {
    toHaveScreenshot: {
      maxDiffPixels: 100,
      threshold: 0.2,
    },
  },
});
EOF

# ─────────────────────────────────────────────────────────────────────────────
# 5. Playwright Smoke Test Example
# ─────────────────────────────────────────────────────────────────────────────
cat > tests/web/flows/login.spec.ts << 'EOF'
import { test, expect } from '@playwright/test';
import { Selectors } from '../../shared/selectors';

test.describe('@smoke Login Flow', () => {
  test.beforeEach(async ({ page }) => {
    await page.goto('/login');
  });

  test('successful login redirects to dashboard', async ({ page }) => {
    await page.getByTestId(Selectors.login.email).fill('test@example.com');
    await page.getByTestId(Selectors.login.password).fill('password123');
    await page.getByTestId(Selectors.login.submit).click();
    
    await expect(page).toHaveURL(/.*dashboard/);
    await expect(page.getByTestId(Selectors.dashboard.welcome)).toBeVisible();
  });

  test('shows error for invalid credentials', async ({ page }) => {
    await page.getByTestId(Selectors.login.email).fill('wrong@example.com');
    await page.getByTestId(Selectors.login.password).fill('wrong');
    await page.getByTestId(Selectors.login.submit).click();
    
    await expect(page.getByTestId(Selectors.login.error)).toBeVisible();
    await expect(page.getByTestId(Selectors.login.error)).toContainText('Invalid');
  });
});
EOF

# ─────────────────────────────────────────────────────────────────────────────
# 6. Visual Regression Test Example
# ─────────────────────────────────────────────────────────────────────────────
cat > tests/web/visual/dashboard.visual.spec.ts << 'EOF'
import { test } from '@playwright/test';
import percySnapshot from '@percy/playwright';
import { Selectors } from '../../shared/selectors';

const VIEWPORTS = [
  { name: 'mobile', width: 375, height: 667 },
  { name: 'tablet', width: 768, height: 1024 },
  { name: 'desktop', width: 1280, height: 720 },
  { name: 'desktop-xl', width: 1920, height: 1080 },
];

test.describe('@visual Dashboard Visual Regression', () => {
  test.beforeEach(async ({ page }) => {
    await page.goto('/dashboard');
    await page.waitForLoadState('networkidle');
  });

  for (const vp of VIEWPORTS) {
    test(`Dashboard - ${vp.name} (${vp.width}x${vp.height})`, async ({ page }) => {
      await page.setViewportSize({ width: vp.width, height: vp.height });
      await percySnapshot(page, `Dashboard - ${vp.name}`, { widths: [vp.width] });
    });
  }

  test('Dark mode', async ({ page }) => {
    await page.emulateMedia({ colorScheme: 'dark' });
    await percySnapshot(page, 'Dashboard - Dark Mode', { widths: [375, 768, 1280] });
  });

  test('RTL (Arabic)', async ({ page }) => {
    await page.addStyleTag({ content: 'html { direction: rtl; }' });
    await percySnapshot(page, 'Dashboard - RTL', { widths: [375, 768, 1280] });
  });
});
EOF

# ─────────────────────────────────────────────────────────────────────────────
# 7. Accessibility Test Example
# ─────────────────────────────────────────────────────────────────────────────
cat > tests/web/a11y/dashboard.a11y.spec.ts << 'EOF'
import { test, expect } from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';

test.describe('@a11y Dashboard Accessibility', () => {
  test('no WCAG 2.2 AA violations', async ({ page }) => {
    await page.goto('/dashboard');
    await page.waitForLoadState('networkidle');

    const results = await new AxeBuilder({ page })
      .withTags(['wcag2aa', 'wcag21aa', 'best-practice'])
      .analyze();

    expect(results.violations).toEqual([]);
  });

  test('keyboard navigation works', async ({ page }) => {
    await page.goto('/dashboard');
    
    // Tab through all focusable elements
    const focusableCount = await page.locator(':focusable').count();
    expect(focusableCount).toBeGreaterThan(0);
    
    // First tab should focus skip link or first interactive
    await page.keyboard.press('Tab');
    const firstFocused = await page.locator(':focus').getAttribute('data-testid');
    expect(firstFocused).toBeTruthy();
  });
});
EOF

# ─────────────────────────────────────────────────────────────────────────────
# 8. Android Gradle Config (Gradle Managed Devices)
# ─────────────────────────────────────────────────────────────────────────────
cat > tests/android/build.gradle.kts << 'EOF'
// tests/android/build.gradle.kts — Add to your app module's build.gradle.kts
// This is a template — merge with your existing config

android {
    defaultConfig {
        testInstrumentationRunner = "androidx.test.runner.AndroidJUnitRunner"
    }

    testOptions {
        // Gradle Managed Devices for parallel emulator testing
        managedDevices {
            devices {
                // Pixel 8 API 34 (4 shards for parallel execution)
                create("pixel8Api34_1", com.android.build.api.dsl.ManagedVirtualDevice::class) {
                    device = "pixel_8"
                    apiLevel = 34
                    abi = "arm64"
                }
                create("pixel8Api34_2", com.android.build.api.dsl.ManagedVirtualDevice::class) {
                    device = "pixel_8"
                    apiLevel = 34
                    abi = "arm64"
                }
                create("pixel8Api34_3", com.android.build.api.dsl.ManagedVirtualDevice::class) {
                    device = "pixel_8"
                    apiLevel = 34
                    abi = "arm64"
                }
                create("pixel8Api34_4", com.android.build.api.dsl.ManagedVirtualDevice::class) {
                    device = "pixel_8"
                    apiLevel = 34
                    abi = "arm64"
                }
                
                // Galaxy S24 API 34 (Samsung OEM)
                create("galaxyS24Api34", com.android.build.api.dsl.ManagedVirtualDevice::class) {
                    device = "galaxy_s24"
                    apiLevel = 34
                    abi = "arm64"
                }
            }
        }
        
        execution = "ANDROIDX_TEST_ORCHESTRATOR"
    }

    // BrowserStack SDK
    dependencies {
        androidTestImplementation("com.browserstack:browserstack-sdk:1.+")
    }
}

// browserstack.yml (place in project root)
// userName: ${BROWSERSTACK_USERNAME}
// accessKey: ${BROWSERSTACK_ACCESS_KEY}
// framework: espresso
// app: ./app/build/outputs/apk/debug/app-debug.apk
// testSuite: ./app/build/outputs/apk/androidTest/debug/app-debug-androidTest.apk
// devices:
//   - "Samsung Galaxy S24"
//   - "Google Pixel 8"
//   - "OnePlus 12"
// parallel: 5
EOF

# ─────────────────────────────────────────────────────────────────────────────
# 9. Android Espresso Test Example
# ─────────────────────────────────────────────────────────────────────────────
mkdir -p tests/android/screens
cat > tests/android/screens/LoginScreen.kt << 'EOF'
package com.example.test.screens

import androidx.test.espresso.Espresso.onView
import androidx.test.espresso.matcher.ViewMatchers.*
import androidx.test.uiautomator.By
import androidx.test.uiautomator.UiDevice
import androidx.test.uiautomator.UiObject2
import androidx.test.platform.app.InstrumentationRegistry
import com.example.test.shared.Selectors

class LoginScreen(private val device: UiDevice = UiDevice.getInstance(InstrumentationRegistry.getInstrumentation())) {

    // In-app elements (Espresso)
    val email = onView(withId(Selectors.login.email))
    val password = onView(withId(Selectors.login.password))
    val submit = onView(withId(Selectors.login.submit))
    val error = onView(withId(Selectors.login.error))

    // System dialog elements (UIAutomator)
    val permissionAllow: UiObject2 = device.findObject(By.text("Allow"))
    val permissionDeny: UiObject2 = device.findObject(By.text("Don't allow"))

    fun login(email: String, password: String) {
        this.email.perform(androidx.test.espresso.action.ViewActions.typeText(email))
        this.password.perform(androidx.test.espresso.action.ViewActions.typeText(password))
        this.submit.perform(androidx.test.espresso.action.ViewActions.click())
    }

    fun grantCameraPermission() {
        if (permissionAllow.waitForExists(5000)) {
            permissionAllow.click()
        }
    }
}
EOF

cat > tests/android/flows/LoginFlowTest.kt << 'EOF'
package com.example.test.flows

import android.content.Context
import androidx.test.core.app.ApplicationProvider
import androidx.test.espresso.Espresso.onView
import androidx.test.espresso.assertion.ViewAssertions.matches
import androidx.test.espresso.matcher.ViewMatchers.*
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.uiautomator.UiDevice
import com.example.test.screens.LoginScreen
import org.junit.Before
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class LoginFlowTest {

    private val context: Context = ApplicationProvider.getApplicationContext<Context>()
    private val device = UiDevice.getInstance(androidx.test.platform.app.InstrumentationRegistry.getInstrumentation())
    private val loginScreen = LoginScreen(device)

    @Before
    fun setUp() {
        // Clear app data, reset state
    }

    @Test
    fun successfulLogin() {
        loginScreen.login("test@example.com", "password123")
        onView(withId(com.example.test.shared.Selectors.dashboard.welcome))
            .check(matches(isDisplayed()))
    }

    @Test
    fun loginWithInvalidCredentialsShowsError() {
        loginScreen.login("wrong@example.com", "wrong")
        onView(withId(com.example.test.shared.Selectors.login.error))
            .check(matches(allOf(isDisplayed(), withText("Invalid credentials"))))
    }
}
EOF

# ─────────────────────────────────────────────────────────────────────────────
# 10. iOS XCUITest Example
# ─────────────────────────────────────────────────────────────────────────────
mkdir -p tests/ios/screens
cat > tests/ios/screens/LoginScreen.swift << 'EOF'
// tests/ios/screens/LoginScreen.swift
import XCTest

struct LoginScreen {
    let app: XCUIApplication
    
    var emailField: XCUIElement { app.textFields[Selectors.login.email] }
    var passwordField: XCUIElement { app.secureTextFields[Selectors.login.password] }
    var submitButton: XCUIElement { app.buttons[Selectors.login.submit] }
    var errorLabel: XCUIElement { app.staticTexts[Selectors.login.error] }
    var welcomeText: XCUIElement { app.staticTexts[Selectors.dashboard.welcome] }
    
    func login(email: String, password: String) {
        emailField.tap()
        emailField.typeText(email)
        passwordField.tap()
        passwordField.typeText(password)
        submitButton.tap()
    }
}

// Shared selectors (add to your Swift test target)
struct Selectors {
    struct login {
        static let email = "email-field"
        static let password = "password-field"
        static let submit = "submit-button"
        static let error = "error-message"
    }
    struct dashboard {
        static let welcome = "welcome-text"
        static let logout = "logout-button"
    }
}
EOF

cat > tests/ios/flows/LoginFlowTest.swift << 'EOF'
// tests/ios/flows/LoginFlowTest.swift
import XCTest

final class LoginFlowTest: XCTestCase {
    let app = XCUIApplication()
    let loginScreen = LoginScreen(app: XCUIApplication())
    
    override func setUp() {
        continueAfterFailure = false
        app.launchArguments = ["-UITest", "true"]
        app.launch()
    }
    
    func testSuccessfulLogin() {
        loginScreen.login(email: "test@example.com", password: "password123")
        XCTAssertTrue(loginScreen.welcomeText.waitForExistence(timeout: 5))
    }
    
    func testInvalidCredentialsShowsError() {
        loginScreen.login(email: "wrong@example.com", password: "wrong")
        XCTAssertTrue(loginScreen.errorLabel.waitForExistence(timeout: 5))
        XCTAssertTrue(loginScreen.errorLabel.label.contains("Invalid"))
    }
}
EOF

# ─────────────────────────────────────────────────────────────────────────────
# 11. Maestro Flow Example (Cross-Platform)
# ─────────────────────────────────────────────────────────────────────────────
mkdir -p tests/e2e/maestro
cat > tests/e2e/maestro/login.yaml << 'EOF'
# tests/e2e/maestro/login.yaml — Runs on iOS, Android, Web (Maestro Cloud)
appId: com.example.app
webUrl: https://staging.example.com
---
- launchApp
- tapOn: "Email"
- inputText: "test@example.com"
- tapOn: "Password"
- inputText: "password123"
- tapOn: "Login"
- assertVisible: "Welcome"
- optional:
    - tapOn: "Allow"  # Camera permission
EOF

cat > tests/e2e/maestro/checkout.yaml << 'EOF'
appId: com.example.app
webUrl: https://staging.example.com/checkout
---
- tapOn: "Add to Cart"
- assertVisible: "1"
- tapOn: "Cart"
- tapOn: "Checkout"
- inputText: "John Doe"
- tapOn: "Address"
- inputText: "123 Main St"
- tapOn: "Continue"
- tapOn: "Credit Card"
- inputText: "4242 4242 4242 4242"
- tapOn: "Pay"
- assertVisible: "Order Confirmed"
EOF

# ─────────────────────────────────────────────────────────────────────────────
# 12. GitHub Actions Workflow
# ─────────────────────────────────────────────────────────────────────────────
cat > .github/workflows/ui-tests.yml << 'EOF'
# .github/workflows/ui-tests.yml
# Copy this file and configure secrets:
# PERCY_TOKEN, BROWSERSTACK_USERNAME, BROWSERSTACK_ACCESS_KEY, CHROMATIC_TOKEN

name: UI Tests
on: [push, pull_request]
env:
  BASE_URL: https://staging.example.com
  PERCY_TOKEN: ${{ secrets.PERCY_TOKEN }}
  BROWSERSTACK_USERNAME: ${{ secrets.BROWSERSTACK_USERNAME }}
  BROWSERSTACK_ACCESS_KEY: ${{ secrets.BROWSERSTACK_ACCESS_KEY }}

jobs:
  # Smoke tests — every PR
  smoke-web:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4 { node-version: '20', cache: 'npm' }
      - run: npm ci
      - run: npx playwright install --with-deps chromium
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

  # Regression — main branch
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

  deployment-gate:
    needs: [regression-web, regression-android, visual-web, a11y-web]
    if: github.ref == 'refs/heads/main'
    runs-on: ubuntu-latest
    steps:
      - run: echo "✅ All UI tests passed. Safe to deploy."
EOF

# ─────────────────────────────────────────────────────────────────────────────
# 13. README-TESTING.md Template
# ─────────────────────────────────────────────────────────────────────────────
cat > README-TESTING.md << 'EOF'
# Project Testing Guide

## Quick Commands

```bash
# Web tests
npm run test:web           # All web tests
npm run test:web:smoke     # Smoke only (chromium)
npm run test:web:visual    # Visual regression
npm run test:web:a11y      # Accessibility

# Android tests
./gradlew pixel8Api34_1DebugAndroidTest pixel8Api34_2DebugAndroidTest pixel8Api34_3DebugAndroidTest pixel8Api34_4DebugAndroidTest --parallel
./gradlew browserstackUpload && browserstack-sdk test --config browserstack.yml

# iOS tests
xcodebuild test -scheme MyAppUITests -destination 'platform=iOS Simulator,name=iPhone 15,OS=18.0'

# Cross-platform (Maestro)
maestro test tests/e2e/maestro/login.yaml
maestro cloud tests/e2e/maestro/login.yaml --apiKey=$MAESTRO_API_KEY
```

## Test Tags

| Tag | Purpose | Runs On |
|-----|---------|---------|
| `@smoke` | Critical path, fast | Every PR |
| `@regression` | Full feature coverage | Merge to main |
| `@visual` | Visual regression (Percy) | Merge to main |
| `@a11y` | Accessibility (axe) | Merge to main |

## Device Matrix

| Platform | Devices | Source |
|----------|---------|--------|
| Web | Chrome, Firefox, Safari, Mobile Chrome, Mobile Safari | Playwright devices |
| Android | Pixel 8 (x4), Galaxy S24 | Gradle Managed Devices + BrowserStack |
| iOS | iPhone 15, iPhone 15 Pro Max, iPad Pro | Simulator + BrowserStack |

## Visual Testing

- **Tool:** Percy (BrowserStack)
- **Baselines:** Approved via Percy dashboard
- **Review:** Required for all visual changes
- **Coverage:** All critical pages × 4 viewports × 2 themes × RTL

## Accessibility

- **Automated:** axe-core (wcag2aa tag) — runs every PR
- **Manual:** Quarterly sessions with screen reader users
- **Standard:** WCAG 2.2 AA

## Flakiness

- Quarantined tests: `test.flaky()` with issue link
- Target: < 1% flakiness rate
- Weekly automated report

## Secrets Required

| Secret | Purpose |
|--------|---------|
| `PERCY_TOKEN` | Visual regression |
| `BROWSERSTACK_USERNAME` | Real device cloud |
| `BROWSERSTACK_ACCESS_KEY` | Real device cloud |
| `CHROMATIC_TOKEN` | Storybook visual testing |
| `MAESTRO_API_KEY` | Maestro Cloud (optional) |

## Adding New Tests

1. Add selectors to `tests/shared/selectors.ts`
2. Create Page/Screen Objects using shared selectors
3. Write test with appropriate tag (`@smoke`, `@regression`, `@visual`, `@a11y`)
4. Run locally, verify in CI
5. For visual: approve baseline in Percy dashboard

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Flaky test | Add `test.flaky()`, create GitHub issue, fix within sprint |
| Visual diff | Review in Percy → Approve (design) or Fix (bug) |
| A11y violation | Fix immediately (blocks merge) |
| Slow test | Profile, optimize selectors, check for unnecessary waits |
| Real device only | Add to device matrix, investigate emulator gap |
EOF

# ─────────────────────────────────────────────────────────────────────────────
# 14. .env.example
# ─────────────────────────────────────────────────────────────────────────────
cat > .env.example << 'EOF'
# Copy to .env and fill in (never commit .env)

# Percy Visual Testing
PERCY_TOKEN=your_percy_token_here
PERCY_PROJECT=your-project-name

# BrowserStack Real Device Cloud
BROWSERSTACK_USERNAME=your_username
BROWSERSTACK_ACCESS_KEY=your_access_key

# Chromatic (Storybook)
CHROMATIC_PROJECT_TOKEN=your_chromatic_token

# Maestro Cloud (optional)
MAESTRO_API_KEY=your_maestro_key

# Base URL for tests
BASE_URL=http://localhost:3000
STAGING_URL=https://staging.example.com
PRODUCTION_URL=https://example.com
EOF

# ─────────────────────────────────────────────────────────────────────────────
# 15. Install Instructions
# ─────────────────────────────────────────────────────────────────────────────
cat << 'EOF'

✅ Setup Complete!
==================

Created files:
  📁 tests/shared/selectors.ts          — Shared semantic selectors
  📁 tests/web/playwright.config.ts     — Playwright config (multi-browser, visual, a11y)
  📁 tests/web/flows/login.spec.ts      — Smoke test example
  📁 tests/web/visual/dashboard.visual.spec.ts  — Visual regression example
  📁 tests/web/a11y/dashboard.a11y.spec.ts      — Accessibility test example
  📁 tests/android/build.gradle.kts     — Gradle Managed Devices + BrowserStack
  📁 tests/android/screens/LoginScreen.kt — Espresso + UIAutomator screen object
  📁 tests/android/flows/LoginFlowTest.kt       — Android test flow
  📁 tests/ios/screens/LoginScreen.swift        — XCUITest screen object
  📁 tests/ios/flows/LoginFlowTest.swift        — iOS test flow
  📁 tests/e2e/maestro/login.yaml       — Cross-platform Maestro flow
  📁 tests/e2e/maestro/checkout.yaml    — Cross-platform checkout flow
  📁 .github/workflows/ui-tests.yml     — Complete CI/CD pipeline
  📁 README-TESTING.md                  — Project testing guide
  📁 .env.example                       — Environment variables template

NEXT STEPS:
1. Copy .env.example to .env and fill in your tokens
2. Add secrets to GitHub/GitLab: PERCY_TOKEN, BROWSERSTACK_USERNAME, BROWSERSTACK_ACCESS_KEY, CHROMATIC_TOKEN
3. Install AccessLint GitHub App: https://github.com/apps/accesslint
4. Run initial tests:
   - Web:     npm run test:web:smoke
   - Android: ./gradlew connectedDebugAndroidTest (with emulator running)
   - iOS:     xcodebuild test -scheme MyAppUITests -destination 'platform=iOS Simulator,name=iPhone 15'
5. Push to trigger CI — verify all jobs pass
6. Approve initial visual baselines in Percy dashboard
7. Customize selectors.ts for your app's actual elements
8. Add more test flows following the same patterns

DOCUMENTATION:
- Master strategy: prompts/system/unified-ui-testing-strategy.md
- Skills to invoke: ui-testing-tools-selection, mobile-ui-testing-best-practices, 
  android-automation-testing-frameworks, web-ui-testing-frameworks,
  visual-regression-testing, accessibility-testing, cross-platform-ui-testing-strategy,
  ci-cd-ui-test-integration, skydoves-android-testing-skills-integration

Happy testing! 🎉
EOF