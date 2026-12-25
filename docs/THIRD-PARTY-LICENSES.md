# Third-Party Licenses and Notices

This repository contains **three different kinds of content**. They are never
interchangeable, and this page records the licensing position of each.

| Content class | Where it lives | Licensing |
|---------------|----------------|-----------|
| **Original content** | `skills/original/`, `prompts/`, `instructions/`, `docs/`, `scripts/`, `catalog/` | MIT, © 2026 DracieVajko - see the root [LICENSE](../LICENSE) |
| **External content referenced by URL** | `catalog/links/*.txt`, `catalog/items.json` (250 `link-only` records) | Upstream licenses apply. No content is copied into this repository. |
| **Third-party content bundled** | `skills/third-party/` (147 skills: 137 from sixteen upstream projects, 9 research-based testing guides and 1 prompt catalog) | Upstream Apache-2.0, MIT or CC-BY-4.0 (`unslop`) for the upstream skills; texts in `skills/third-party/_licenses/`. The 9 research-based guides are covered by the root MIT license. |

Third-party work is always labeled third-party. It is never placed in
`skills/original/`, and its upstream `name` and author fields are left intact.

## Bundled third-party skills

147 skills are bundled under `skills/third-party/`: 137 from sixteen upstream
projects, one prompt catalog, plus nine research-based UI testing guides authored in this
repository (`author: research-based`, no upstream repository).
The upstream repository, pinned commit, license and per-skill mapping for every
upstream copy are recorded in
[`skills/third-party/PROVENANCE.md`](../skills/third-party/PROVENANCE.md).

