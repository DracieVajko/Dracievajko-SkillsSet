---
name: frontend-design-resources
description: "React UI references: animated components/backgrounds from React Bits; 12k+ shadcn/Tailwind components, templates and themes from 21st.dev."
version: 1.1.0
author: DracieVajko
tags: [react, ui, components, design, tailwind, shadcn, websites, resources]
category: design
source_repository: https://github.com/DracieVajko/Dracievajko-SkillsSet
source_file: skills/original/frontend-design-resources/SKILL.md
license: MIT
local_modifications: original
verification_status: verified
authorship: original
---

# Frontend Design Resources

Two curated reference sites for React UI work. Use them to avoid generic AI
output: React Bits for animated/interactive pieces, 21st.dev for shadcn/Tailwind
components, templates and themes. Lookup aid, not a dependency.

## When to use

React component/page/hero/pricing/background/animation/micro-interaction/visual
polish; generic UI needing a designed starting point; React, Tailwind, shadcn/ui,
Next.js, Vite, Remix or Astro; explicit `reactbits.dev`/`21st.dev`. Not for
backend, non-React or pure logic tasks.

## React Bits (https://reactbits.dev/)

Animated React components/backgrounds as source you own. JS/TS, CSS or Tailwind.
Categories: Text Animations, Animations, Components, Backgrounds, Micro
Interactions. Best for hero text, backgrounds, hover effects, loading/transition,
decorative motion.
Use: browse category → read source → copy or CLI install → adapt tokens → respect
`prefers-reduced-motion` and a11y.
Source: https://github.com/DavidHDev/react-bits · install:
https://reactbits.dev/get-started/installation

## 21st.dev (https://21st.dev/)

Community catalog of 12,000+ React + Tailwind + shadcn/ui components, templates
and themes. Copy-in source, no runtime dependency.
Browse: `/community/components`, `/community/templates`, `/community/themes`,
`/community/libraries`. Best for heroes, pricing, testimonials, forms, dialogs,
marketing blocks, page templates, themes, shaders.
Use: search → preview/read source → shadcn CLI install or "Copy prompt" into the
agent → adapt tokens → verify a11y/responsive/reduced-motion.
Agent docs: https://21st.dev/llms.txt, `/mcp.md`, `/ai.md`,
`/.well-known/skills/index.json`, `/auth.md`, `/openapi.json`.
CLI init: `npx @21st-dev/cli@latest init --client <cursor|claude|codex|vscode|devin>`.
Pricing: browsing free; 2 free copies/day; unlimited/premium require membership;
21st AI is paid.

## Selection

| Need | Prefer |
|---|---|
| Animated text/backgrounds/micro-interactions | React Bits |
| Static UI blocks (hero, pricing, testimonials, forms) | 21st.dev |
| Full page template/starter | 21st templates |
| Theme/color system | 21st themes |
| shadcn-compatible primitive | 21st (shadcn format) |

## Rules

- Adapt tokens; never copy verbatim without fitting the project.
- No runtime dependency on either site; both ship source you own.
- Verify license/terms before redistributing (21st has free/paid tiers, per-author
  terms).
- Check a11y, keyboard, focus, contrast, `prefers-reduced-motion`.
- Prefer existing components/tokens; do not invent component APIs.

## Verify

Component renders and matches theme; build/lint/tests pass; responsive and
reduced-motion checked.

## Related

`frontend-design` (direction), `ui-styling` (shadcn/Tailwind patterns),
`avoid-ai-design` (remove AI tells), `make-interfaces-feel-better` (polish).