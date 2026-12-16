---
name: accessibility-testing
description: Complete guide to accessibility testing for web and mobile — WCAG 2.2 compliance, automated tools (axe, AccessLint, Lighthouse), manual testing with screen readers, mobile accessibility (VoiceOver, TalkBack), and CI/CD integration.
author: research-based
version: 1.0.0
tags:
  - accessibility
  - a11y
  - wcag
  - testing
  - screen-reader
  - voiceover
  - talkback
  - axe
  - lighthouse
  - ci-cd
---

# Accessibility Testing

**Accessibility is not optional.** It's a legal requirement (ADA, EAA, WCAG), a usability requirement, and a quality signal. This skill covers automated testing, manual verification, mobile-specific testing, and CI/CD integration for WCAG 2.2 AA compliance.

## The Accessibility Testing Pyramid

```
                    ┌─────────────────────┐
                    │  MANUAL VERIFICATION │  ← Real users, screen readers, keyboard-only
                    │  (Required for AA)   │
                    └──────────┬──────────┘
                               │
                    ┌──────────▼──────────┐
                    │  SEMI-AUTOMATED      │  │ axe DevTools, AccessLint, WAVE, Lighthouse
                    │  (Interactive audit) │
                    └──────────┬──────────┘
                               │
          ┌────────────────────┼────────────────────┐
          ▼                    ▼                    ▼
┌─────────────────┐ ┌─────────────────┐ ┌─────────────────┐
│   UNIT TESTS    │ │  COMPONENT TESTS│ │    E2E TESTS    │
│  (axe-core)     │ │  (Storybook +   │ │  (Playwright +  │
│                 │ │   axe-playwright)│ │   axe)         │
└─────────────────┘ └─────────────────┘ └─────────────────┘
          ▲                    ▲                    ▲
          └────────────────────┴────────────────────┘
                         CI/CD GATE
```

**Rule:** Automated tools catch ~30-50% of issues. Manual testing is required for WCAG AA compliance.

---

## WCAG 2.2 Quick Reference (AA Level)

### Perceivable
- **1.1.1** Non-text content → Alt text for images, icons, charts
- **1.3.1** Info and relationships → Semantic HTML, headings, landmarks
- **1.3.4** Orientation → No forced orientation (unless essential)
- **1.4.3** Contrast (minimum) → 4.5:1 text, 3:1 large text/UI components
- **1.4.4** Resize text → 200% zoom without loss of function
- **1.4.10** Reflow → 320px width without horizontal scroll
- **1.4.11** Non-text contrast → 3:1 for UI components, graphics
- **1.4.12** Text spacing → No loss of content/function at custom spacing

### Operable
- **2.1.1** Keyboard → All functionality keyboard-accessible
- **2.1.2** No keyboard trap → Focus can move away from all components
- **2.4.3** Focus order → Logical, matches visual order
- **2.4.7** Focus visible → Visible focus indicator (3:1 contrast)
- **2.5.1** Pointer gestures → Multi-point/path gestures have single-point alternative
- **2.5.2** Pointer cancellation → Up-event reversal, abort on up
- **2.5.3** Label in name → Accessible name includes visible label
- **2.5.8** Target size (minimum) → 24×24 CSS pixels (AAA: 44×44)

### Understandable
- **3.1.2** Language of parts → `lang` attribute on language changes
- **3.2.1** On focus → No context change on focus alone
- **3.2.2** On input → No context change on input without warning
- **3.3.2** Labels or instructions → Form fields have labels/instructions

### Robust
- **4.1.2** Name, role, value → ARIA for custom components
- **4.1.3** Status messages → Live regions for dynamic updates

---

## Automated Testing Tools

### 1. axe-core (Deque) — Industry Standard
```bash
# CLI
npm install -g @axe-core/cli
axe https://example.com

# Node.js
npm install axe-core
```
```javascript
// Node.js example
const { AxePuppeteer } = require('@axe-core/puppeteer');
const puppeteer = require('puppeteer');

const browser = await puppeteer.launch();
const page = await browser.newPage();
await page.goto('https://example.com');
const results = await new AxePuppeteer(page).analyze();
console.log(results.violations);
await browser.close();
```

