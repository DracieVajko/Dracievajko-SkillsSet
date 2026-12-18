# Attribution and Licensing

This is a personal curated collection of AI-agent resources. It contains
original work, link-only references and bundled third-party skills.
Third-party content keeps its upstream license and is never relabeled as
original.

## Authorship

The machine-readable catalog (`catalog/items.json`) tracks:

<!-- counts:start -->

| What | Count | Where |
|------|------:|-------|
| Catalog records with `authorship: original` | 34 |  |
| Catalog records with `authorship: link-only` | 250 |  |
| Catalog records | 284 | `catalog/items.json` |
| Bundled third-party skills | 101 | `skills/third-party/` - upstream content with provenance |

<!-- counts:end -->

Third-party skills are either link-only catalog records pointing at their
original repositories, or bundled under `skills/third-party/` with their
upstream license texts. The six reverse-engineering skills that were once
bundled locally (including `zhaoxuya520/reverse-skill` and `morluto/rea`) are
now link-only. See `skills/third-party/PROVENANCE.md`.

## Original Skills

All 34 authored skills are MIT (© 2026 DracieVajko). Their current descriptions
and paths are generated from frontmatter in
[`skills/AGENT-NAVIGATION.md`](skills/AGENT-NAVIGATION.md) and
[`docs/CATEGORY_INDEX.md`](docs/CATEGORY_INDEX.md).

| Skill | What it is for | Author | License |
|-------|----------------|--------|---------|
| `agent-operating-rules` | Evidence-first work, consent-gated git, verification | DracieVajko | MIT |
| `agent-skill-security-audit` | Static audit of skills/plugins/MCP | DracieVajko | MIT |
| `beyond-vibe-coding-autonomous-development` | AI-era software development workflow | DracieVajko | MIT |
| `create-individual-calendar-events-from-earnings-dates-list` | Calendar events from an earnings dates list | DracieVajko | MIT |
| `detailed-source-rewrite-guide` | Source into a step-by-step guide | DracieVajko | MIT |
| `ds-note-formatter` | Format content for Synology DS Note / Note Station | DracieVajko | MIT |
| `enable-wake-on-lan-and-auto-shutdown-on-network-loss-for-ras` | Raspberry Pi WoL and auto-shutdown | DracieVajko | MIT |
| `fix-inconclusive-skills` | Fix skills blocked by missing tools | DracieVajko | MIT |
| `focus-my-energy` | Prioritize by cognitive demand and energy | DracieVajko | MIT |
| `frontend-design-resources` | React UI references (React Bits, 21st.dev) | DracieVajko | MIT |
| `generate-findings-report-from-pipeline-logs` | Verify generated files vs logs | DracieVajko | MIT |
| `generate-fresh-ideas` | Remix material into creative angles | DracieVajko | MIT |
| `get-more-perspectives` | Five-advisor decision stress-test | DracieVajko | MIT |
| `github-code-documentation` | READMEs and technical documentation | DracieVajko | MIT |
| `local-llm-optimization` | Local LLM VRAM/KV cache, quantization, offload, prompts | DracieVajko | MIT |
| `low-memory-app-architecture` | Pick a UI stack and cut RAM/startup/CPU/size | DracieVajko | MIT |
| `pc-hardware-tuning` | Audit-first undervolt/overclock/power-limit/fan tuning | DracieVajko | MIT |
| `pen-testing` | Authorized penetration testing | DracieVajko | MIT |
| `prep-for-meetings` | Pre-meeting brief | DracieVajko | MIT |
| `project-security-audit` | Read-only repository security audit | DracieVajko | MIT |
| `system-maintenance-repair` | Windows PC and Android maintenance/repair | DracieVajko | MIT |
| `testing-skills` | Test discipline/compliance skills | DracieVajko | MIT |
| `ui-ux-design-router` | Route a UI/UX task to complementary design skills | DracieVajko | MIT |
| `webapp-security-testing-stack` | Authorized web app security testing stack (offensive + WAF) | DracieVajko | MIT |
| `windows-performance-diagnostics` | Read-only Windows performance evidence workflow | DracieVajko | MIT |
| `write-research-projects` | Deep research and academic writing | DracieVajko | MIT |
| `yfinance-ai` | Yahoo Finance data | DracieVajko | MIT |

