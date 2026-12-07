---
name: ui-ux-design-router
description: "Use when starting any UI/UX task on Android, desktop or web to pick the right design, motion, accessibility and review skills instead of stacking overlapping ones."
version: 1.0.0
author: DracieVajko
authorship: original
tags: [ui, ux, design, android, desktop, web, motion, accessibility, router]
category: design
---

# UI/UX Design Router

This collection has dozens of overlapping UI/UX skills. Load this router first,
then pick a small complementary set - usually three - instead of everything.

## When to Use

- any "design / build / review / polish / fix a screen, component, app or flow"
- choosing between similar skills (`better-interface` vs `impeccable` vs
  `interface-review`, `animate` vs `better-motion` vs `transitions-dev`, ...)
- deciding whether a task is Android, desktop/web or cross-platform
- NOT for: backend-only work, documents, or data pipelines.

## How to Stack (max 3)

1. **Process** - what to do first: `ask-ux`, `brainstorming`, `build-design`,
   `design-taste-frontend`, `frontend-design`.
2. **Platform** - how the platform works: an Android reference, a desktop/web
   reference, or a framework skill.
3. **Craft or review** - the detail: motion, typography, color, accessibility,
   performance, or a review pass.

One skill per layer. Add a second craft skill only when it covers a different
axis (for example typography + motion, not two typography skills).

## Quick Decision

| Task | Load |
|---|---|
| New Android screen or app | `modern-jetpack-compose` + `mobile-android-design` + one of `compose-component-design` / `compose-state-and-effects` |
| Android tablet / foldable / TV / Wear / glasses | `adaptive` or `wear-compose-m3` / `wear-widgets` / `glance-canonical-layouts` / `display-glasses-with-jetpack-compose-glimmer` + the base Android pair |
| Android animation | `compose-animations` (+ `compose-performance` if it janks) |
| Android widget | `glance-canonical-layouts` + `glance-appwidget-updates-and-memory` |
| New desktop/web UI | `frontend-design` or `design-taste-frontend` + `frontend-design-systems` + one craft skill |
| Make a web UI feel good | `make-interfaces-feel-better` or `emil-design-eng` + `animate` / `better-motion` |
| Review an existing interface | `impeccable` or `better-interface` + `interface-review` + `accessibility-compliance` |
| Choose colors / type / layout | `better-colors` / `better-typography` / `better-layout` (one or two, not all) |
| Tablet / responsive layout | `adaptive` (Android) or `responsive-design` (web) |
| Figma or design image to code | `build-design` |
| Design system | `design-system-patterns` + `theme-colors` |
| Native mobile cross-platform | `mobile-native` + `react-native-design` / `mobile-ios-design` / `apple-design` |

## Rules (distilled from the skills below)

- **Ask before styling.** If the request is vague ("make it nicer"), clarify the
  user, the job and the constraints before touching pixels.
- **Platform defaults first.** Material 3 (Expressive) on Android, native
  controls on desktop, then customize.
- **One design system.** Tokens for color, spacing, radius, type - no ad-hoc hex
  values or arbitrary pixel numbers.
- **Accessibility is not optional.** WCAG 2.2: contrast, focus visibility,
  keyboard operation, 48dp touch targets on Android, labels, reduced motion,
  zoom, screen-reader semantics.
- **Motion with restraint.** Animate only when it explains a change; prefer
  transform/opacity; exits shorter than enters; respect reduced motion; never
  animate layout properties for decoration.
- **Measure, do not guess.** Contrast ratios, frame times, startup, memory,
  tap-target sizes - numbers, not vibes.
- **States are part of the design.** Empty, loading, error, offline, long text,
  dark mode, landscape, small screen, one hand.
- **Real device, real browser.** Emulator is a hint; a phone and a browser at
  320-1440 px are evidence.
- **No AI slop.** No purple gradient hero, generic stock cards, random glass, or
  three identical feature cards unless the content actually demands it.

## Overlap Resolution

| Pair | Use the first when | Use the second when |
|---|---|---|
| `better-interface` / `impeccable` | You want a ranked multi-axis review | You want a full design taste/polish pass |
| `interface-review` / `explain-interface` | The interface exists and needs critique | You need to understand what it does first |
| `animate` / `better-motion` | You are writing the implementation | You want exact values and recipes |
| `animate` / `compose-animations` | Web / React / vanilla | Android Jetpack Compose |
| `transitions-dev` / `transitions-polish` | You are adding new transitions | You are tuning existing motion |
| `gsap-*` / `animate` | The project already uses GSAP | A CSS/WAAPI/Motion approach fits |
| `theme-colors` / `better-colors` | Refactoring UI code to theme tokens | Building or checking a palette |
| `accessibility-compliance` / `better-accessibility` | A full WCAG audit | Keyboard/focus/ARIA fixes during UI work |
| `mobile-android-design` / `mobile-app-ui-design` | You are building Android | You are designing generic mobile UI/UX |
| `android-compose` / `modern-jetpack-compose` | You need the installed-API reference | You need current best practice and patterns |
| `ui-ux-pro-max` / `design` | You want searchable design data and patterns | You want brand/tokens/logo/presentation deliverables |
| `frontend-design` / `design-taste-frontend` | General visual direction | You want an anti-templated taste audit |

## References

- `references/android-ui-skills.md` - Android, Compose, Wear, TV, widgets, glasses
- `references/desktop-web-ui-skills.md` - desktop, web, cross-platform, design systems
- `references/shared-craft-skills.md` - motion, visual craft, accessibility, writing, review

Linked skill names are bundled in this repository; unlinked names are available
only if installed in your runtime. Verify with the runtime skill list.

## Verification

After any UI work: render it, exercise empty/loading/error states, resize from
small phone to desktop, switch dark mode, tab through with a keyboard, check
contrast, enable reduced motion, and run the platform's UI test or screenshot
check when the project has one.

## Version History

| Version | Date | Changes |
|---------|------|---------|
| 1.0.0 | 2026-12-07 | Initial release |
