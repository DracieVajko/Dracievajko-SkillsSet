# Shared craft skills: motion, visual quality, accessibility, writing, review

These skills apply to both Android and desktop/web. The rules below are the
distilled hard rules; the named skills carry the full procedures.

## Motion

| Rule | Why |
|---|---|
| Animate only transform and opacity for continuous motion | They can stay on the compositor; layout and paint cost frames |
| Enter 200-300 ms, exit 150-200 ms | Exits should feel immediate; enters explain the change |
| Ease-out for enter, ease-in for exit, spring for gestures | The curve should match the physical story |
| Stagger 20-50 ms per item, cap the total | Long staggers feel slow, not choreographed |
| Respect `prefers-reduced-motion` / Android "remove animations" | Accessibility, not a nice-to-have |
| Never animate layout properties in a list or on scroll | Layout thrash and jank |
| Motion must explain a change or give feedback | Decorative motion is noise |
| Interruptible for gestures | A sheet that cannot be caught mid-animation feels broken |

Skills: [`animate`](../../../third-party/animate/SKILL.md), `better-motion`,
`choreograph`, `compose-animations`, `transitions-dev`, `transitions-polish`,
`gestures`, `animation-performance`, `animation-vocabulary`, `improve-animations`,
`review-animations`, `gsap-*`.

## Visual quality

| Rule | Why |
|---|---|
| One spacing scale (4 or 8 px base) | Arbitrary margins read as ragged |
| One type scale, body line-height 1.4-1.6, measure 45-75 characters | Readability and rhythm |
| Contrast >= 4.5:1 for body text, >= 3:1 for large text and UI boundaries | WCAG |
| One radius scale and one shadow scale | Mixed values look accidental |
| Icons share stroke weight and optical size | Mixed icons look borrowed |
| Tabular numbers for tables, counters and prices | Digits must align |
| Align to the same edges; fix optical outliers by eye | Mathematical centering is not optical centering |
| States for hover, focus, pressed, disabled, selected | Missing states feel unfinished |
| Dark mode is designed, not inverted | Inverted shadows and colors break hierarchy |

Skills: [`better-ui`](../../../third-party/better-ui/SKILL.md),
[`better-layout`](../../../third-party/better-layout/SKILL.md),
[`better-typography`](../../../third-party/better-typography/SKILL.md),
[`better-colors`](../../../third-party/better-colors/SKILL.md),
`visual-consistency`, `visual-design-foundations`, `theme-colors`,
`make-interfaces-feel-better`.

## Accessibility (WCAG 2.2 baseline)

- Every interactive element is keyboard reachable and has a visible focus ring.
- Touch targets: 48 dp on Android, at least 24 px on web (44 px recommended).
- Images have alt text or are explicitly decorative; icons have labels.
- Forms have labels, error identification, and instructions before the error.
- Color is never the only carrier of meaning.
- Content works at 200% zoom and with text reflow.
- Motion can be reduced; no content flashes more than three times per second.
- Screen-reader semantics: headings, landmarks, roles, state announcements.
- Contrast meets 4.5:1 / 3:1.

Skills: [`accessibility-compliance`](../../../third-party/accessibility-compliance/SKILL.md),
[`better-accessibility`](../../../third-party/better-accessibility/SKILL.md).

## Writing

- Use verbs and the user's words: "Save changes", not "Submit".
- Errors say what happened, why, and what to do next.
- Empty states explain what will appear and how to start.
- Confirmations name the action and the consequence.
- No jargon, no exclamation marks, no blaming the user.

Skills: [`better-writing`](../../../third-party/better-writing/SKILL.md), `humanizer`.

## Review order

1. Does it work and do the right thing?
2. Is the hierarchy clear (what do I see first)?
3. Layout and grouping.
4. Typography and copy.
5. Color and contrast.
6. All states (empty, loading, error, offline, long content).
7. Accessibility (keyboard, screen reader, zoom, motion).
8. Motion and performance.
9. Platform conventions.

Use `better-interface` for the ranked report, `interface-review` for a design
critique, `explain-interface` when you first need to understand the screen.

## Performance evidence

| Skill | Evidence it gives |
|---|---|
| `compose-performance` | Recomposition counts, stability, skippability |
| `android-profiler` | Perfetto trace, jank, startup, heap, ANR |
| `jetpack-compose-performance` | Compose-specific bottleneck analysis |
| `animation-performance` | Frame timing and main-thread cost |
| `fix-layout-shift` | Recorded CLS events and before/after video |
| `r8-analyzer` | Keep rules and release size |

## Platform differences worth remembering

| Topic | Android | Desktop/web |
|---|---|---|
| Touch target | 48 dp | 24 px minimum, 44 px recommended |
| Default type | Roboto / system, Material scale | System UI font or one brand font |
| Scrolling | Nested scroll + fling | Native scroll, sticky elements |
| Back | System back / predictive back | Browser back, Escape, breadcrumb |
| Window | Config changes (rotate, fold, resize) | Responsive breakpoints |
| Motion API | Compose animations | CSS/WAAPI/GSAP/Motion |
| Performance tool | Perfetto / Android Studio Profiler | DevTools Performance / Lighthouse |
| Deploy | APK/AAB via adb or Play | Browser, installer |
