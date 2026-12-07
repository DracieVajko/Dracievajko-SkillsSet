# Android UI/UX skills

All names below were available in this collection or the current runtime on
2026-12-07. Re-check the runtime skill list - it changes.

## Foundations and platform

| Skill | What it gives you | Use when |
|---|---|---|
| `modern-jetpack-compose` | Current Compose best practice: state, effects, recomposition, navigation, Material 3, accessibility, performance | Any Android Compose work |
| `android-compose` | Broad Compose reference: fundamentals, theming, architecture, data, testing, build | You need API-level detail |
| `mobile-android-design` | Material Design 3 and Compose UI patterns | Designing an Android screen |
| `mobile-app-ui-design` | Generic mobile UI/UX: screens, flows, components, onboarding, navigation | The platform is not decided yet |
| `ui-ux-pro-max` | Searchable design intelligence: styles, palettes, font pairings, UX rules, chart types, stacks | You need concrete design options |
| `adaptive` | Phones, tablets, foldables, laptops, desktop, TV, Auto, XR: window sizes, pointers, keyboard, state across config changes, multi-pane | Any layout that must resize |
| `edge-to-edge` | Inset handling, IME, system bars, obscured controls | Android 15+/edge-to-edge migration |
| `navigation-3` | Navigation 3: back stacks, scenes, deep links, dialogs, Hilt/ViewModel interop | New navigation or migration |
| `navigation-event` | Predictive back, `NavigationBackHandler`, dispatcher scoping | Back gesture behavior |
| `migrate-xml-views-to-jetpack-compose` | Step-by-step XML View to Compose migration | Legacy screens |
| `android-cli` | Create, build, install, run, profile, inspect APKs and AVDs | Actually deploying the app |

## Compose craft

| Skill | What it gives you | Use when |
|---|---|---|
| `compose-component-design` | Reusable component APIs: modifier parameter, root layout, slots, content params, boolean flags | Designing a component API |
| `compose-state-and-effects` | State ownership, hoisting, LaunchedEffect/DisposableEffect, flows, navigation, analytics, focus | Wiring state and side effects |
| `compose-animations` | AnimatedVisibility, animate*AsState, transitions, AnimatedContent vs Crossfade | Animating Compose |
| `compose-focus-navigation` | TV, keyboard, desktop, accessibility focus, D-pad, FocusRequester, key events | Focus and keyboard work |
| `compose-performance` | Recomposition cost, stability, skippability, frame-rate state reads, back-writing | Something janks or recomposes too much |
| `jetpack-compose-performance` | Performance diagnosis and optimization of Compose code | A second performance perspective |
| `compose-ui-testing-patterns` | Semantics assertions, screenshot tests, previews, fakes, focus/hover/pressed states | Testing Compose UI |
| `android-profiler` | System/CPU/heap traces, Perfetto, jank, ANR, startup, battery | Measuring before optimizing |
| `anr-audit-and-fix` | ANR risk audit and stack-dump triage | The app freezes or ANRs |
| `r8-analyzer` | R8/ProGuard keep-rule analysis and size reduction | Release size and shrinking |
| `testing-setup` | Testing strategy and harnesses (unit, UI, screenshot, E2E) | Setting up tests |

## Form factors

| Skill | What it gives you | Use when |
|---|---|---|
| `wear-compose-m3` | Wear Compose Material 3: AppScaffold, ScreenScaffold, TransformingLazyColumn, ambient mode | Wear OS |
| `wear-widgets` | Glance Wear widgets and Remote Compose | Wear widget |
| `glance-canonical-layouts` | Standard widget layouts: checklist, image grid, snap scrolling, toolbar | Home-screen widget |
| `glance-appwidget-updates-and-memory` | Widget state updates, background sync, bitmap memory limits | Widget is stale or heavy |
| `leanback-to-compose-tv-migration` | Leanback/Views to Compose for TV | TV app migration |
| `display-glasses-with-jetpack-compose-glimmer` | Projected Android XR apps for display glasses | Glasses UI |
| `projected-hardware` | Camera/microphone/permissions/connection lifecycle on projected devices | Hardware access on glasses |

## Ink and drawing

| Skill | What it gives you | Use when |
|---|---|---|
| `ink-app-builder` | Jetpack Ink drawing surfaces, wet/dry strokes, eraser, undo, Room persistence | Inking in an app |
| `ink-custom-brush-builder` | Custom BrushFamily, tips, behavior graphs, textures | Custom brushes |

## Accessibility and quality

| Skill | What it gives you | Use when |
|---|---|---|
| `accessibility-compliance` | WCAG 2.2, mobile accessibility, inclusive design, assistive technology | Accessibility audit or implementation |
| `better-accessibility` | Keyboard, focus, ARIA, names, forms, announcements, motion, zoom | Fixing accessibility in a UI |
| `play-policy-insights` | Play policy compliance audit | Before release |
| `engage-sdk-integration` | Play Engage SDK surfaces | Integrating with the Play surfaces |

## Suggested minimum stacks

- New Android app: `modern-jetpack-compose` + `mobile-android-design` +
  `compose-component-design`.
- Tablet support: `adaptive` + `mobile-android-design` + `edge-to-edge`.
- Jank: `compose-performance` + `android-profiler`.
- Widget: `glance-canonical-layouts` + `glance-appwidget-updates-and-memory`.
- Wear: `wear-compose-m3` + `wear-widgets`.