| Upstream project | License | Skills |
|------------------|---------|--------|
| [android/skills](https://github.com/android/skills) | Apache-2.0 | `adaptive`, `android-cli`, `android-for-cars-parked-apps`, `android-intent-security`, `android-jni-security`, `android-permissions-security`, `android-profiler`, `anr-audit-and-fix`, `appfunctions`, `camerax`, `credential-holder`, `credential-issuer`, `credential-verifier`, `display-glasses-with-jetpack-compose-glimmer`, `edge-to-edge`, `engage-sdk-integration`, `glance-appwidget-updates-and-memory`, `glance-canonical-layouts`, `ink-app-builder`, `ink-custom-brush-builder`, `ios-to-android`, `jetpack-compose-performance`, `leanback-to-compose-tv-migration`, `litert-lm`, `litert-runtime`, `media3-cast-integration`, `migrate-xml-views-to-jetpack-compose`, `ml-kit-genai-prompt-api`, `mlkit-agent-api`, `navigation-3`, `navigation-event`, `phone-number-verification`, `play-billing-library-version-upgrade`, `play-policy-insights`, `projected-hardware`, `r8-analyzer`, `restore-credentials`, `testing-setup`, `verified-email`, `wear-compose-m3`, `wear-widgets`, `agp-9-upgrade` |
| [wshobson/agents](https://github.com/wshobson/agents) | MIT | `accessibility-compliance`, `design-system-patterns`, `interaction-design`, `mobile-android-design`, `mobile-ios-design`, `react-native-design`, `responsive-design`, `visual-design-foundations` |
| [chrisbanes/skills](https://github.com/chrisbanes/skills) | Apache-2.0 | `compose-animations`, `compose-component-design`, `compose-focus-navigation`, `compose-performance`, `compose-state-and-effects`, `compose-ui-testing-patterns` |
| [anhvt52/jetpack-compose-skills](https://github.com/anhvt52/jetpack-compose-skills) | MIT | `modern-jetpack-compose` |
| [saschb2b/skills](https://github.com/saschb2b/skills) | MIT | `android-compose`, `ask-ux`, `theme-colors`, `visual-consistency` |
| [ceorkm/mobile-app-ui-design](https://github.com/ceorkm/mobile-app-ui-design) | MIT (stated in README; no LICENSE file upstream) | `mobile-app-ui-design` |
| [jakubkrehel/skills](https://github.com/jakubkrehel/skills) | MIT | `better-accessibility`, `better-colors`, `better-interface`, `better-layout`, `better-motion`, `better-typography`, `better-ui`, `better-writing`, `break`, `build-design`, `explain-interface`, `interface-review`, `state-machine`, `variant` |
| [emilkowalski/skills](https://github.com/emilkowalski/skills) | MIT | `animate`, `animation-performance`, `animation-vocabulary`, `apple-design`, `choreograph`, `emil-design-eng`, `fix-layout-shift`, `gestures`, `improve-animations`, `mobile-native`, `prototype`, `review-animations` |
| [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | MIT | `brand`, `design`, `ui-ux-pro-max` |
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | MIT | `accessibility-engineering`, `api-and-interface-design`, `browser-testing-with-devtools`, `ci-cd-and-automation`, `code-review-and-quality`, `code-simplification`, `constraint-driven-development`, `context-engineering`, `debugging-and-error-recovery`, `deprecation-and-migration`, `documentation-and-adrs`, `doubt-driven-development`, `frontend-ui-engineering`, `git-workflow-and-versioning`, `idea-refine`, `incremental-implementation`, `interview-me`, `observability-and-instrumentation`, `performance-optimization`, `planning-and-task-breakdown`, `security-and-hardening`, `shipping-and-launch`, `source-driven-development`, `spec-driven-development`, `test-driven-development`, `using-agent-skills` |
| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | MIT | `ponytail`, `ponytail-audit`, `ponytail-debt`, `ponytail-gain`, `ponytail-help`, `ponytail-review`, `ponytail-task-to-pr` |
| [google/elephant-goldfish-model](https://github.com/google/elephant-goldfish-model) | Apache-2.0 | `egm`, `egm-bootstrap`, `egm-brainstorm`, `egm-draft`, `egm-drift-report`, `egm-lite`, `egm-resolve`, `egm-review`, `egm-review-loop` |
| [heydamir/unslop](https://github.com/heydamir/unslop) | CC-BY-4.0 | `unslop` |
| [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify) | Apache-2.0 (parts MIT, see NOTICE) | `graphify` |
| [Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach) | MIT | `agent-reach` |
| [qybaihe/bla](https://github.com/qybaihe/bla) | MIT | `blind-llm-agents` |

### Research-based testing guides

These nine skills are authored in this repository (commit `3d60ebf`) from
public documentation; their frontmatter declares `author: research-based` and
they have no upstream repository or separate license file. They live in
`skills/third-party/` because the original-skill validator only accepts the
repository author there:

`accessibility-testing`, `android-automation-testing-frameworks`,
`ci-cd-ui-test-integration`, `cross-platform-ui-testing-strategy`,
`mobile-ui-testing-best-practices`, `skydoves-android-testing-skills-integration`,
`ui-testing-tools-selection`, `visual-regression-testing`,
`web-ui-testing-frameworks`.

No functional content was changed. The skills are installed as real folders in
`~/.config/opencode/skills/` and mirrored into `~/.agents/skills/` as Windows
directory junctions, so OpenCode, Cindy and Unsloth read the same copies.

## External skills referenced by URL

The 250 link-only records are **not copied** into this repository. They are
recorded in [`catalog/links/`](../catalog/links/) and
[`catalog/items.json`](../catalog/items.json) with `authorship: link-only`, and
their licenses stay with their upstream authors.

Verifying that a URL returns HTTP 200 confirms availability only. It does not
confirm the license, the content, the security posture or the runtime
compatibility of the linked file. Check the upstream project before installing
anything it contains.

## Adding third-party content

1. Confirm the upstream license permits redistribution.
2. Record the copyright holder, upstream commit and full license text in
   `skills/third-party/PROVENANCE.md` and `skills/third-party/_licenses/`.
3. Add the `SKILL.md` path to `APPROVED_THIRD_PARTY_SKILLS` in
   `scripts/test_skills_tooling.py`.
4. Keep the upstream frontmatter and author fields; never claim original
   authorship.
5. Update [ATTRIBUTION.md](../ATTRIBUTION.md) and
   [skills/third-party/README.md](../skills/third-party/README.md).
6. Regenerate the index with `python scripts/update-category-index.py`.

Everything else stays link-only.

---

*Upstream licenses were read from each repository's LICENSE file on 2026-12-07.*
