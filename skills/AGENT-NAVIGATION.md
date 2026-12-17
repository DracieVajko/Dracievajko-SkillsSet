# Agent Navigation — Skills Without Installation

This file is the entry point for any agent that has **only repository access**
(no skill installer, no MCP server, no global skill directory — for example
ChatGPT given this repository as files). You do not need to install a skill:
open its `SKILL.md`, read the `description` in the frontmatter, then read and
follow the body. The body is the operating procedure, not marketing text.

## How to use a skill directly from this repository

1. Read the table below and pick the skill by its **description** (the same
   text is in each `SKILL.md` frontmatter).
2. Open `skills/original/<name>/SKILL.md`. Read **When to Use**, **Prerequisites**,
   and the workflow/procedure section before acting.
3. If a prerequisite is unavailable (for example an MCP server or a local app),
   say so explicitly instead of pretending the skill is installed.
4. Third-party skills are **links only**. To use one, fetch the raw URL from
   `docs/CATEGORY_INDEX.md` and follow that document; do not claim it is
   installed and do not copy third-party bodies into this repository.
5. System prompts and rule modules are in `prompts/system/` and
   `instructions/modules/` — read them the same way when the task matches.

## Pick a skill by task

| Need | Skill |
|------|-------|
| Work in a user project: evidence, consent-gated git, verification | [`agent-operating-rules`](original/agent-operating-rules/SKILL.md) |
| Audit a skill/plugin/MCP for injection, permissions, exfiltration | [`agent-skill-security-audit`](original/agent-skill-security-audit/SKILL.md) |
| Build software AI-era style: intent, prompting, 70% problem, review | [`beyond-vibe-coding-autonomous-development`](original/beyond-vibe-coding-autonomous-development/SKILL.md) |
| Turn a book/article into a reusable skill | [`book-to-skill`](original/book-to-skill/SKILL.md) |
| Rewrite a source into a step-by-step guide | [`detailed-source-rewrite-guide`](original/detailed-source-rewrite-guide/SKILL.md) |
| Create/read/edit a document in an editor panel | [`document-editing-general`](original/document-editing-general/SKILL.md) |
| Raspberry Pi Wake-on-LAN / auto-shutdown | [`enable-wake-on-lan-and-auto-shutdown-on-network-loss-for-ras`](original/enable-wake-on-lan-and-auto-shutdown-on-network-loss-for-ras/SKILL.md) |
| Fix a skill marked inconclusive due to missing tools | [`fix-inconclusive-skills`](original/fix-inconclusive-skills/SKILL.md) |
| Prioritize by cognitive demand / energy level | [`focus-my-energy`](original/focus-my-energy/SKILL.md) |
| React UI: React Bits animations, 21st.dev components/themes | [`frontend-design-resources`](original/frontend-design-resources/SKILL.md) |
| Verify generated files against pipeline logs | [`generate-findings-report-from-pipeline-logs`](original/generate-findings-report-from-pipeline-logs/SKILL.md) |
| Remix source material into creative angles | [`generate-fresh-ideas`](original/generate-fresh-ideas/SKILL.md) |
| Stress-test a decision with five advisor lenses | [`get-more-perspectives`](original/get-more-perspectives/SKILL.md) |
| Write a README or detailed technical documentation | [`github-code-documentation`](original/github-code-documentation/SKILL.md) |
| Create individual calendar events from an earnings dates list | [`create-individual-calendar-events-from-earnings-dates-list`](original/create-individual-calendar-events-from-earnings-dates-list/SKILL.md) |
| Operate the Android-first Lenswright AI server (images, OCR, VLM, audio) | [`lenswright`](original/lenswright/SKILL.md) |
| Tune or speed up a local LLM (VRAM, quant, offload, prompts) | [`local-llm-optimization`](original/local-llm-optimization/SKILL.md) |
| Choose a UI stack / cut app RAM, startup, CPU or size | [`low-memory-app-architecture`](original/low-memory-app-architecture/SKILL.md) |
| Draft/reply in the user’s voice | [`match-my-writing-style`](original/match-my-writing-style/SKILL.md) |
| Undervolt / overclock / tune PC thermals and power safely | [`pc-hardware-tuning`](original/pc-hardware-tuning/SKILL.md) |
| Authorized penetration test with written approval | [`pen-testing`](original/pen-testing/SKILL.md) |
| Pre-meeting brief from Calendar/Gmail/Docs/Tasks | [`prep-for-meetings`](original/prep-for-meetings/SKILL.md) |
| Audit a repository with scanners and manual reasoning | [`project-security-audit`](original/project-security-audit/SKILL.md) |
| Clean a repository, prepare a commit | [`repository-hygiene`](original/repository-hygiene/SKILL.md) |
| Clean/repair a PC or phone: storage, DISM/SFC, BSOD, Android debloat | [`system-maintenance-repair`](original/system-maintenance-repair/SKILL.md) |
| Format content for Synology DS Note / Note Station | [`ds-note-formatter`](original/ds-note-formatter/SKILL.md) |
| Test a discipline/compliance/verification skill | [`testing-skills`](original/testing-skills/SKILL.md) |
| Manage TickTick tasks via MCP | [`ticktick-tasks`](original/ticktick-tasks/SKILL.md) |
| Generate a structured TODO/inventory/table list | [`universal-listing-template`](original/universal-listing-template/SKILL.md) |
| Pick the right UI/UX skill for Android, desktop or web | [`ui-ux-design-router`](original/ui-ux-design-router/SKILL.md) |
| Deep research, academic writing, source verification | [`write-research-projects`](original/write-research-projects/SKILL.md) |
| Diagnose a slow Windows PC with read-only evidence | [`windows-performance-diagnostics`](original/windows-performance-diagnostics/SKILL.md) |
| Authorized web app security testing stack (offensive + WAF) | [`webapp-security-testing-stack`](original/webapp-security-testing-stack/SKILL.md) |
| Yahoo Finance data: stocks, crypto, forex, commodities, ETFs | [`yfinance-ai`](original/yfinance-ai/SKILL.md) |

