# Bundled Third-Party Skill Provenance

This directory bundles 101 skills: 91 Android, mobile and UI/UX skills copied
unchanged from nine upstream repositories (folder names are the upstream skill
names; each upstream's license continues to apply), nine research-based
UI testing guides authored in this repository (`author: research-based`, see
below), and one prompt catalog by Mark Fulton (see the last section). Upstream license texts are in [`_licenses/`](_licenses/).

Collected on 2026-12-07. Upstream repositories are pinned to these commits:

| Upstream repository | Commit | License | Bundled skills |
|---|---|---|---|
| [android/skills](https://github.com/android/skills) | `34c494c3338b336e14c8b7af7f64da7c119a7884` | Apache-2.0 | `adaptive`, `agp-9-upgrade`, `android-cli`, `android-for-cars-parked-apps`, `android-intent-security`, `android-jni-security`, `android-permissions-security`, `android-profiler`, `anr-audit-and-fix`, `appfunctions`, `camerax`, `credential-holder`, `credential-issuer`, `credential-verifier`, `display-glasses-with-jetpack-compose-glimmer`, `edge-to-edge`, `engage-sdk-integration`, `glance-appwidget-updates-and-memory`, `glance-canonical-layouts`, `ink-app-builder`, `ink-custom-brush-builder`, `ios-to-android`, `jetpack-compose-performance`, `leanback-to-compose-tv-migration`, `litert-lm`, `litert-runtime`, `media3-cast-integration`, `migrate-xml-views-to-jetpack-compose`, `mlkit-agent-api`, `ml-kit-genai-prompt-api`, `navigation-3`, `navigation-event`, `phone-number-verification`, `play-billing-library-version-upgrade`, `play-policy-insights`, `projected-hardware`, `r8-analyzer`, `restore-credentials`, `testing-setup`, `verified-email`, `wear-compose-m3`, `wear-widgets` |
| [wshobson/agents](https://github.com/wshobson/agents) | `e66c24f24d475dff3d34cc3042038b4003ced44e` | MIT | `accessibility-compliance`, `design-system-patterns`, `interaction-design`, `mobile-android-design`, `mobile-ios-design`, `react-native-design`, `responsive-design`, `visual-design-foundations` |
| [chrisbanes/skills](https://github.com/chrisbanes/skills) | `f46bcfa47e41d64deccb3ab6636d6ffbb7e69c05` | Apache-2.0 | `compose-animations`, `compose-component-design`, `compose-focus-navigation`, `compose-performance`, `compose-state-and-effects`, `compose-ui-testing-patterns` |
| [anhvt52/jetpack-compose-skills](https://github.com/anhvt52/jetpack-compose-skills) | `6d86fdc95d2b7ffcbd48d4c1c628a1c69f781648` | MIT | `modern-jetpack-compose` |
| [saschb2b/skills](https://github.com/saschb2b/skills) | `403ad2d940bbd8036c7907e45fed4c7d9f9b58be` | MIT | `android-compose`, `ask-ux`, `theme-colors`, `visual-consistency` |
| [ceorkm/mobile-app-ui-design](https://github.com/ceorkm/mobile-app-ui-design) | `0ad61f025fc647417d4b8fb0ca786cb493c5156a` | MIT (stated in README; no LICENSE file upstream) | `mobile-app-ui-design` |
| [jakubkrehel/skills](https://github.com/jakubkrehel/skills) | `0a657eaee0c43cbc6ec32ccb92abe9a946c972a6` | MIT | `better-accessibility`, `better-colors`, `better-interface`, `better-layout`, `better-motion`, `better-typography`, `better-ui`, `better-writing`, `break`, `build-design`, `explain-interface`, `interface-review`, `state-machine`, `variant` |
| [emilkowalski/skills](https://github.com/emilkowalski/skills) | `f2a50de0df80919bea4a498af1c7d2b38bce5ebf` | MIT | `animate`, `animation-performance`, `animation-vocabulary`, `apple-design`, `choreograph`, `emil-design-eng`, `fix-layout-shift`, `gestures`, `improve-animations`, `mobile-native`, `prototype`, `review-animations` |
| [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | `10228aa6ab781b803a3f3fe9e47c19344376d728` | MIT | `brand`, `design`, `ui-ux-pro-max` |

## Research-based testing guides

These nine skills were authored in this repository (commit `3d60ebf`) from
public documentation. Their frontmatter declares `author: research-based`; they
have no upstream repository, commit or separate license file and are covered by
the root MIT license:

`accessibility-testing`, `android-automation-testing-frameworks`,
`ci-cd-ui-test-integration`, `cross-platform-ui-testing-strategy`,
`mobile-ui-testing-best-practices`, `skydoves-android-testing-skills-integration`,
`ui-testing-tools-selection`, `visual-regression-testing`,
`web-ui-testing-frameworks`.

## Install Locations

On this machine each skill is installed as a real folder in
`~/.config/opencode/skills/<name>` and mirrored into `~/.agents/skills/<name>`
as a Windows directory junction, so OpenCode and Cindy both see the same copy.

## Updating

Re-pull the upstream repository, check the new commit, and replace the skill
folder. Keep the upstream `SKILL.md` name and author fields intact; this
collection does not relabel third-party work as original.


## Prompt catalog by Mark Fulton

`ui-effects-prompts` - 39 UI effect prompts ("39 UI Effects Your AI Builder
Won't Add Unless You Ask") by **Mark Fulton** ([Reinventing.AI](https://club.reinventing.ai/)),
shared publicly in a [Canva design](https://www.canva.com/design/DAHduUh3xas/7Z0HegkpBI7vLqDHTWEErA/view).
No license is stated upstream; all rights remain with the author. Stored for
personal reference only, not promoted to `skills/original/`.