### 2. axe-playwright — Playwright Integration
```bash
npm install -D axe-playwright
```
```typescript
// test/a11y.spec.ts
import { test, expect } from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';

test.describe('Accessibility', () => {
  test('homepage has no violations', async ({ page }) => {
    await page.goto('/');
    const results = await new AxeBuilder({ page }).analyze();
    expect(results.violations).toEqual([]);
  });

  test('dashboard with tagged rules', async ({ page }) => {
    await page.goto('/dashboard');
    const results = await new AxeBuilder({ page })
      .withTags(['wcag2aa', 'wcag21aa', 'best-practice'])
      .analyze();
    expect(results.violations).toEqual([]);
  });
});
```

### 3. @axe-core/react — React Component Testing
```bash
npm install -D @axe-core/react react-dom
```
```tsx
// Component test
import { render, screen } from '@testing-library/react';
import { axe } from '@axe-core/react';
import { Button } from './Button';

test('Button accessible', async () => {
  render(<Button>Click me</Button>);
  const results = await axe(screen.getByRole('button'));
  expect(results.violations).toHaveLength(0);
});
```

### 4. Lighthouse CI — Performance + A11y
```bash
npm install -g @lhci/cli
```
```yaml
# lighthouserc.yml
ci:
  collect:
    numberOfRuns: 3
    startServerCommand: npm run start
    url:
      - http://localhost:3000/
      - http://localhost:3000/dashboard
      - http://localhost:3000/login
  assert:
    assertions:
      categories:accessibility: ['error', { minScore: 1.0 }]
      categories:performance: ['warn', { minScore: 0.9 }]
```

### 5. AccessLint — PR Integration
- GitHub App: https://github.com/apps/accesslint
- Comments on PRs with accessibility violations
- Zero config, runs on every PR

### 6. WAVE (WebAIM) — Browser Extension
- Chrome/Firefox extension
- Visual overlay of violations
- Good for quick manual checks

---

## Mobile Accessibility Testing

### iOS — VoiceOver
```bash
# Enable: Settings → Accessibility → VoiceOver → On
# Or: Triple-click side button (if configured)

# Test checklist:
# ☐ Navigate entire app with VoiceOver gestures
# ☐ Every element has meaningful label (accessibilityLabel)
# ☐ Focus order matches visual order
# ☐ Headings (accessibilityTraits = .header)
# ☐ Buttons announce state (selected, disabled)
# ☐ Images have descriptions or decorative=true
# ☐ Custom actions (accessibilityCustomActions)
# ☐ Rotor navigation (headings, links, form controls)
# ☐ Dynamic Type support (adjustsFontsForContentSizeCategory)
# ☐ Reduce Motion respected
```

**SwiftUI Example:**
```swift
Button("Submit") { ... }
    .accessibilityLabel("Submit form")
    .accessibilityHint("Submits your registration")
    .accessibilityAddTraits(.isButton)

Image("logo")
    .accessibilityHidden(true)  // Decorative

Text("Welcome")
    .font(.title)
    .accessibilityAddTraits(.isHeader)
    .dynamicTypeSize(...DynamicTypeSize.allCases)  // Test all sizes
```

### Android — TalkBack
```bash
# Enable: Settings → Accessibility → TalkBack → On
# Or: Volume up + down for 3 seconds

# Test checklist:
# ☐ Navigate entire app with TalkBack gestures
# ☐ Every element has contentDescription
# ☐ Focus order (android:focusable, android:nextFocusDown)
# ☐ Headings (android:accessibilityHeading="true")
# ☐ Live regions (android:accessibilityLiveRegion="polite")
# ☐ Touch targets ≥ 48×48 dp
# ☐ Font scaling (sp units, not dp)
# ☐ Reduce Motion (Settings → Accessibility → Remove animations)
```

**Jetpack Compose Example:**
```kotlin
Button(onClick = { ... }) {
    Text("Submit")
}
    .semantics {
        contentDescription = "Submit form"
        hint = "Submits your registration"
        role = Role.Button
    }

Image(
    painter = painterResource("logo"),
    contentDescription = null,  // Decorative
    contentScale = ContentScale.Fit
)

Text("Welcome", style = MaterialTheme.typography.headlineLarge)
    .semantics { heading() }
```

### Mobile Touch Targets
| Platform | Minimum | Recommended |
|----------|---------|-------------|
| iOS | 44×44 pt | 48×48 pt |
| Android | 48×48 dp | 56×56 dp |
| WCAG 2.2 AA | 24×24 CSS px | 44×44 CSS px |

**Test:** Use Accessibility Inspector (Xcode) / Layout Inspector (Android Studio) to measure.

---

## Manual Testing Checklist

