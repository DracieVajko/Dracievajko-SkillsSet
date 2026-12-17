# Skills

This directory separates what this repository authors from what it
references. Two kinds live here, always clearly labeled:

- `original/` - skills authored and maintained in this repository (**34**)
- `third-party/` - content in two forms: **250** link-only references
  (no content copied) and **100** bundled skills: 91 Android, mobile and UI/UX
  skills from nine upstream projects plus nine research-based UI testing guides
  authored in this repository, with provenance and upstream license texts; see
  [`third-party/README.md`](third-party/README.md).

## Original Skills (authored by DracieVajko)

These are the skills written and versioned in this repository. To use one
without installing, open its `SKILL.md` and follow the body; the **task-to-skill
decision table** for repository-only agents is
[`AGENT-NAVIGATION.md`](AGENT-NAVIGATION.md). To install locally, copy the folder
into your agent's skill directory.

| Skill | Purpose | Path |
|-------|---------|------|
| `agent-operating-rules` | Evidence-first work, consent-gated git, verification | [`SKILL.md`](original/agent-operating-rules/SKILL.md) |
| `agent-skill-security-audit` | Static audit of skills/plugins/MCP for injection, permissions and exfiltration | [`SKILL.md`](original/agent-skill-security-audit/SKILL.md) |
| `beyond-vibe-coding-autonomous-development` | AI-era software development: intent, prompts, 70% problem, review, prototyping | [`SKILL.md`](original/beyond-vibe-coding-autonomous-development/SKILL.md) |
| `book-to-skill` | Convert a book or article into a reusable skill | [`SKILL.md`](original/book-to-skill/SKILL.md) |
| `create-individual-calendar-events-from-earnings-dates-list` | Create individual calendar events from an earnings dates list, one event per ticker with company name and reminder | [`SKILL.md`](original/create-individual-calendar-events-from-earnings-dates-list/SKILL.md) |
| `detailed-source-rewrite-guide` | Rewrite a source into a structured step-by-step guide | [`SKILL.md`](original/detailed-source-rewrite-guide/SKILL.md) |
| `document-editing-general` | Create/read/edit documents in an editor panel | [`SKILL.md`](original/document-editing-general/SKILL.md) |
| `ds-note-formatter` | Format content for Synology DS Note / Note Station | [`SKILL.md`](original/ds-note-formatter/SKILL.md) |
| `enable-wake-on-lan-and-auto-shutdown-on-network-loss-for-ras` | Raspberry Pi Wake-on-LAN and auto-shutdown | [`SKILL.md`](original/enable-wake-on-lan-and-auto-shutdown-on-network-loss-for-ras/SKILL.md) |
| `fix-inconclusive-skills` | Fix skills marked inconclusive due to missing tools | [`SKILL.md`](original/fix-inconclusive-skills/SKILL.md) |
| `focus-my-energy` | Prioritize by cognitive demand and current energy | [`SKILL.md`](original/focus-my-energy/SKILL.md) |
| `frontend-design-resources` | React UI references: React Bits and 21st.dev | [`SKILL.md`](original/frontend-design-resources/SKILL.md) |
| `generate-findings-report-from-pipeline-logs` | Verify generated files against pipeline logs | [`SKILL.md`](original/generate-findings-report-from-pipeline-logs/SKILL.md) |
| `generate-fresh-ideas` | Remix source material into five creative angles | [`SKILL.md`](original/generate-fresh-ideas/SKILL.md) |
| `get-more-perspectives` | Stress-test a decision with five advisor lenses | [`SKILL.md`](original/get-more-perspectives/SKILL.md) |
| `github-code-documentation` | READMEs and technical documentation for scripts/programs | [`SKILL.md`](original/github-code-documentation/SKILL.md) |
| `lenswright` | Android-first local OpenAI-compatible AI server (PC build legacy) | [`SKILL.md`](original/lenswright/SKILL.md) |
| `local-llm-optimization` | Tune or speed up local LLMs (VRAM/KV cache, quantization, GPU offload, prompts) | [`SKILL.md`](original/local-llm-optimization/SKILL.md) |
| `low-memory-app-architecture` | Pick a UI stack and cut app RAM, startup time, CPU or size | [`SKILL.md`](original/low-memory-app-architecture/SKILL.md) |
| `match-my-writing-style` | Draft/reply in the user's authentic voice | [`SKILL.md`](original/match-my-writing-style/SKILL.md) |
| `pc-hardware-tuning` | Audit-first PC undervolt, overclock, power-limit and fan tuning | [`SKILL.md`](original/pc-hardware-tuning/SKILL.md) |
| `pen-testing` | Authorized penetration testing with a written scope | [`SKILL.md`](original/pen-testing/SKILL.md) |
| `prep-for-meetings` | Pre-meeting brief from Calendar/Gmail/Docs/Tasks | [`SKILL.md`](original/prep-for-meetings/SKILL.md) |
| `project-security-audit` | Read-only repository security audit with scanners | [`SKILL.md`](original/project-security-audit/SKILL.md) |
| `repository-hygiene` | Cleanup, temporary files, commit preparation | [`SKILL.md`](original/repository-hygiene/SKILL.md) |
| `system-maintenance-repair` | Clean, repair or troubleshoot a Windows PC or Android phone | [`SKILL.md`](original/system-maintenance-repair/SKILL.md) |
| `testing-skills` | Test discipline/compliance/verification skills | [`SKILL.md`](original/testing-skills/SKILL.md) |
| `ticktick-tasks` | TickTick tasks via MCP | [`SKILL.md`](original/ticktick-tasks/SKILL.md) |
| `ui-ux-design-router` | Pick complementary UI/UX skills for Android, desktop or web | [`SKILL.md`](original/ui-ux-design-router/SKILL.md) |
| `universal-listing-template` | Structured TODO/inventory/table lists | [`SKILL.md`](original/universal-listing-template/SKILL.md) |
| `webapp-security-testing-stack` | Authorized web app security testing stack (offensive + WAF) | [`SKILL.md`](original/webapp-security-testing-stack/SKILL.md) |
| `windows-performance-diagnostics` | Diagnose a slow Windows PC with read-only evidence | [`SKILL.md`](original/windows-performance-diagnostics/SKILL.md) |
| `write-research-projects` | Deep research, academic writing, source verification | [`SKILL.md`](original/write-research-projects/SKILL.md) |
| `yfinance-ai` | Yahoo Finance data (stocks, crypto, forex, ETFs) | [`SKILL.md`](original/yfinance-ai/SKILL.md) |

