# OpenCode

## Modular Variant

Copy the contents of `project-template/` into the root of your project. The
template `AGENTS.md` loads the relevant file from `agent-rules/` on demand.

## Single-File Variant

Use [`AGENTS-combined.md`](../../AGENTS-combined.md) as the project `AGENTS.md`.
Do not use it together with the full modular rule set.

The files in `project-template/agent-rules/` are self-contained copies of
`instructions/modules/`. Keep them in sync when the rules change; the
`scripts/check-sync.py` check fails on drift.

## Skills

This repository bundles **31** original skills under `skills/original/`.
For agents with repository access only (no installer), open the relevant
`SKILL.md` and follow its body. The task-to-skill table is
[`skills/AGENT-NAVIGATION.md`](../../skills/AGENT-NAVIGATION.md).

- [`agent-operating-rules`](../../skills/original/agent-operating-rules/SKILL.md) - Project operating rules: evidence-first work, root-cause fixes, consent-gated git, coverage checklists, test discipline
- [`agent-skill-security-audit`](../../skills/original/agent-skill-security-audit/SKILL.md) - Audit AI skills/plugins/MCP for prompt injection, perms, exfil, supply-chain
- [`beyond-vibe-coding-autonomous-development`](../../skills/original/beyond-vibe-coding-autonomous-development/SKILL.md) - AI-era software development: intent-driven workflows, prompting, the 70% problem, review/refinement, prototyping, aut...
- [`book-to-skill`](../../skills/original/book-to-skill/SKILL.md) - Convert a book or article into a reusable skill using AI and web data
- [`detailed-source-rewrite-guide`](../../skills/original/detailed-source-rewrite-guide/SKILL.md) - Rewrite a source document (e
- [`document-editing-general`](../../skills/original/document-editing-general/SKILL.md) - General-purpose skill for creating, reading, editing and managing documents (markdown, text, code, etc
- [`enable-wake-on-lan-and-auto-shutdown-on-network-loss-for-ras`](../../skills/original/enable-wake-on-lan-and-auto-shutdown-on-network-loss-for-ras/SKILL.md) - Enable Wake-on-LAN and auto-shutdown on network loss for Raspberry Pi
- [`fix-inconclusive-skills`](../../skills/original/fix-inconclusive-skills/SKILL.md) - Identify and fix skills marked as inconclusive due to missing tools or other issues
- [`focus-my-energy`](../../skills/original/focus-my-energy/SKILL.md) - Prioritize tasks by cognitive demand and recommend one action matched to current energy
- [`frontend-design-resources`](../../skills/original/frontend-design-resources/SKILL.md) - React UI references: animated components/backgrounds from React Bits; 12k+ shadcn/Tailwind components, templates and...
- [`generate-findings-report-from-pipeline-logs`](../../skills/original/generate-findings-report-from-pipeline-logs/SKILL.md) - Verify that all expected sections and data are present in generated files by comparing logs and output artifacts, and...
- [`generate-fresh-ideas`](../../skills/original/generate-fresh-ideas/SKILL.md) - Remix articles/posts/briefs/notes into 5 distinct content angles (Contrarian, Personal Story, Data, Playbook, What Th...
- [`get-more-perspectives`](../../skills/original/get-more-perspectives/SKILL.md) - Stress-test a decision across 5 advisor lenses (Operator, Skeptic, Visionary, Customer, Finance) with vote split and...
- [`github-code-documentation`](../../skills/original/github-code-documentation/SKILL.md) - Skill for creating detailed descriptions and high-quality README
- [`lenswright`](../../skills/original/lenswright/SKILL.md) - Operate Lenswright, an Android-first local OpenAI-compatible AI server: images, OCR, VLM, audio, FFmpeg, models, jobs. The PC desktop build is legacy
- [`match-my-writing-style`](../../skills/original/match-my-writing-style/SKILL.md) - Draft/reply/rewrite in the user's voice by inferring tone, greetings, sign-offs and registers from sent Gmail and Docs
- [`pen-testing`](../../skills/original/pen-testing/SKILL.md) - Authorized penetration testing: scoping, recon, scanning, controlled testing, reporting
- [`prep-for-meetings`](../../skills/original/prep-for-meetings/SKILL.md) - Prep for a meeting/1:1: scan Calendar, Gmail, Docs, Tasks for what you owe and need to know; deliver a 30-second glan...
- [`project-security-audit`](../../skills/original/project-security-audit/SKILL.md) - Security audit for repos: detect stack, run scanners, manual reasoning, structured findings
- [`repository-hygiene`](../../skills/original/repository-hygiene/SKILL.md) - Clean a repository, prepare a commit, remove temporary/generated files and ad-hoc fix scripts
- [`testing-skills`](../../skills/original/testing-skills/SKILL.md) - Test skills that enforce discipline, compliance and verification using pressure scenarios and rationalization tables
- [`ticktick-tasks`](../../skills/original/ticktick-tasks/SKILL.md) - Manage TickTick tasks, projects, tags, habits, comments and focus through a connected MCP server
- [`universal-listing-template`](../../skills/original/universal-listing-template/SKILL.md) - Generate structured lists (TODO lists, inventory, tables) using AI and file operations
- [`write-research-projects`](../../skills/original/write-research-projects/SKILL.md) - Deep research, academic writing, source verification, hardware/software design, experiments, presentations, multi-AI...
- [`yfinance-ai`](../../skills/original/yfinance-ai/SKILL.md) - World-class AI-powered Yahoo Finance integration: 56+ tools for stocks, crypto, forex, commodities and ETFs

External link-only skills are references; the bundled third-party gallery is
in `skills/third-party/`. Use the catalog and the generated index:

- [`catalog/links/`](../../catalog/links/)
- [`docs/CATEGORY_INDEX.md`](../../docs/CATEGORY_INDEX.md)
- [`skills/third-party/README.md`](../../skills/third-party/README.md)

No link-only upstream skill is installed by this repository. If you want to
use an external skill, install it from its original repository and keep the
complete upstream folder, including dependencies. Do not install different
skills with the same `name` without resolving the collision.

Official documentation:

- https://opencode.ai/docs/skills/
- https://opencode.ai/docs/rules/
- https://code.visualstudio.com/docs/copilot/customization/agent-skills