### Keyboard Navigation (Web)
```bash
# 1. Tab through entire page
#    ☐ All interactive elements reachable
#    ☐ Focus visible at all times (3:1 contrast)
#    ☐ Focus order = visual order (left-right, top-bottom)
#    ☐ No keyboard traps (can Tab away from modals, menus)

# 2. Test each component
#    ☐ Buttons: Enter/Space activates
#    ☐ Links: Enter activates
#    ☐ Form fields: Tab enters, arrow keys navigate options
#    ☐ Select: Arrow keys open/navigate, Enter selects
#    ☐ Modal: Tab traps inside, Esc closes, focus returns to trigger
#    ☐ Carousel: Arrow keys navigate, Tab exits
#    ☐ Tooltip: Hover OR focus shows, Esc dismisses

# 3. Skip links
#    ☐ "Skip to main content" link as first focusable element
```

### Screen Reader (Web — NVDA/JAWS/VoiceOver)
```bash
# NVDA (Windows, free): https://www.nvaccess.org/download/
# JAWS (Windows, paid): https://www.freedomscientific.com/products/software/jaws/
# VoiceOver (Mac): Cmd+F5

# Test:
# ☐ Page title announced
# ☐ Headings structure (h1-h6) navigable via rotor
# ☐ Landmarks (main, nav, aside, footer) navigable
# ☐ Form labels announced with inputs
# ☐ Error messages announced (aria-live)
# ☐ Dynamic updates announced (toast, loading)
# ☐ Images: alt text or decorative
# ☐ Tables: headers, captions announced
```

### Color & Contrast
```bash
# Tools:
# - axe DevTools (browser extension)
# - Colour Contrast Analyser (TPGi): https://www.tpgi.com/color-contrast-checker/
# - WebAIM Contrast Checker: https://webaim.org/resources/contrastchecker/

# Test:
# ☐ Text 4.5:1 (3:1 for large text 18pt+/14pt+ bold)
# ☐ UI components 3:1 (borders, icons, focus indicators)
# ☐ Graphics 3:1 (charts, infographics)
# ☐ Both light AND dark mode
# ☐ High contrast mode (Windows) / Increased contrast (macOS)
```

### Zoom & Reflow
```bash
# Test at 200% zoom (Cmd/Ctrl + scroll)
# ☐ No horizontal scroll at 320px width (1.4.10 Reflow)
# ☐ No content clipped or overlapping
# ☐ All functionality works
# ☐ Text spacing customization (bookmarklet: https://www.w3.org/WAI/WCAG21/Techniques/html.html#textspacing)
```

---

## CI/CD Integration

### GitHub Actions — axe-playwright
```yaml
# .github/workflows/accessibility.yml
name: Accessibility
on: [push, pull_request]
jobs:
  a11y:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with: { node-version: '20', cache: 'npm' }
      - run: npm ci
      - run: npx playwright install --with-deps chromium
      - run: npx playwright test test/a11y.spec.ts
        env:
          BASE_URL: https://staging.example.com
```

### GitHub Actions — Lighthouse CI
```yaml
# .github/workflows/lighthouse.yml
name: Lighthouse
on: [push, pull_request]
jobs:
  lighthouse:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with: { node-version: '20', cache: 'npm' }
      - run: npm ci && npm run build
      - run: npm run start &
      - uses: treosh/lighthouse-ci-action@v11
        with:
          urls: |
            https://staging.example.com/
            https://staging.example.com/dashboard
          budgetPath: ./lighthouse-budget.json
          uploadArtifacts: true
```

### AccessLint PR Comments (Zero Config)
1. Install GitHub App: https://github.com/apps/accesslint
2. Runs automatically on every PR
3. Comments with violations linked to source

### Percy + Accessibility (Visual + A11y)
```typescript
// Combined visual + a11y test
test('dashboard - visual and accessible', async ({ page }) => {
  await page.goto('/dashboard');
  await page.waitForLoadState('networkidle');
  
  // Visual
  await percySnapshot(page, 'Dashboard');
  
  // Accessibility
  const results = await new AxeBuilder({ page })
    .withTags(['wcag2aa', 'wcag21aa'])
    .analyze();
  expect(results.violations).toEqual([]);
});
```

---

## Accessibility Testing in Design System

### Storybook + axe-playwright
```typescript
// .storybook/test-runner.ts
import { AxeBuilder } from '@axe-core/playwright';

export async function testA11y(page, storyContext) {
  const results = await new AxeBuilder({ page })
    .withTags(['wcag2aa', 'wcag21aa'])
    .analyze();
  
  if (results.violations.length > 0) {
    console.log(`A11y violations in ${storyContext.id}:`, results.violations);
    throw new Error(`Accessibility violations found: ${results.violations.length}`);
  }
}
```