Install all original skills (OpenCode):

```powershell
# Windows
.\scripts\install-skills.ps1
```

```bash
# Linux / macOS
./scripts/install-skills.sh

# Manual, one skill
cp -r skills/original/repository-hygiene ~/.config/opencode/skills/
```

## Third-Party Skills

250 upstream skills are referenced by URL only, and a gallery of Android and
mobile UI/UX skills is bundled under `third-party/` with their upstream license
texts. Third-party content is never relabeled as original.

- Curated list with purpose and license: [`third-party/README.md`](third-party/README.md)
- Bundled copies, upstream commits and licenses: [`third-party/PROVENANCE.md`](third-party/PROVENANCE.md)
- Complete generated list: [`docs/CATEGORY_INDEX.md`](../docs/CATEGORY_INDEX.md)
- Raw URL lists: [`catalog/links/`](../catalog/links/)
- Safety notes before installing external skills: [`docs/SAFETY-AND-LICENSES.md`](../docs/SAFETY-AND-LICENSES.md)

A link is not a license grant; check the upstream license before reusing
external content.

## Find Skills by Platform

| Platform | How it consumes this collection |
|----------|--------------------------------|
| OpenCode | `scripts/install-skills.ps1` installs into `~/.config/opencode/skills/`; a project can use `.agents/skills/` |
| Cindy | Reads `~/.agents/skills/`; `scripts/sync-skills.ps1` recreates the junctions from the manifest |
| Odysseus | Read `catalog/links/skill-links.txt` and `catalog/links/pinned-links.txt` directly |
| OpenDesign | Install the `opendesign-trial` plugin and use `prompts/system/opendesign-ui-code-audit.md` |

Not tested on Hermes, Claude Code, Claude, OpenAI/GPT, Codex or VS Code -
treat those as unsupported until tested.

The machine-readable catalog for every skill (original and link-only) is
[`catalog/items.json`](../catalog/items.json).