## All authored skills (descriptions from frontmatter)

| Skill | Category | Description (frontmatter `description`) | Path |
|-------|----------|------------------------------------------|------|
| `agent-operating-rules` | `custom` | Project operating rules: evidence-first work, root-cause fixes, consent-gated git, coverage checklists, test discipline. | [`SKILL.md`](original/agent-operating-rules/SKILL.md) |
| `agent-skill-security-audit` | `security` | Audit AI skills/plugins/MCP for prompt injection, perms, exfil, supply-chain. Static only. | [`SKILL.md`](original/agent-skill-security-audit/SKILL.md) |
| `beyond-vibe-coding-autonomous-development` | `development` | AI-era software development: intent-driven workflows, prompting, the 70% problem, review/refinement, prototyping, autonomous agents, production readiness. | [`SKILL.md`](original/beyond-vibe-coding-autonomous-development/SKILL.md) |
| `book-to-skill` | `knowledge` | Convert a book or article into a reusable skill using AI and web data. | [`SKILL.md`](original/book-to-skill/SKILL.md) |
| `create-individual-calendar-events-from-earnings-dates-list` | `productivity` | Create individual calendar events from an earnings dates list, one event per ticker with company name and reminder. | [`SKILL.md`](original/create-individual-calendar-events-from-earnings-dates-list/SKILL.md) |
| `detailed-source-rewrite-guide` | `documents` | Rewrite a source document (e.g., article, research paper) into a structured, step-by-step guide using AI. | [`SKILL.md`](original/detailed-source-rewrite-guide/SKILL.md) |
| `document-editing-general` | `development` | General-purpose skill for creating, reading, editing and managing documents (markdown, text, code, etc.) in an editor panel. | [`SKILL.md`](original/document-editing-general/SKILL.md) |
| `ds-note-formatter` | `productivity` | Format content for Synology DS Note / Note Station so it pastes cleanly and preserves structure, readability and checklist usability. | [`SKILL.md`](original/ds-note-formatter/SKILL.md) |
| `enable-wake-on-lan-and-auto-shutdown-on-network-loss-for-ras` | `engineering-3d` | Enable Wake-on-LAN and auto-shutdown on network loss for Raspberry Pi. | [`SKILL.md`](original/enable-wake-on-lan-and-auto-shutdown-on-network-loss-for-ras/SKILL.md) |
| `fix-inconclusive-skills` | `development` | Identify and fix skills marked as inconclusive due to missing tools or other issues. | [`SKILL.md`](original/fix-inconclusive-skills/SKILL.md) |
| `focus-my-energy` | `productivity` | Prioritize tasks by cognitive demand and recommend one action matched to current energy. Use when asked what to do next, tired/overwhelmed, or setting an energy profile. Not for scheduling, medical advice, meeting briefs, decision panels or drafting. | [`SKILL.md`](original/focus-my-energy/SKILL.md) |
| `frontend-design-resources` | `design` | React UI references: animated components/backgrounds from React Bits; 12k+ shadcn/Tailwind components, templates and themes from 21st.dev. | [`SKILL.md`](original/frontend-design-resources/SKILL.md) |
| `generate-findings-report-from-pipeline-logs` | `development` | Verify that all expected sections and data are present in generated files by comparing logs and output artifacts, and summarize discrepancies. | [`SKILL.md`](original/generate-findings-report-from-pipeline-logs/SKILL.md) |
| `generate-fresh-ideas` | `thinking-frameworks` | Remix articles/posts/briefs/notes into 5 distinct content angles (Contrarian, Personal Story, Data, Playbook, What They Missed). Not for summaries, voice drafting, decision panels or meeting briefs. | [`SKILL.md`](original/generate-fresh-ideas/SKILL.md) |
| `get-more-perspectives` | `thinking-frameworks` | Stress-test a decision across 5 advisor lenses (Operator, Skeptic, Visionary, Customer, Finance) with vote split and verdict. Not for Q&A, remixes, meeting briefs or task triage. | [`SKILL.md`](original/get-more-perspectives/SKILL.md) |
| `github-code-documentation` | `development` | Skill for creating detailed descriptions and high-quality README.md files for scripts and programs intended for GitHub upload, push and commit. Includes coding and 'vibe-coding' rules to maximize efficiency and minimize errors. | [`SKILL.md`](original/github-code-documentation/SKILL.md) |
| `lenswright` | `custom` | Operate Lenswright, an Android-first local OpenAI-compatible AI server: images, OCR, VLM, audio, FFmpeg, models, jobs. Port 8101. The PC desktop build is legacy and unmaintained. | [`SKILL.md`](original/lenswright/SKILL.md) |
| `local-llm-optimization` | `local-ai-infra` | Use when running or tuning local LLMs (LM Studio, Ollama, llama.cpp): VRAM/KV cache, quantization, GPU offload, speed, or better answers without a bigger model. | [`SKILL.md`](original/local-llm-optimization/SKILL.md) |
| `low-memory-app-architecture` | `development` | Use when choosing a UI stack or cutting an app's RAM, startup time, CPU or size: Tauri vs Electron, Slint, egui, Rust profiling, measurement. | [`SKILL.md`](original/low-memory-app-architecture/SKILL.md) |
| `match-my-writing-style` | `writing-docs` | Draft/reply/rewrite in the user's voice by inferring tone, greetings, sign-offs and registers from sent Gmail and Docs. Also builds a Voice Card. Not for Q&A, code, translation, remixes or meeting briefs. | [`SKILL.md`](original/match-my-writing-style/SKILL.md) |
| `pc-hardware-tuning` | `engineering-3d` | Use when tuning or diagnosing PC hardware: undervolt, overclock, power limits, fan curves, thermals, stability. Audit first, change one variable, validate, roll back. | [`SKILL.md`](original/pc-hardware-tuning/SKILL.md) |
| `pen-testing` | `custom` | Authorized penetration testing: scoping, recon, scanning, controlled testing, reporting. Refuses targets without written approval. | [`SKILL.md`](original/pen-testing/SKILL.md) |
| `prep-for-meetings` | `productivity` | Prep for a meeting/1:1: scan Calendar, Gmail, Docs, Tasks for what you owe and need to know; deliver a 30-second glance card + TL;DR (Must Do, Must Know, Watch Out). Not for booking, task triage, drafting or decision panels. | [`SKILL.md`](original/prep-for-meetings/SKILL.md) |
| `project-security-audit` | `security` | Security audit for repos: detect stack, run scanners, manual reasoning, structured findings. Read-only. | [`SKILL.md`](original/project-security-audit/SKILL.md) |
| `repository-hygiene` | `development` | Clean a repository, prepare a commit, remove temporary/generated files and ad-hoc fix scripts. | [`SKILL.md`](original/repository-hygiene/SKILL.md) |
| `system-maintenance-repair` | `custom` | Use when cleaning, repairing or troubleshooting a Windows PC or Android phone: temp/cache cleanup, disk space, DISM/SFC, boot and update repair, BSOD triage, ADB storage and battery checks. | [`SKILL.md`](original/system-maintenance-repair/SKILL.md) |
| `testing-skills` | `testing` | Test skills that enforce discipline, compliance and verification using pressure scenarios and rationalization tables. | [`SKILL.md`](original/testing-skills/SKILL.md) |
| `ticktick-tasks` | `productivity` | Manage TickTick tasks, projects, tags, habits, comments and focus through a connected MCP server. | [`SKILL.md`](original/ticktick-tasks/SKILL.md) |
| `ui-ux-design-router` | `design` | Use when starting any UI/UX task on Android, desktop or web to pick the right design, motion, accessibility and review skills instead of stacking overlapping ones. | [`SKILL.md`](original/ui-ux-design-router/SKILL.md) |
| `universal-listing-template` | `productivity` | Generate structured lists (TODO lists, inventory, tables) using AI and file operations. | [`SKILL.md`](original/universal-listing-template/SKILL.md) |
| `webapp-security-testing-stack` | `security` | Authorized web app security testing stack - XBOW + PentestGPT offensive testing with HAProxy, CrowdSec and OWASP CRS WAF defense-in-depth. | [`SKILL.md`](original/webapp-security-testing-stack/SKILL.md) |
| `windows-performance-diagnostics` | `development` | Use when Windows is slow, laggy, stuttering or high on RAM, CPU or disk. Gather read-only evidence from processes, startup, drivers, ETW and event logs before changing anything. | [`SKILL.md`](original/windows-performance-diagnostics/SKILL.md) |
| `write-research-projects` | `writing-docs` | Deep research, academic writing, source verification, hardware/software design, experiments, presentations, multi-AI workflows. | [`SKILL.md`](original/write-research-projects/SKILL.md) |
| `yfinance-ai` | `investing` | World-class AI-powered Yahoo Finance integration: 56+ tools for stocks, crypto, forex, commodities and ETFs. | [`SKILL.md`](original/yfinance-ai/SKILL.md) |

## Keeping this navigation accurate

`AGENTS.md`, `skills/README.md`, `ATTRIBUTION.md`, `README.md`,
`catalog/README.md` and `instructions/opencode/README.md` must agree with the
frontmatter descriptions and the 34/250/284 catalog counts. When adding or
removing an authored skill: update this file plus those indexes, then run
`python scripts/update-category-index.py`, `python sync/build-collection.py`,
`python scripts/test_skills_tooling.py` and `python scripts/check-markdown-links.py`.

Generated from 34 `skills/original/*/SKILL.md` frontmatter blocks.