```bash
# Run in CI
npx test-storybook --ci
```

### Component-Level A11y Tests
```tsx
// Button.a11y.test.tsx
import { render, screen } from '@testing-library/react';
import { axe } from '@axe-core/react';
import { Button } from './Button';

describe('Button accessibility', () => {
  const variants = ['primary', 'secondary', 'ghost', 'danger'] as const;
  const states = [undefined, 'disabled', 'loading'] as const;

  for (const variant of variants) {
    for (const state of states) {
      test(`${variant} ${state ?? 'default'}`, async () => {
        render(
          <Button variant={variant} disabled={state === 'disabled'} loading={state === 'loading'}>
            Click me
          </Button>
        );
        const results = await axe(screen.getByRole('button'));
        expect(results.violations).toHaveLength(0);
      });
    }
  }
});
```

---

## Common Violations & Fixes

| Violation | WCAG | Fix |
|-----------|------|-----|
| Missing alt text | 1.1.1 | `alt="description"` or `alt=""` (decorative) |
| Low contrast | 1.4.3 | Adjust colors to 4.5:1 / 3:1 |
| Missing form label | 1.3.1, 3.3.2 | `<label for="id">` or `aria-label` |
| No focus indicator | 2.4.7 | `:focus-visible { outline: 2px solid; }` |
| Keyboard trap | 2.1.2 | Focus management in modals/menus |
| Missing heading structure | 1.3.1 | Use h1-h6 sequentially |
| Missing lang attribute | 3.1.1 | `<html lang="en">` |
| ARIA role missing | 4.1.2 | `role="button"`, `role="dialog"` |
| Live region missing | 4.1.3 | `aria-live="polite"` for toasts |
| Touch target too small | 2.5.8 | Min 44×44 (24×24 AA) |

---

## Testing with Real Users

Automated + manual ≠ real user testing. Schedule regular sessions:

| Frequency | Method | Participants |
|-----------|--------|--------------|
| Quarterly | Remote moderated | 3-5 users with disabilities |
| Per release | Unmoderated (UserTesting, Fable) | 5-10 users |
| Ongoing | Fable / AccessWorks panel | On-demand |

**Recruit:** Screen reader users, keyboard-only users, low vision, motor impairments, cognitive disabilities.

---

## Accessibility Testing Checklist for Release

- [ ] axe-core passes (0 violations) on all critical pages
- [ ] Lighthouse accessibility score = 100
- [ ] Keyboard navigation works end-to-end
- [ ] Focus visible on all interactive elements
- [ ] Screen reader (NVDA/VoiceOver/TalkBack) reads all content correctly
- [ ] Color contrast passes in light AND dark mode
- [ ] 200% zoom works without horizontal scroll (320px)
- [ ] Touch targets ≥ 48×48 dp (mobile) / 44×44 pt (iOS)
- [ ] Dynamic Type / font scaling works
- [ ] Reduce Motion respected
- [ ] RTL tested for supported locales
- [ ] ARIA labels/roles correct for custom components
- [ ] Live regions for dynamic updates
- [ ] Form validation announced
- [ ] Skip links present
- [ ] AccessLint PR check passes
- [ ] Real user testing scheduled quarterly

---

## References

- WCAG 2.2: https://www.w3.org/TR/WCAG22/
- WCAG 2.2 Quick Reference: https://www.w3.org/WAI/WCAG22/quickref/
- axe-core: https://github.com/dequelabs/axe-core
- axe-playwright: https://github.com/dequelabs/axe-playwright
- Lighthouse CI: https://github.com/GoogleChrome/lighthouse-ci
- AccessLint: https://accesslint.com/
- WAVE: https://wave.webaim.org/
- WebAIM Contrast Checker: https://webaim.org/resources/contrastchecker/
- TPGi Colour Contrast Analyser: https://www.tpgi.com/color-contrast-checker/
- Fable (user testing): https://makeitfable.com/
- Android Accessibility: https://developer.android.com/guide/topics/ui/accessibility
- iOS Accessibility: https://developer.apple.com/accessibility/
- Material Design Accessibility: https://m3.material.io/foundations/accessibility
- Apple HIG Accessibility: https://developer.apple.com/design/human-interface-guidelines/accessibility