## External Skills

The 250 external skills in the catalog are link-only (referenced by URL; no
content copied). The URL lists live in [`catalog/links/`](catalog/links/), and
the full human-readable index is [`docs/CATEGORY_INDEX.md`](docs/CATEGORY_INDEX.md).
The catalog keeps one record per upstream URL; `context-engineering` has two
upstream records because it exists in two repositories.

| Upstream skill | License | Original |
|----------------|---------|----------|
| `using-superpowers` | MIT | [link](https://github.com/obra/superpowers/blob/2ce8aa15d05bd57213e6f746f953aafb7ded7a8b/skills/using-superpowers/SKILL.md) |
| `brainstorming` | MIT | [link](https://github.com/obra/superpowers/blob/2ce8aa15d05bd57213e6f746f953aafb7ded7a8b/skills/brainstorming/SKILL.md) |
| `idea-to-plan` | MIT | [link](https://github.com/composio-community/opencode-skills/blob/5076f6673e5bf8b1f46dc5e934d1e3dd37250e10/skills/idea-to-plan/SKILL.md) |
| `context-engineering` | MIT | [Addy Osmani](https://github.com/addyosmani/agent-skills/blob/aeac41d4d005999432bb7312f7ff06383a91d59d/skills/context-engineering/SKILL.md), [Composio](https://github.com/composio-community/opencode-skills/blob/5076f6673e5bf8b1f46dc5e934d1e3dd37250e10/skills/context-engineering/SKILL.md) |
| `theme-factory` | Apache-2.0 | [link](https://github.com/anthropics/skills/blob/dbd4588f9e1033efb41dad4bef2f7947c8993d44/skills/theme-factory/SKILL.md) |
| `mcp-builder` | Apache-2.0 | [link](https://github.com/anthropics/skills/blob/dbd4588f9e1033efb41dad4bef2f7947c8993d44/skills/mcp-builder/SKILL.md) |
| `skill-creator` | Apache-2.0 | [link](https://github.com/anthropics/skills/blob/dbd4588f9e1033efb41dad4bef2f7947c8993d44/skills/skill-creator/SKILL.md) |
| `code-documenter` | MIT | [link](https://github.com/Jeffallan/claude-skills/blob/02b05028ba6c93f7aed45314b15c0dd5abead9d6/skills/code-documenter/SKILL.md) |
| `fine-tuning-expert` | MIT | [link](https://github.com/Jeffallan/claude-skills/blob/02b05028ba6c93f7aed45314b15c0dd5abead9d6/skills/fine-tuning-expert/SKILL.md) |
| `wordpress-pro` | MIT | [link](https://github.com/Jeffallan/claude-skills/blob/02b05028ba6c93f7aed45314b15c0dd5abead9d6/skills/wordpress-pro/SKILL.md) |
| `frontend-design-systems` | MIT | [link](https://github.com/composio-community/opencode-skills/blob/5076f6673e5bf8b1f46dc5e934d1e3dd37250e10/skills/frontend-design-systems/SKILL.md) |
| `blender-geometry-nodes` | MIT | [link](https://github.com/composio-community/opencode-skills/blob/5076f6673e5bf8b1f46dc5e934d1e3dd37250e10/skills/blender-geometry-nodes/SKILL.md) |
| `blender-hard-surface-modeling` | MIT | [link](https://github.com/composio-community/opencode-skills/blob/5076f6673e5bf8b1f46dc5e934d1e3dd37250e10/skills/blender-hard-surface-modeling/SKILL.md) |
| `blender-python-integration` | MIT | [link](https://github.com/composio-community/opencode-skills/blob/5076f6673e5bf8b1f46dc5e934d1e3dd37250e10/skills/blender-python-integration/SKILL.md) |
| `blender-rigging-animation` | MIT | [link](https://github.com/composio-community/opencode-skills/blob/5076f6673e5bf8b1f46dc5e934d1e3dd37250e10/skills/blender-rigging-animation/SKILL.md) |
| `trader-scanner` | MIT | [link](https://github.com/Jakeschincariol/day-trader-skill/blob/3d0f4ef6986f4984b7c6bd46f7ff4f87744c3abd/trader-scanner/SKILL.md) |
| `trader-news` | MIT | [link](https://github.com/Jakeschincariol/day-trader-skill/blob/3d0f4ef6986f4984b7c6bd46f7ff4f87744c3abd/trader-news/SKILL.md) |
| `trader-entry` | MIT | [link](https://github.com/Jakeschincariol/day-trader-skill/blob/3d0f4ef6986f4984b7c6bd46f7ff4f87744c3abd/trader-entry/SKILL.md) |
| `trader-exit` | MIT | [link](https://github.com/Jakeschincariol/day-trader-skill/blob/3d0f4ef6986f4984b7c6bd46f7ff4f87744c3abd/trader-exit/SKILL.md) |
| `trader-timemachine` | MIT | [link](https://github.com/Jakeschincariol/day-trader-skill/blob/3d0f4ef6986f4984b7c6bd46f7ff4f87744c3abd/trader-timemachine/SKILL.md) |
| `trader-risk` | MIT | [link](https://github.com/Jakeschincariol/day-trader-skill/blob/3d0f4ef6986f4984b7c6bd46f7ff4f87744c3abd/trader-risk/SKILL.md) |
| `trader-budget` | MIT | [link](https://github.com/Jakeschincariol/day-trader-skill/blob/3d0f4ef6986f4984b7c6bd46f7ff4f87744c3abd/trader-budget/SKILL.md) |
| `trader-broker` | MIT | [link](https://github.com/Jakeschincariol/day-trader-skill/blob/3d0f4ef6986f4984b7c6bd46f7ff4f87744c3abd/trader-broker/SKILL.md) |
| `trader-alerts` | MIT | [link](https://github.com/Jakeschincariol/day-trader-skill/blob/3d0f4ef6986f4984b7c6bd46f7ff4f87744c3abd/trader-alerts/SKILL.md) |
| `trader-analyst` | MIT | [link](https://github.com/Jakeschincariol/day-trader-skill/blob/3d0f4ef6986f4984b7c6bd46f7ff4f87744c3abd/trader-analyst/SKILL.md) |
| `trader-pelosi` | MIT | [link](https://github.com/Jakeschincariol/day-trader-skill/blob/3d0f4ef6986f4984b7c6bd46f7ff4f87744c3abd/trader-pelosi/SKILL.md) |

## Link Verification

All 250 external URLs returned HTTP 200 when checked on 2026-11-12, with the
nine text-to-cad and safe-anything links re-checked on 2026-11-23 and the nine
Jeffallan links re-checked after the upstream move to `plugin/skills/` on
2026-12-01.
Verification covers URL availability only. It does not verify upstream
content, license, security or runtime compatibility.

## License Summary

The repository holds three distinct kinds of content. They are never the same
category and never share a license.

| Content | License | Applies To |
|---------|---------|------------|
| Original skills, system prompts, personas, rules, documentation and scripts | MIT (© 2026 DracieVajko) | Material authored by DracieVajko |
| External skills | Upstream licenses | 250 link-only records; referenced by URL, no content copied |
| Bundled third-party skills | Upstream licenses (Apache-2.0/MIT) | Skills under `skills/third-party/`; texts in `skills/third-party/_licenses/` |

The root [MIT license](LICENSE) applies only to original content. No blanket
license is applied to external content. A link does not grant a license or
redistribution permission for the linked file. A bundled copy is a
redistribution, so the upstream copyright notice and license terms travel with
it - see [docs/THIRD-PARTY-LICENSES.md](docs/THIRD-PARTY-LICENSES.md).

## Attribution Statement

> This is a personal curated collection of AI-agent resources. Original work is
> MIT licensed. All third-party skills remain the property of their original
> authors: they are either referenced by URL only or bundled with their upstream
> license and provenance. Provenance and licenses are recorded in
> `skills/third-party/README.md` and `docs/THIRD-PARTY-LICENSES.md`.

---

*Last updated: 2026-12-07*
