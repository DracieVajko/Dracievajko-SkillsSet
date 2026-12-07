# Desktop and web UI/UX skills

Scope: Windows/desktop, web, and cross-platform UI. Availability changes with
the runtime - verify the skill list.

## Process, direction and taste

| Skill | What it gives you | Use when |
|---|---|---|
| `ask-ux` | Forces UX questions before any UI work: user, job, flow, constraints | The request is vague or is a redesign |
| `design-taste-frontend` | Infers a design direction from the brief; anti-templated output; audit-first redesigns | Starting a landing page, portfolio or redesign |
| `avoid-ai-design` | Detects and removes generic "AI slop" patterns | The UI looks templated or generated |
| `frontend-design` | Distinctive visual design: direction, typography, intentional choices | You need a visual point of view |
| `frontend-design-systems` | Production frontend with React, Tailwind and shadcn/ui: spacing, alignment, readability | Building a real React UI |
| `frontend-design-resources` | React Bits animated components; 21st.dev shadcn/Tailwind components and themes | You need ready-made React pieces |
| `build-design` | Builds UI from a Figma file or design image using existing tokens/components | You have a design to match |
| `design` | Brand identity, tokens, UI styling, logos, presentations, banners, icons | You need a whole visual identity |
| `ui-ux-pro-max` | Searchable styles, palettes, font pairings, UX rules, chart types, stacks | You need concrete design options |
| `impeccable` | Full design/redesign/critique/audit/polish pass for interfaces | You want a senior design pass |
| `emil-design-eng` | Design-engineering philosophy: press/hover, popover origin, tooltip timing, transitions, drag details | Polishing one component |
| `make-interfaces-feel-better` | Exact details: radius, shadows, optical alignment, icon stroke, tabular numbers, motion restraint | The UI "feels off" |
| `design-catalogue` | Catalogue navigator that routes to the right design skill | You do not know which design skill to load |

## Layout, typography, color and systems

| Skill | What it gives you | Use when |
|---|---|---|
| `better-layout` | Grouping, alignment, reading order, responsive structure, RTL/translation room | The layout is messy or must adapt |
| `better-typography` | Type scale, spacing, features, wrapping, truncation, punctuation | Text rendering and hierarchy |
| `better-colors` | Palette generation, semantic tokens, format conversion, contrast | Choosing or checking color |
| `better-ui` | Surface polish: radius, optical alignment, shadows, icon states | Components look slightly off |
| `visual-consistency` | Detects uneven card heights, misaligned sections, ragged icons, off-scale spacing, table/number alignment | A page looks ragged |
| `visual-design-foundations` | Typography, color theory, spacing systems, iconography principles | Establishing fundamentals or a style guide |
| `theme-colors` | Refactors UI to theme tokens; replaces hex/rgba/hsl literals | Hardcoded colors are scattered |
| `applying-themes` | Applies a consistent color and type theme to decks, reports, dashboards, docs | The artifact needs one theme |
| `design-system-patterns` | Design tokens, theming, component architecture | Building a design system |
| `brand` | Brand voice, identity, messaging, assets, consistency | Branded content or a style guide |
| `ui-styling` | shadcn/ui, Tailwind, canvas designs, dark mode, accessible components | Styling with Tailwind/shadcn |
| `responsive-design` | Container queries, fluid type, CSS Grid, mobile-first breakpoints | Layouts that must adapt |

## Interaction, motion and animation

| Skill | What it gives you | Use when |
|---|---|---|
| `interaction-design` | Microinteractions, transitions, feedback, loading states, delight | Designing how something reacts |
| `gestures` | Drag, swipe, fling, sheets that track the finger and stay interruptible | Touch/gesture interactions |
| `animate` | The full decision process for building an animation from scratch | You need to build motion |
| `better-motion` | Exact durations, easing, scale/distance and recipes | You want precise motion values |
| `choreograph` | Stagger, sequence, overlap, hero entrances, multi-step flows | Several elements move together |
| `transitions-dev` | Production CSS transitions for dozens of UI patterns | Adding transitions to a web app |
| `transitions-polish` | Tunes existing motion against a motion-token scale | Motion exists but feels wrong |
| `gsap-core` | GSAP tweens, easing, stagger, matchMedia, reduced motion | The project uses GSAP |
| `gsap-timeline` | Timelines, position parameter, sequencing | Complex sequences in GSAP |
| `gsap-scrolltrigger` | Scroll-linked animation, pinning, scrub, triggers | Scroll animations |
| `gsap-react` | `useGSAP`, refs, context, cleanup in React | GSAP in React |
| `gsap-plugins` | Flip, Draggable, SplitText, ScrollTo/Smoother, SVG, CustomEase | A GSAP plugin is needed |
| `gsap-performance` | Transform-first, batching, will-change, layout thrashing | GSAP drops frames |
| `animation-performance` | Composite-only props, main-thread cost, GPU layers, jank causes | An animation stutters |
| `animation-vocabulary` | Turns a vague motion description into its exact term | Naming an effect |
| `improve-animations` | Surveys a codebase's motion and writes a prioritized audit + plans | Whole-app motion review |
| `review-animations` | Reviews one animation/implementation | You want a critique of one motion |
| `fix-layout-shift` | Finds and fixes CLS: fonts, images, data, post-interaction shifts | Content jumps on load or interaction |

## Accessibility, writing and review

| Skill | What it gives you | Use when |
|---|---|---|
| `accessibility-compliance` | WCAG 2.2, mobile accessibility, ARIA, assistive technology, inclusive design | A full accessibility audit |
| `better-accessibility` | Keyboard, focus, ARIA, names, forms, announcements, motion, zoom | Fixing accessibility in a component |
| `better-writing` | UI copy: labels, errors, empty states, confirmations, voice | Writing interface text |
| `humanizer` | Rewrites AI-sounding prose to be natural | Copy reads like a model wrote it |
| `better-interface` | One ranked review across accessibility, layout, writing, typography, color, polish, motion | You want a prioritized report |
| `interface-review` | Structured critique of an interface | A second opinion on a design |
| `explain-interface` | Explains what an interface does and how it is structured | You need to understand before changing it |
| `web-artifacts-builder` | Multi-component HTML artifacts with React, Tailwind, shadcn | Building a rich artifact |
| `prototype` | Quick interactive prototype | You need something clickable fast |

## Cross-platform and mobile

| Skill | What it gives you | Use when |
|---|---|---|
| `mobile-native` | Making a web app feel native on a phone: hover states, tap highlight, 100vh, input zoom, notch, pull-to-refresh, carousels | A web app is used on a phone |
| `react-native-design` | React Native styling, navigation, Reanimated | React Native app |
| `mobile-ios-design` | iOS Human Interface Guidelines and SwiftUI patterns | iOS app |
| `apple-design` | Apple's approach translated to the web: gesture UI, springs, materials, typography, reduced motion | You want Apple-style interaction on the web |

## Suggested stacks

- Landing page: `design-taste-frontend` + `better-typography` + `animate`.
- React product UI: `frontend-design-systems` + `ui-styling` + `accessibility-compliance`.
- Polish pass: `impeccable` + `make-interfaces-feel-better` + `fix-layout-shift`.
- Dashboard: `ui-ux-pro-max` + `better-layout` + `better-colors`.
- Mobile web: `mobile-native` + `responsive-design` + `gestures`.
- Heavy motion site: `choreograph` + `gsap-timeline` + `animation-performance`.
