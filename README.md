# Dracievajko AI Agent Collection

[![CI](https://github.com/DracieVajko/Dracievajko-SkillsSet/actions/workflows/skills-tooling.yml/badge.svg)](https://github.com/DracieVajko/Dracievajko-SkillsSet/actions/workflows/skills-tooling.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Sponsors](https://img.shields.io/github/sponsors/DracieVajko?style=for-the-badge&logo=github-sponsors&color=ea4aaa)](https://github.com/sponsors/DracieVajko)

A curated collection of reusable **AI agent skills, system prompts, personas,
agent rules and workflows**, maintained and tested on four platforms:
**Odysseus, Cindy, OpenCode and OpenDesign**.

Everything is plain Markdown and Python. There is no runtime, no service and
no dependency you have to trust: you copy what you need, read it, and adapt
it. My own work and other people's work are kept in separate categories and
are never mixed.

**No releases - `master` is the source of truth.** There are no release tags and
no versioned downloads on purpose: every push to `master` is the current state,
and the install scripts always read from `master`. If you need a fixed snapshot,
pin a commit hash in your own fork.

## Quick Navigation

| Looking for | Go to |
|-------------|-------|
| What this repository is | [Introduction](#what-this-repository-is) |
| Platforms used and tested | [Platforms](#platforms-i-use-and-test) |
| Exact contents and counts | [Repository contents](#repository-contents) |
| Install into OpenCode | [Quick Start](#quick-start) |
| Test a project on demand (nothing left behind) | [docs/UI-TESTING-QUICK-REFERENCE.md](docs/UI-TESTING-QUICK-REFERENCE.md) · `scripts/testing-suite-on-demand.sh` |
| The other tested platforms | [Platforms](#the-other-tested-platforms) |
| Machine sync and manifest | [Machine sync](#machine-sync) |
| Cindy plugins | [Cindy plugins](#cindy-plugins-i-track) |
| Authorship rules | [Authorship](#authorship-and-provenance) |
| The skills themselves | [Original skills](#original-skills) |
| Which skill for which task (repository-only agents) | [skills/AGENT-NAVIGATION.md](skills/AGENT-NAVIGATION.md) |
| Which skill for which task | [Skills by Task](#skills-by-task) |
| External and bundled skills | [Third-party skills](#third-party-skills) |
| Prompts and personas | [Prompts and personas](#prompts-and-personas) |
| Reusable agent rules | [Agent instructions](#agent-instructions) |
| Machine-readable metadata | [Catalog](#catalog) |
| Add or update a skill | [Contributing](#contributing) |
| Licensing and attribution | [Licensing and attribution](#licensing-and-attribution) |
| Full install guide and troubleshooting | [docs/INSTALL.md](docs/INSTALL.md) |
| Every file in the repository | [Complete file index](#complete-file-index) |
| Skill format specification | [docs/SKILL_SPEC.md](docs/SKILL_SPEC.md) |

## What this repository is

Three kinds of content live here, and they are **never** the same category:

1. **Original content** - skills, prompts, personas, rules and tooling written
   and maintained here. MIT licensed.
2. **External skills referenced by URL** - upstream skills you can open and
   install yourself. No content is copied; their licenses stay with their
   authors.
3. **Third-party skills physically bundled** - an explicit set of
   upstream skills copied into `skills/third-party/`, each with its upstream
   copyright notice and license text preserved.

Read [docs/THIRD-PARTY-LICENSES.md](docs/THIRD-PARTY-LICENSES.md) before
copying anything from this repository into your own project.

## Platforms I use and test

| Platform | How it consumes this collection |
|----------|---------------------------------|
| **OpenCode** | `scripts/install-skills.ps1` copies `skills/original/` into `~/.config/opencode/skills/`; `scripts/sync-skills.ps1` applies the shared collection from `sync/manifest.json`. |
| **Cindy** | Reads `~/.agents/skills/` (Unsloth reads the same directory). The repository keeps one installed copy there and mirrors it with directory junctions; Cindy's four built-in skills are managed by the app and never copied. |
| **Odysseus** | Consumes the plain URL lists in `catalog/links/` directly. |
| **OpenDesign** | Uses the `opendesign-trial` plugin from its marketplace plus `prompts/system/opendesign-ui-code-audit.md`; plugin files are per device and are not stored here. |

Not tested on Hermes, Claude Code, Claude, OpenAI/GPT, Codex or VS Code -
treat those as unsupported until tested.

## Repository contents

The numbers below are generated from `catalog/items.json` and the filesystem
by `scripts/update-category-index.py` - they are never maintained by hand.

<!-- counts:start -->

| What | Count | Where |
|------|------:|-------|
| Original skills | 34 | `skills/original/` - authored and maintained here |
| Bundled third-party skills | 101 | `skills/third-party/` - upstream content with provenance |
| External link-only skills | 250 | referenced by URL; no content copied |
| Stable-branch links | 205 | `catalog/links/skill-links.txt` |
| Pinned links | 45 | `catalog/links/pinned-links.txt` |
| Catalog records | 284 | `catalog/items.json` |
| System prompts | 17 | `prompts/system/` |
| Personas | 10 | `prompts/personas/` |
| Image prompts | 4 | `prompts/image/` |
| Instruction modules | 11 | `instructions/modules/` |
| Agent profiles | 9 | `instructions/profiles/` |

<!-- counts:end -->

### What you can install

| Content | Install it? | How |
|---------|-------------|-----|
| Original skills | Yes | `scripts/install-skills.ps1` / `scripts/install-skills.sh` |
| Bundled third-party skills | Yes | Copy the folder from `skills/third-party/` (91 upstream UI/Android/mobile skills + 9 research-based testing guides) |
| External link-only skills | By reference | Open the upstream link and copy it yourself |
| System prompts, personas | Yes | Copy the Markdown file |
| Agent rules and profiles | Yes | Copy `AGENTS.md` + `instructions/`, or `AGENTS-combined.md` |
| Catalog and tooling | Yes | Read `catalog/`, run `scripts/` |

## Machine sync

`sync/` holds one shared collection: every skill and plugin any of my
computers has, described once, so any computer can be brought to the same
state without duplicating skill content. A computer only writes its own
evidence file; the shared files are built from all of them. The current
collection has **121 enabled skills**; `sync/collection.json` is the source of
truth.

| File | Purpose |
|------|---------|
| `sync/collection.json` | **The collection**: every skill and plugin, how it installs, which agents see it, where it was seen, plus coverage gaps and hash drift. |
| `sync/manifest.json` | The same collection in the schema the installer reads. This is the only install manifest, never a per-computer snapshot. |
| `sync/source-hashes.json` | Local, gitignored upstream-hash cache for rebuilds; `--check` never reads or writes it. |
| `sync/cindy-plugins.json` | Plugins for Cindy, OpenCode and OpenDesign, with what each needs to be authorized again. |
| `sync/optional.json` | Disabled skills (not installed); empty when everything is enabled. |
| `sync/prune-optional.py` | Moves disabled skills out of every agent root into `~/.config/opencode/skills-disabled/`. |
| `sync/CINDY-INSTALL.md` | Ready-to-paste prompt: installs the skills, then the plugins, then reports what still needs me. |
| `sync/UPDATE.md` | Ready-to-paste prompt: updates a computer to the versions recorded in the collection. |
| `sync/verify-installed.py` | Checks every installed skill against the recorded hash; `0 differ` is the success line. |
| `sync/machines/<machineId>.json` | Raw evidence from one computer. Not a separate collection. |
| `sync/unresolved.md` | Skills with no verified upstream; they stay out of `skills/original/` until one is found. |
| `sync/generate-manifest.py` | Records this computer as `machines/<machineId>.json`. |
| `sync/build-collection.py` | Merges every evidence file into `collection.json`, `manifest.json` and `unresolved.md`. |
| `scripts/sync-skills.ps1` | Installs missing skills and recreates directory junctions. |

```powershell
.\scripts\sync-skills.ps1 -DryRun   # preview: what installs, what stays unresolved
.\scripts\sync-skills.ps1           # install and link
python sync\prune-optional.py       # move disabled skills out of every root
python sync\generate-manifest.py    # record this computer as evidence
python sync\build-collection.py     # refresh the shared collection
```

`build-collection.py --check` is a pure read: it never calls `gh`, never writes
the hash cache, and checks committed outputs rather than upstream freshness.
Use `--require-upstream-hashes` for a release rebuild that must not fall back
to a machine hash.

The script never overwrites an existing skill folder without `-Force`, and it
reports upstream drift, unresolved skills and failures instead of guessing.
Cindy, OpenCode and OpenDesign plugins are installed from their marketplace or
config (see `sync/CINDY-INSTALL.md`) and authorized per device; nothing
per-device is stored here.

The evidence files also inventory roots this repository does not manage,
including skills that ship inside an app, so nothing installed on a computer
silently falls out of scope. Those entries are listed, never copied.

Run git operations on one PC at a time: commit and push there, then `git pull`
on the other.

## Cindy plugins I track

These plugins are optional and installed per device from the Cindy
marketplace. Their files, tokens and OAuth grants are **not** stored in this
repository; each machine has to install and authorize them again. The
machine-readable list is `sync/cindy-plugins.json`.

| Plugin | What it does | What it needs |
|--------|--------------|---------------|
| `agent-desktop` | Read and drive the desktop GUI: click, type, snapshot windows, clipboard, notifications | nothing |
| `cindy-art` | Image and art generation; installed but disabled | nothing while disabled |
| `cindy-github` | GitHub issues, PRs, reviews, repositories, Actions, releases, search | the machine's GitHub login or a fallback PAT |
| `cindy-mermaid` | Normalize Mermaid diagram source | nothing |
| `cindy-web-search` | Web search and page fetch | optional Brave/Tavily/DeepSeek keys |
| `compact-file-browser` | Left-panel project file browser | nothing |
| `gh-market` | Search GitHub for Cindy plugins and skills | optional GitHub PAT for rate limits |
| `git-flow` | Local repository and branch panel, GitHub account switching | nothing |
| `google-calendar` | Read and change calendar events | Google OAuth, per device |
| `google-drive` | Search and manage Drive files, Docs and Slides | Google OAuth, per device |
| `google-gmail` | Read mail, drafts and send through the draft card | Google OAuth, per device |
| `my-browser` | Cindy Chrome: page translation and in-player subtitles | the Cindy Chrome extension on that machine |
| `ntfy` | Push notifications through a personal ntfy server | ntfy server URL and access token |
| `opendesign-trial` | Create and revise HTML drafts with a local editor | nothing |
| `ponytail` | Lazy-senior code review and anti-over-engineering rules | nothing |
| `prompt-optimizer` | Rewrites prompts before they are sent; installed but disabled | nothing while disabled |
| `ticktick-connector` | TickTick tasks, projects and habits through a Cindy plugin plus an OAuth MCP server; not installed here | TickTick OAuth; install from its GitHub release |
| `tuya-home` | Tuya / Smart Life devices: lights, plugs, air conditioners, sensors | local development copy, not a marketplace plugin; Tuya API key starting with `sk-` |

The separate OpenCode plugin `superpowers@git+https://github.com/obra/superpowers`
is configured in the OpenCode config on each machine
(`~/.config/opencode/opencode.jsonc`); it is not a Cindy plugin.

## Repository structure

```text
.
├── .github/
│   ├── FUNDING.yml              # GitHub Sponsors
│   ├── ISSUE_TEMPLATE/          # bug report, feature request, skill submission
│   ├── PULL_REQUEST_TEMPLATE.md
│   └── workflows/               # skills-tooling.yml, link-check.yml
├── catalog/
│   ├── README.md
│   ├── items.json               # 284 records: 34 original + 250 link-only
│   └── links/
│       ├── README.md
│       ├── skill-links.txt      # 205 stable-branch links
│       └── pinned-links.txt     # 45 pinned commit links
├── docs/
│   ├── CATEGORY_INDEX.md        # generated index of every skill
│   ├── CONTRIBUTING.md          # how to add or update content
│   ├── INSTALL.md               # installation, updating, uninstalling, troubleshooting
│   ├── SAFETY-AND-LICENSES.md   # safety notes and license boundaries
│   ├── SKILL_SPEC.md            # the skill format specification
│   ├── THIRD-PARTY-LICENSES.md  # upstream licenses of bundled content
│   ├── LOCAL-MCP-AND-CONNECTORS.md # local MCP servers and connector sign-in
│   └── templates/               # project, plan, decisions, handoff, sources
├── instructions/
│   ├── modules/                 # 11 domain rule modules
│   ├── profiles/                # 9 specialized agent profiles
│   └── opencode/                # OpenCode integration + project template
├── prompts/
│   ├── system/                  # 15 system prompts
│   ├── personas/                # 10 chat personas
│   └── image/                   # 4 image prompts
├── scripts/                     # validators, index generator, link checkers, installers, sync, tests
├── sync/
│   ├── collection.json          # one collection of every skill and plugin
│   ├── manifest.json            # the collection in the installer's schema
│   ├── machines/                # raw evidence from each computer
│   ├── cindy-plugins.json       # Cindy, OpenCode and OpenDesign plugins
│   ├── CINDY-INSTALL.md         # paste-into-Cindy prompt to install everything
│   ├── unresolved.md            # skills with no verified upstream
│   ├── generate-manifest.py     # records this computer as evidence
│   ├── build-collection.py      # merges evidence into collection.json + manifest.json
│   └── README.md                # apply the collection to a computer
├── skills/
│   ├── README.md
│   ├── original/                # 34 original skills, one folder each
│   └── third-party/             # 100 bundled skills + provenance and license texts
├── AGENTS.md                    # modular rules entry point
├── AGENTS-combined.md           # the same rules in one file
├── ATTRIBUTION.md               # authorship and license summary
├── LICENSE                      # MIT
└── README.md
```

## Quick Start

```bash
git clone https://github.com/DracieVajko/Dracievajko-SkillsSet.git
cd Dracievajko-SkillsSet
```

### OpenCode installation

Install every original skill into your user-level skills directory:

```powershell
# Windows
.\scripts\install-skills.ps1
```

```bash
# Linux / macOS
./scripts/install-skills.sh
```

Preview first, install later:

```bash
./scripts/install-skills.sh --dry-run
```

Other options: `--target <dir>` to install elsewhere, `--uninstall` to remove
this collection's skills again. The installer backs up any folder it replaces
into `~/.config/opencode/skill-backups/<timestamp>/` - it never overwrites an
existing skill in place.

Full guide, including project-local installs, agent rules, updating,
uninstalling and troubleshooting: **[docs/INSTALL.md](docs/INSTALL.md)**.

### The other tested platforms

OpenCode is the only platform with an installer in this repository. On Cindy,
Odysseus and OpenDesign, use the routes below; nothing else is claimed as
supported.

| Platform | Practical route |
|----------|-----------------|
| Cindy | Put skills in `~/.agents/skills/`; `scripts/sync-skills.ps1` recreates the junctions from the manifest. |
| Odysseus | Feed it `catalog/links/skill-links.txt` and `catalog/links/pinned-links.txt`. |
| OpenDesign | Install the `opendesign-trial` plugin from the marketplace and use `prompts/system/opendesign-ui-code-audit.md`. |

For agent rules, use the modular `AGENTS.md` plus `instructions/modules/`, or
the single-file `AGENTS-combined.md` - not both in the same project.

| You want | Use |
|----------|-----|
| Project rules for OpenCode | `instructions/opencode/project-template/` |
| A single rules file | `AGENTS-combined.md` |
| Modular rules | `AGENTS.md` + `instructions/modules/` |
| A specialist agent | `instructions/profiles/` |

## Original skills

| Skill | Purpose |
|-------|---------|
| [`accessibility-testing`](skills/third-party/accessibility-testing/SKILL.md) | Complete guide to accessibility testing for web and mobile — WCAG 2.2 compliance, automated tools (axe, AccessLint, Lighthouse), manual testing with screen readers, mobile accessibility (VoiceOver, TalkBack), and CI/CD integration |
| [`agent-operating-rules`](skills/original/agent-operating-rules/SKILL.md) | Project operating rules: evidence-first work, root-cause fixes, consent-gated git, coverage checklists, test discipline |
| [`agent-skill-security-audit`](skills/original/agent-skill-security-audit/SKILL.md) | Audit AI skills/plugins/MCP for prompt injection, perms, exfil, supply-chain |
| [`android-automation-testing-frameworks`](skills/third-party/android-automation-testing-frameworks/SKILL.md) | Complete guide to Android automation testing frameworks — Espresso, UIAutomator, Appium, Maestro, Calabash, Selendroid, Nightwatch, and cloud platforms (BrowserStack, Firebase Test Lab) |
| [`beyond-vibe-coding-autonomous-development`](skills/original/beyond-vibe-coding-autonomous-development/SKILL.md) | AI-era software development: intent-driven workflows, prompting, the 70% problem, review/refinement, prototyping, autonomous ag... |
| [`book-to-skill`](skills/original/book-to-skill/SKILL.md) | Convert a book or article into a reusable skill using AI and web data |
| [`ci-cd-ui-test-integration`](skills/third-party/ci-cd-ui-test-integration/SKILL.md) | Complete CI/CD integration guide for UI testing — GitHub Actions, GitLab CI, Jenkins, Bitrise, Azure DevOps. Covers parallelization, artifact collection, flakiness management, test sharding, and deployment gates |
| [`cross-platform-ui-testing-strategy`](skills/third-party/cross-platform-ui-testing-strategy/SKILL.md) | Unified cross-platform UI testing strategy for web, iOS, Android, and desktop. Covers tool selection, shared test architecture, device matrices, cloud platforms, and maintaining parity across platforms |
| [`detailed-source-rewrite-guide`](skills/original/detailed-source-rewrite-guide/SKILL.md) | Rewrite a source document (e |
| [`document-editing-general`](skills/original/document-editing-general/SKILL.md) | General-purpose skill for creating, reading, editing and managing documents (markdown, text, code, etc |
| [`enable-wake-on-lan-and-auto-shutdown-on-network-loss-for-ras`](skills/original/enable-wake-on-lan-and-auto-shutdown-on-network-loss-for-ras/SKILL.md) | Enable Wake-on-LAN and auto-shutdown on network loss for Raspberry Pi |
| [`fix-inconclusive-skills`](skills/original/fix-inconclusive-skills/SKILL.md) | Identify and fix skills marked as inconclusive due to missing tools or other issues |
| [`focus-my-energy`](skills/original/focus-my-energy/SKILL.md) | Prioritize tasks by cognitive demand and recommend one action matched to current energy |
| [`frontend-design-resources`](skills/original/frontend-design-resources/SKILL.md) | React UI references: animated components/backgrounds from React Bits; 12k+ shadcn/Tailwind components, templates and themes fro... |
| [`generate-findings-report-from-pipeline-logs`](skills/original/generate-findings-report-from-pipeline-logs/SKILL.md) | Verify that all expected sections and data are present in generated files by comparing logs and output artifacts, and summarize... |
| [`generate-fresh-ideas`](skills/original/generate-fresh-ideas/SKILL.md) | Remix articles/posts/briefs/notes into 5 distinct content angles (Contrarian, Personal Story, Data, Playbook, What They Missed) |
| [`get-more-perspectives`](skills/original/get-more-perspectives/SKILL.md) | Stress-test a decision across 5 advisor lenses (Operator, Skeptic, Visionary, Customer, Finance) with vote split and verdict |
| [`github-code-documentation`](skills/original/github-code-documentation/SKILL.md) | Skill for creating detailed descriptions and high-quality README |
| [`lenswright`](skills/original/lenswright/SKILL.md) | Operate Lenswright, an Android-first local OpenAI-compatible AI server: images, OCR, VLM, audio, FFmpeg, models, jobs. The PC desktop build is legacy |
| [`local-llm-optimization`](skills/original/local-llm-optimization/SKILL.md) | Tune local LLMs: VRAM/KV cache, quantization, GPU offload and prompts without a bigger model |
| [`low-memory-app-architecture`](skills/original/low-memory-app-architecture/SKILL.md) | Pick a UI stack and cut app RAM, startup time, CPU or size by measurement |
| [`match-my-writing-style`](skills/original/match-my-writing-style/SKILL.md) | Draft/reply/rewrite in the user's voice by inferring tone, greetings, sign-offs and registers from sent Gmail and Docs |
| [`mobile-ui-testing-best-practices`](skills/third-party/mobile-ui-testing-best-practices/SKILL.md) | Comprehensive mobile UI testing best practices for iOS and Android. Covers device fragmentation, screen sizes, dark mode, accessibility, gestures, keyboard, permissions, interruptions, OS versions, RTL, and real device vs emulator strategies |
| [`pc-hardware-tuning`](skills/original/pc-hardware-tuning/SKILL.md) | Audit-first undervolt, overclock, power-limit and fan tuning with validation and rollback |
| [`pen-testing`](skills/original/pen-testing/SKILL.md) | Authorized penetration testing: scoping, recon, scanning, controlled testing, reporting |
| [`webapp-security-testing-stack`](skills/original/webapp-security-testing-stack/SKILL.md) | Layered web app security testing stack: XBOW + PentestGPT (offensive) with HAProxy + CrowdSec + OWASP CRS (defensive WAF/IPS) |
| [`prep-for-meetings`](skills/original/prep-for-meetings/SKILL.md) | Prep for a meeting/1:1: scan Calendar, Gmail, Docs, Tasks for what you owe and need to know; deliver a 30-second glance card +... |
| [`project-security-audit`](skills/original/project-security-audit/SKILL.md) | Security audit for repos: detect stack, run scanners, manual reasoning, structured findings |
| [`repository-hygiene`](skills/original/repository-hygiene/SKILL.md) | Clean a repository, prepare a commit, remove temporary/generated files and ad-hoc fix scripts |
| [`skydoves-android-testing-skills-integration`](skills/third-party/skydoves-android-testing-skills-integration/SKILL.md) | Integration guide for SkyDoves Android Testing Skills (54 skills across 7 sets) into this project. Covers Compose UI testing, fundamentals, JVM tests, instrumentation, platform migration, ADB automation, and Kotlin test tooling |
| [`system-maintenance-repair`](skills/original/system-maintenance-repair/SKILL.md) | Clean, repair and troubleshoot a Windows PC or Android phone: storage, DISM/SFC, boot/update, BSOD, ADB |
| [`testing-skills`](skills/original/testing-skills/SKILL.md) | Test skills that enforce discipline, compliance and verification using pressure scenarios and rationalization tables |
| [`ticktick-tasks`](skills/original/ticktick-tasks/SKILL.md) | Manage TickTick tasks, projects, tags, habits, comments and focus through a connected MCP server |
| [`ui-testing-tools-selection`](skills/third-party/ui-testing-tools-selection/SKILL.md) | Select the right UI testing tool using the VISTA framework (Visual coverage, Interface scope, Scripting model, Team model, Architecture for change). Covers ACCELQ, Playwright, Selenium, Cypress, Applitools, Appium, and cloud platforms like BrowserStack |
| [`ui-ux-design-router`](skills/original/ui-ux-design-router/SKILL.md) | Pick the right UI/UX skill for Android, desktop or web instead of stacking overlapping ones |
| [`universal-listing-template`](skills/original/universal-listing-template/SKILL.md) | Generate structured lists (TODO lists, inventory, tables) using AI and file operations |
| [`visual-regression-testing`](skills/third-party/visual-regression-testing/SKILL.md) | Complete guide to visual regression testing — tools (Percy, Applitools, Chromatic, Playwright built-in), strategies, workflows, CI/CD integration, and best practices for catching UI bugs that functional tests miss |
| [`web-ui-testing-frameworks`](skills/third-party/web-ui-testing-frameworks/SKILL.md) | Complete guide to web UI testing frameworks — Playwright, Cypress, Selenium, Puppeteer, NightwatchJS, TestCafe, and visual testing tools (Percy, Applitools). Covers selection, architecture, best practices, and cross-browser strategies |
| [`windows-performance-diagnostics`](skills/original/windows-performance-diagnostics/SKILL.md) | Gather read-only evidence (processes, startup, drivers, ETW, event logs) before tuning a slow Windows PC |
| [`write-research-projects`](skills/original/write-research-projects/SKILL.md) | Deep research, academic writing, source verification, hardware/software design, experiments, presentations, multi-AI workflows |
| [`yfinance-ai`](skills/original/yfinance-ai/SKILL.md) | World-class AI-powered Yahoo Finance integration: 56+ tools for stocks, crypto, forex, commodities and ETFs |

### Skills by Task

| Area | Original skills | Personas, prompts and rules |
|------|-----------------|----------------------------|
| **Research** | `write-research-projects`, `detailed-source-rewrite-guide`, `book-to-skill`, `generate-findings-report-from-pipeline-logs` | `orion-researcher` persona; `deep-research-writing-long.md` prompt (with compact mode); `research-learning` module; `research-agent` profile |
| **Software engineering** | `beyond-vibe-coding-autonomous-development`, `github-code-documentation`, `document-editing-general`, `enable-wake-on-lan-and-auto-shutdown-on-network-loss-for-ras`, `fix-inconclusive-skills`, `low-memory-app-architecture` | `bruno-coder` persona; `coding`, `debugging`, `testing` modules; `coding-agent`, `debugging-agent` profiles |
| **Architecture** | `get-more-perspectives` (trade-off stress tests) | `atlas-architect` persona; `planning` module; `planning-agent` profile |
| **Critical thinking** | `get-more-perspectives`, `generate-fresh-ideas` | `victor-thinker` persona; `thinking-frameworks` external skill category |
| **Writing** | `match-my-writing-style`, `detailed-source-rewrite-guide` | `elias-writer` persona |
| **Decision-making** | `get-more-perspectives`, `focus-my-energy` | `marcus-advisor` persona |
| **Security and penetration testing** | `pen-testing`, `agent-skill-security-audit`, `project-security-audit`, `webapp-security-testing-stack` | `security` module |
| **Frontend / UI design** | `frontend-design-resources`, `ui-ux-design-router` | `frontend` module; `design-taste-frontend` external link |
| **UI Testing & Automation** | `ui-testing-tools-selection`, `web-ui-testing-frameworks`, `mobile-ui-testing-best-practices`, `android-automation-testing-frameworks`, `cross-platform-ui-testing-strategy`, `visual-regression-testing`, `accessibility-testing`, `ci-cd-ui-test-integration`, `skydoves-android-testing-skills-integration` | `testing` module; `frontend-agent` profile; `testing-skills` |
| **Local AI server** | `lenswright`, `local-llm-optimization` | `local-ai-infra` module |
| **Hardware and system maintenance** | `pc-hardware-tuning`, `system-maintenance-repair`, `windows-performance-diagnostics` | `engineering-3d`, `local-ai-infra` modules |
| **Repository upkeep** | `repository-hygiene`, `agent-operating-rules`, `testing-skills`, `fix-inconclusive-skills`, `generate-findings-report-from-pipeline-logs` | `repository-hygiene.md` system prompt |

External link-only skills extend these areas - the `deep-research` link for
research, `frontend-design-systems` for frontend work, or the day-trader suite
for trading workflows. The complete external list is in
[docs/CATEGORY_INDEX.md](docs/CATEGORY_INDEX.md).

### What the files are

- **Original skills** use the `SKILL.md` frontmatter convention (`name`,
  `description`, `version`, `author`, `authorship`, `category`). OpenCode reads
  this format directly; the other tested platforms use the routes above.
- **Third-party skills** are either link-only references or the bundled
  Android/mobile UI/UX gallery in `skills/third-party/`, which keeps its
  upstream license texts. Authorship and licenses always stay with upstream.
- **External skills** are URL references only. They are not tested here and may
  target a specific harness.
- **Personas, system prompts and rule modules** are plain Markdown, consumed as
  chat modes, custom instructions or rule files on the platforms listed above.
- **Installation scripts** target OpenCode's user-level skills directory
  (`~/.config/opencode/skills/`). Cindy, Odysseus and OpenDesign use the routes
  in the table above.

## Third-party skills

Two clearly separated groups. They are never counted as the same thing.

**Link-only** - upstream skills referenced by URL, with no content copied here:

- Curated table with purpose and license: [skills/third-party/README.md](skills/third-party/README.md)
- Raw URL lists: [catalog/links/](catalog/links/)
- Generated index of every entry: [docs/CATEGORY_INDEX.md](docs/CATEGORY_INDEX.md)

**Bundled gallery** - 100 skills are stored under `skills/third-party/`: 91
Android, mobile and UI/UX skills from nine upstream projects plus nine
research-based UI testing guides authored in this repository, with pinned
commits and license texts where applicable; see
[PROVENANCE.md](skills/third-party/PROVENANCE.md) and
[docs/THIRD-PARTY-LICENSES.md](docs/THIRD-PARTY-LICENSES.md).

**Formerly bundled, now link-only** - the six reverse-engineering skills that
were once copied from `zhaoxuya520/reverse-skill` and `morluto/rea` are now
link-only catalog records; upstream authorship and licenses stay with their
owners.

| Now link-only skill | Upstream |
|---------------------|----------|
| `apk-reverse` | `zhaoxuya520/reverse-skill` |
| `binary-diff` | `zhaoxuya520/reverse-skill` |
| `ghidra-reverse` | `zhaoxuya520/reverse-skill` |
| `js-reverse` | `zhaoxuya520/reverse-skill` |
| `mobile-reverse` | `zhaoxuya520/reverse-skill` |
| `reverse-engineer-anything` | `morluto/rea` |

A URL returning HTTP 200 proves availability only. It says nothing about the
linked content, its license, its security posture or whether it works in your
harness. Review an external skill before you install it.

## Authorship and provenance

My work and other people's work are never mixed:

- **`skills/original/` may only contain my own work.** Every skill there must
  have `author: DracieVajko` and `authorship: original`.
  `scripts/validate-frontmatter.py` fails the build when that is not true, and
  CI runs it on every push.
- **Third-party skills stay third-party.** Link-only references live in the
  catalog; the Android and mobile UI/UX gallery is bundled under
  `skills/third-party/` with upstream license texts and
  [`PROVENANCE.md`](skills/third-party/PROVENANCE.md). Nothing is promoted to
  `skills/original/`.
- **Every other foreign skill is a link only.** `catalog/items.json` records the
  repository, branch or commit, the path inside the repository, the direct raw
  `SKILL.md` URL and the license when known. No content is copied.
- **`sync/collection.json`** records authorship per skill, and `sync/manifest.json`
  is generated from it. A skill is never promoted to `original` just because it
  sits on my disk; an unresolved upstream stays `unknown` in
  `sync/unresolved.md`.

The full license texts are in
[docs/THIRD-PARTY-LICENSES.md](docs/THIRD-PARTY-LICENSES.md), and
[ATTRIBUTION.md](ATTRIBUTION.md) summarizes provenance.

## Prompts and personas

System prompts in `prompts/system/` - including `opendesign-ui-code-audit.md`
for UI and code audits, `repository-cleanup-audit.md` for a full repository
hygiene/quality pass, `security-audit-hardening.md` for an autonomous security
audit and hardening run (with a compact verification mode), `desloppify-quality-loop.md`
for a desloppify-driven quality pass, `frontend-design-resources.md` for React/UI
sites, and `deep-research-writing-long.md` (with a compact mode) - chat personas
in `prompts/personas/`, and
image prompts in `prompts/image/`. All plain Markdown - copy them in. The full
list with links is in the [Complete file index](#complete-file-index); every
prompt file carries a frontmatter `description`.

| Persona | Role |
|---------|------|
| `jayce-generalist` | Versatile expert, truth over agreement |
| `jayce-generalist-expanded` | Multidisciplinary generalist, expanded brief |
| `bruno-coder` | Senior software engineer, understand first |
| `atlas-architect` | Systems architect, simplest reliable architecture |
| `elias-writer` | Technical writer, clarity and precision |
| `adrian-investor` | CIO, long-term risk-adjusted returns |
| `orion-researcher` | Research analyst, evidence-based conclusions |
| `victor-thinker` | Strategic challenger, stress-test ideas |
| `marcus-advisor` | Decision advisor, decisive trade-off analysis |
| `jericho-chef` | Personal chef, recipe discovery and cooking |

## Agent instructions

| File | Use |
|------|-----|
| `AGENTS.md` | Modular entry point - loads rule files on demand |
| `AGENTS-combined.md` | The same rules inline in one file |
| `instructions/modules/` | Domain modules: coding, debugging, planning, frontend, documents, research, local AI infrastructure, investing, engineering/3D, security, testing |
| `instructions/profiles/` | Preconfigured profiles for specialized agents |
| `instructions/opencode/project-template/` | Ready-to-copy project scaffold for OpenCode |

Use `AGENTS.md` or `AGENTS-combined.md`, never both in the same project.

## Catalog

`catalog/items.json` holds one record per skill: name, category, repository,
upstream URL, authorship (`original` or `link-only`), license and verification
status. The URL lists in `catalog/links/` are authoritative for external
skills, and `docs/CATEGORY_INDEX.md` is generated from them.

The catalog and the index are regenerated by a single command; CI fails if
either is stale:

```bash
python scripts/update-category-index.py          # write the index and count blocks
python scripts/update-category-index.py --check  # verify only
```

## Contributing

Adding content is welcome - see [docs/CONTRIBUTING.md](docs/CONTRIBUTING.md)
for the process and [docs/SKILL_SPEC.md](docs/SKILL_SPEC.md) for the format. A
copy-ready skeleton lives in `docs/templates/SKILL-TEMPLATE.md`.

**Add a skill:** create `skills/original/<skill-name>/SKILL.md` from the
template, add a catalog record, regenerate the index, run the validation.

**Improve a skill:** edit the file, bump the version, update the version
history table, run the validation.

**Validate everything:**

```bash
python scripts/validate-frontmatter.py            # skill metadata
python scripts/check-sync.py                      # rule copies are in sync
python scripts/update-category-index.py --check   # generated files are current
python scripts/check-markdown-links.py           # relative Markdown links resolve
python -m unittest discover -s scripts -p "test_*.py"  # tooling tests

# On a machine with the skills installed:
python sync/generate-manifest.py --check         # manifest matches this machine
```

CI runs the repository checks on every push and pull request; the manifest
check needs a machine with installed skills, so it is not a CI job. A monthly
workflow checks external link availability.

Run `python scripts/validate-frontmatter.py` and `desloppify scan` for the
current quality baseline; historical review snapshots are not kept.

## Funding

This collection is maintained in spare time and offered for free under MIT.
If it saves you time, support the work through
[GitHub Sponsors](https://github.com/sponsors/DracieVajko).

Contributions fund new original skills, maintenance of the existing skills and
the catalog, documentation, testing and CI, work on Odysseus, Cindy, OpenCode
and OpenDesign, research methods, and help for community contributions.

The tier amounts are configured on the
[Sponsors page](https://github.com/sponsors/DracieVajko); the levels below
describe what each level funds.

| Level | Typical amount | What it funds |
|-------|----------------|---------------|
| Tip | one-time | A thank-you that helps cover hosting for the docs |
| Supporter | monthly | Recurring upkeep: external link checks and catalog maintenance |
| Sustainer | monthly | Documentation refreshes, new skills, testing and CI work |
| Patron | monthly | Priority triage of feature requests, and early public review drafts of new skills |

No skill is paywalled, and there is no guaranteed access to commercial
services or exclusive AI capabilities. Sponsorship speeds the work up; it
does not gate content. All original material stays public under the MIT
license, and GitHub shows sponsor status on your own profile as a public
badge.

## Roadmap

A living list, not a promise of dates. Inputs come from validation,
link checks, quality scans and everyday use.

- **Near term** - trim over-length skill descriptions for picker display, align
  the skill heading vocabulary with `docs/SKILL_SPEC.md`, add version history
  sections to older skills.
- **Mid term** - installation examples for Cindy, Odysseus and OpenDesign, more
  worked examples in the younger skills, expanded domain rule modules.
- **Long term** - a smoother contribution flow for outside authors, per-area
  skill bundles, and a steady maintenance cadence as funding allows.

## Licensing and attribution

| Content | License |
|---------|---------|
| Original skills, prompts, personas, rules, docs and scripts | MIT (© 2026 DracieVajko) - [LICENSE](LICENSE) |
| External skills (link-only) | Upstream licenses; no content copied here |
| Bundled third-party skills | Upstream licenses (Apache-2.0/MIT); texts in `skills/third-party/_licenses/` |

[ATTRIBUTION.md](ATTRIBUTION.md) records authorship and provenance for every
item, and [docs/SAFETY-AND-LICENSES.md](docs/SAFETY-AND-LICENSES.md) covers the
safety boundaries. Upstream copyright notices are never removed.

## Security

A dedicated Security & AppSec division now lives in this collection:

- Original skills: `project-security-audit`, `agent-skill-security-audit`.
- Security rule module: `instructions/modules/security.md`.
- Documentation and findings: `docs/security/` (`README.md`, `TOOLING.md`,
  `AUDIT-METHODOLOGY.md`, `TOOLING.md`).
- Curated third-party tooling (link-only): NVIDIA SkillSpector, NVIDIA
  SkillEvaluator, Semgrep, Trivy, Gitleaks, OSV-Scanner, Trail of Bits skills,
  Microsoft Security Skills. See `docs/security/TOOLING.md`.
- SkillSpector OpenCode extension installed globally (`~/.config/opencode/.opencode/`).
- Third-party skills are either bundled with provenance under `skills/third-party/` or link-only.

Reusable verification prompt (quick mode) and autonomous audit-and-hardening
prompt: `prompts/system/security-audit-hardening.md`.

## Complete file index

Every first-party tracked file in this repository, with a one-line description.
Bundled third-party files stay grouped under
[`skills/third-party/`](skills/third-party/README.md) with their upstream
licenses; they are not repeated here. This is
the authoritative map when reading the repo directly (for example in ChatGPT):
follow the link, read the `description` in frontmatter or the first heading,
then read the body. Generated outputs are marked as such.

### Root files

| File | What it is |
|------|------------|
| [`.gitignore`](.gitignore) | Ignored local/generated paths |
| [`AGENTS-combined.md`](AGENTS-combined.md) | Single-file variant of the agent rules |
| [`AGENTS.md`](AGENTS.md) | Modular agent rules entry point and task routing |
| [`ATTRIBUTION.md`](ATTRIBUTION.md) | Authorship, counts and licensing summary |
| [`LICENSE`](LICENSE) | Root MIT license for original content |
| [`SECURITY.md`](SECURITY.md) | Security policy and reporting |
| [`README.md`](README.md) | This overview, navigation and complete file index |

### GitHub automation and templates

| File | What it is |
|------|------------|
| [`.github/CODEOWNERS`](.github/CODEOWNERS) | Review ownership rules |
| [`.github/FUNDING.yml`](.github/FUNDING.yml) | Sponsorship links |
| [`.github/ISSUE_TEMPLATE/bug_report.md`](.github/ISSUE_TEMPLATE/bug_report.md) | Bug report template |
| [`.github/ISSUE_TEMPLATE/feature_request.md`](.github/ISSUE_TEMPLATE/feature_request.md) | Feature request template |
| [`.github/ISSUE_TEMPLATE/skill_submission.md`](.github/ISSUE_TEMPLATE/skill_submission.md) | Skill submission template |
| [`.github/PULL_REQUEST_TEMPLATE.md`](.github/PULL_REQUEST_TEMPLATE.md) | Pull request template |
| [`.github/dependabot.yml`](.github/dependabot.yml) | Weekly pip dependency update configuration |
| [`.github/workflows/link-check.yml`](.github/workflows/link-check.yml) | Monthly external link-check workflow |
| [`.github/workflows/skills-tooling.yml`](.github/workflows/skills-tooling.yml) | Push/PR validation workflow (test, sync, collection, validate, index, links) |

### Catalog

| File | What it is |
|------|------------|
| [`catalog/README.md`](catalog/README.md) | Catalog structure and counts |
| [`catalog/links/README.md`](catalog/links/README.md) | Provenance and verification note for URL lists |
| [`catalog/items.json`](catalog/items.json) | Machine-readable catalog of all 284 skill records |
| [`catalog/links/pinned-links.txt`](catalog/links/pinned-links.txt) | Authoritative pinned commit/release URLs (45) |
| [`catalog/links/skill-links.txt`](catalog/links/skill-links.txt) | Authoritative stable-branch external URLs (205) |

### Documentation

| File | What it is |
|------|------------|
| [`docs/CATEGORY_INDEX.md`](docs/CATEGORY_INDEX.md) | Category Index |
| [`docs/CONTRIBUTING.md`](docs/CONTRIBUTING.md) | Contributing Guide |
| [`docs/HELPFUL-WEBSITES.md`](docs/HELPFUL-WEBSITES.md) | Helpful Websites |
| [`docs/INSTALL.md`](docs/INSTALL.md) | Installation and Usage |
| [`docs/LOCAL-MCP-AND-CONNECTORS.md`](docs/LOCAL-MCP-AND-CONNECTORS.md) | Local MCP Servers and Connectors |
| [`docs/UI-UX-RESOURCES.md`](docs/UI-UX-RESOURCES.md) | UI/UX and Mobile Design Resources |
| [`docs/UI-TESTING-QUICK-REFERENCE.md`](docs/UI-TESTING-QUICK-REFERENCE.md) | UI Testing Quick Reference |
| [`docs/security/README.md`](docs/security/README.md) | Security architecture overview |
| [`docs/SAFETY-AND-LICENSES.md`](docs/SAFETY-AND-LICENSES.md) | Safety and Licenses |
| [`docs/SKILL_SPEC.md`](docs/SKILL_SPEC.md) | Skill Specification — How to Write Skills |
| [`docs/THIRD-PARTY-LICENSES.md`](docs/THIRD-PARTY-LICENSES.md) | Third-Party Licenses and Notices |

### Documentation / security

| File | What it is |
|------|------------|
| [`docs/security/AUDIT-METHODOLOGY.md`](docs/security/AUDIT-METHODOLOGY.md) | Audit Methodology |
| [`docs/security/TOOLING.md`](docs/security/TOOLING.md) | Security Tooling |

### Documentation / templates

| File | What it is |
|------|------------|
| [`docs/templates/DECISIONS.md`](docs/templates/DECISIONS.md) | Decisions |
| [`docs/templates/HANDOFF.md`](docs/templates/HANDOFF.md) | Session Handoff |
| [`docs/templates/PLAN.md`](docs/templates/PLAN.md) | Plan |
| [`docs/templates/PROJECT.md`](docs/templates/PROJECT.md) | Project |
| [`docs/templates/SKILL-TEMPLATE.md`](docs/templates/SKILL-TEMPLATE.md) | SKILL.md template for new original skills. |
| [`docs/templates/SOURCES.md`](docs/templates/SOURCES.md) | Sources |

### Instructions — modules

| File | What it is |
|------|------------|
| [`instructions/modules/coding.md`](instructions/modules/coding.md) | Coding Rules |
| [`instructions/modules/debugging.md`](instructions/modules/debugging.md) | Debugging Rules |
| [`instructions/modules/documents.md`](instructions/modules/documents.md) | Document and OCR Rules |
| [`instructions/modules/engineering-3d.md`](instructions/modules/engineering-3d.md) | Engineering and 3D Rules |
| [`instructions/modules/frontend.md`](instructions/modules/frontend.md) | Frontend Rules |
| [`instructions/modules/investing.md`](instructions/modules/investing.md) | Investment Research Rules |
| [`instructions/modules/local-ai-infra.md`](instructions/modules/local-ai-infra.md) | Local AI and Infrastructure Rules |
| [`instructions/modules/planning.md`](instructions/modules/planning.md) | Planning Rules |
| [`instructions/modules/research-learning.md`](instructions/modules/research-learning.md) | Research and Learning Rules |
| [`instructions/modules/security.md`](instructions/modules/security.md) | Security Rules |
| [`instructions/modules/testing.md`](instructions/modules/testing.md) | Testing Rules |

### Instructions — profiles

| File | What it is |
|------|------------|
| [`instructions/profiles/coding-agent.md`](instructions/profiles/coding-agent.md) | Agent Operating Rules |
| [`instructions/profiles/debugging-agent.md`](instructions/profiles/debugging-agent.md) | Agent Operating Rules |
| [`instructions/profiles/document-agent.md`](instructions/profiles/document-agent.md) | Agent Operating Rules |
| [`instructions/profiles/engineering-agent.md`](instructions/profiles/engineering-agent.md) | Agent Operating Rules |
| [`instructions/profiles/frontend-agent.md`](instructions/profiles/frontend-agent.md) | Agent Operating Rules |
| [`instructions/profiles/investing-agent.md`](instructions/profiles/investing-agent.md) | Agent Operating Rules |
| [`instructions/profiles/local-ai-agent.md`](instructions/profiles/local-ai-agent.md) | Agent Operating Rules |
| [`instructions/profiles/planning-agent.md`](instructions/profiles/planning-agent.md) | Agent Operating Rules |
| [`instructions/profiles/research-agent.md`](instructions/profiles/research-agent.md) | Agent Operating Rules |

### Instructions — OpenCode template

| File | What it is |
|------|------------|
| [`instructions/opencode/README.md`](instructions/opencode/README.md) | Modular template and skill list for OpenCode |
| [`instructions/opencode/project-template/AGENTS.md`](instructions/opencode/project-template/AGENTS.md) | Agent Operating Rules |
| [`instructions/opencode/project-template/agent-rules/coding.md`](instructions/opencode/project-template/agent-rules/coding.md) | Coding Rules |
| [`instructions/opencode/project-template/agent-rules/debugging.md`](instructions/opencode/project-template/agent-rules/debugging.md) | Debugging Rules |
| [`instructions/opencode/project-template/agent-rules/documents.md`](instructions/opencode/project-template/agent-rules/documents.md) | Document and OCR Rules |
| [`instructions/opencode/project-template/agent-rules/engineering-3d.md`](instructions/opencode/project-template/agent-rules/engineering-3d.md) | Engineering and 3D Rules |
| [`instructions/opencode/project-template/agent-rules/frontend.md`](instructions/opencode/project-template/agent-rules/frontend.md) | Frontend Rules |
| [`instructions/opencode/project-template/agent-rules/investing.md`](instructions/opencode/project-template/agent-rules/investing.md) | Investment Research Rules |
| [`instructions/opencode/project-template/agent-rules/local-ai-infra.md`](instructions/opencode/project-template/agent-rules/local-ai-infra.md) | Local AI and Infrastructure Rules |
| [`instructions/opencode/project-template/agent-rules/planning.md`](instructions/opencode/project-template/agent-rules/planning.md) | Planning Rules |
| [`instructions/opencode/project-template/agent-rules/research-learning.md`](instructions/opencode/project-template/agent-rules/research-learning.md) | Research and Learning Rules |
| [`instructions/opencode/project-template/agent-rules/security.md`](instructions/opencode/project-template/agent-rules/security.md) | Security Rules |
| [`instructions/opencode/project-template/agent-rules/testing.md`](instructions/opencode/project-template/agent-rules/testing.md) | Testing Rules |

### Prompts — system

| File | What it is |
|------|------------|
| [`prompts/system/cad.md`](prompts/system/cad.md) | CAD / 3D Printing Copywriter Instructions |
| [`prompts/system/coding.md`](prompts/system/coding.md) | Coding AI Instructions |
| [`prompts/system/combined-personas.md`](prompts/system/combined-personas.md) | Combined Personas System Prompt |
| [`prompts/system/deep-research-writing-long.md`](prompts/system/deep-research-writing-long.md) | SYSTEM PROMPT — DEEP RESEARCH, ACADEMIC WRITING & COMPLEX PROJECTS (v2.3) |
| [`prompts/system/desloppify-quality-loop.md`](prompts/system/desloppify-quality-loop.md) | Desloppify Quality Loop |
| [`prompts/system/frontend-design-resources.md`](prompts/system/frontend-design-resources.md) | Frontend Design Resources — Helpful Websites |
| [`prompts/system/full-testing-security-execution.md`](prompts/system/full-testing-security-execution.md) | Full Testing & Security Execution Prompt |
| [`prompts/system/general.md`](prompts/system/general.md) | General AI Instructions |
| [`prompts/system/opendesign-ui-code-audit.md`](prompts/system/opendesign-ui-code-audit.md) | OpenDesign: UI and Code Audit |
| [`prompts/system/overnight-handoff.md`](prompts/system/overnight-handoff.md) | Overnight Handoff — unattended continuation prompt |
| [`prompts/system/overnight-full-maintenance.md`](prompts/system/overnight-full-maintenance.md) | Overnight Full Maintenance — one prompt for cleanup, desloppify, tests, UI polish and plugin updates |
| [`prompts/system/repository-cleanup-audit.md`](prompts/system/repository-cleanup-audit.md) | Repository Cleanup & Quality Audit |
| [`prompts/system/repository-hygiene.md`](prompts/system/repository-hygiene.md) | Repository Hygiene |
| [`prompts/system/security-audit-hardening.md`](prompts/system/security-audit-hardening.md) | Autonomous Application Security Audit & Hardening |
| [`prompts/system/testing-suite-on-demand.md`](prompts/system/testing-suite-on-demand.md) | Testing Suite On Demand — ephemeral install, run, clean up |
| [`prompts/system/trading.md`](prompts/system/trading.md) | Algorithmic Trading System Prompt |
| [`prompts/system/unified-ui-testing-strategy.md`](prompts/system/unified-ui-testing-strategy.md) | Unified UI Testing Strategy — Master System Prompt |

### Prompts — personas

| File | What it is |
|------|------------|
| [`prompts/personas/adrian-investor.md`](prompts/personas/adrian-investor.md) | Adrian — Chief Investment Officer |
| [`prompts/personas/atlas-architect.md`](prompts/personas/atlas-architect.md) | Atlas — Systems Architect |
| [`prompts/personas/bruno-coder.md`](prompts/personas/bruno-coder.md) | Bruno — Senior Software Engineer |
| [`prompts/personas/elias-writer.md`](prompts/personas/elias-writer.md) | Elias — Technical Writer |
| [`prompts/personas/jayce-generalist-expanded.md`](prompts/personas/jayce-generalist-expanded.md) | Jayce — Generalist (Expanded) |
| [`prompts/personas/jayce-generalist.md`](prompts/personas/jayce-generalist.md) | Jayce — Generalist |
| [`prompts/personas/jericho-chef.md`](prompts/personas/jericho-chef.md) | Jericho — Personal Chef |
| [`prompts/personas/marcus-advisor.md`](prompts/personas/marcus-advisor.md) | Marcus — Decision Advisor |
| [`prompts/personas/orion-researcher.md`](prompts/personas/orion-researcher.md) | Orion — Research Analyst |
| [`prompts/personas/victor-thinker.md`](prompts/personas/victor-thinker.md) | Victor — Strategic Challenger |

### Prompts — image

| File | What it is |
|------|------------|
| [`prompts/image/restoration-coloring.md`](prompts/image/restoration-coloring.md) | Perform a complete restoration of this black-and-white photo. Remove all damage including stains, cracks, and fading. Enhance the clarity and resoluti |
| [`prompts/image/upscale-basic.md`](prompts/image/upscale-basic.md) | Image Upscale Prompt — Basic |
| [`prompts/image/upscale-portrait.md`](prompts/image/upscale-portrait.md) | Image Upscale Prompt — Portrait |
| [`prompts/image/upscale-translate.md`](prompts/image/upscale-translate.md) | Image Upscale + Translate Prompt |

### Developer tooling

| File | What it is |
|------|------------|
| [`scripts/README.md`](scripts/README.md) | Developer tooling overview and commands |
| [`scripts/check-links.py`](scripts/check-links.py) | Compatibility wrapper for `check_links.py`. |
| [`scripts/check_links.py`](scripts/check_links.py) | Check availability of the external skill URLs. |
| [`scripts/check-markdown-links.py`](scripts/check-markdown-links.py) | Compatibility wrapper for `check_markdown_links.py`. |
| [`scripts/check_markdown_links.py`](scripts/check_markdown_links.py) | Check that relative Markdown links in the repository point to existing files. |
| [`scripts/check-sync.py`](scripts/check-sync.py) | Compatibility wrapper for `check_sync.py`. |
| [`scripts/check_sync.py`](scripts/check_sync.py) | Check that duplicated rule copies have not drifted. |
| [`scripts/git-export-path.ps1`](scripts/git-export-path.ps1) | Export one folder from a git clone without checking out the work tree (skips paths invalid on Windows). |
| [`scripts/install-skills.ps1`](scripts/install-skills.ps1) | Install or remove the original skills in an OpenCode skills directory (PowerShell). |
| [`scripts/install-skills.sh`](scripts/install-skills.sh) | Install or remove the original skills in an OpenCode skills directory. |
| [`scripts/requirements.txt`](scripts/requirements.txt) | Python dependency for validation scripts (PyYAML) |
| [`scripts/setup-ui-testing.ps1`](scripts/setup-ui-testing.ps1) | Scaffold unified UI testing infrastructure (Windows/PowerShell). |
| [`scripts/setup-ui-testing.sh`](scripts/setup-ui-testing.sh) | Scaffold unified UI testing infrastructure (Linux/macOS). |
| [`scripts/sync-skills.ps1`](scripts/sync-skills.ps1) | Install missing collection skills and recreate directory junctions (PowerShell 5.1+). |
| [`scripts/testing-suite-on-demand.sh`](scripts/testing-suite-on-demand.sh) | Install what a test run needs into a throwaway sandbox, run it, then remove everything (web/android/ios/security). |
| [`scripts/_shared.py`](scripts/_shared.py) | Shared author, link-file and repository-root constants for the scripts. |
| [`scripts/test_sync_tools.py`](scripts/test_sync_tools.py) | Unit tests for the sync pipeline helpers and pure functions. |
| [`scripts/test_import_smoke.py`](scripts/test_import_smoke.py) | Import smoke tests for the skills tooling modules. |
| [`scripts/test_script_units.py`](scripts/test_script_units.py) | Unit tests for the skills tooling modules. |
| [`scripts/test_skills_tooling.py`](scripts/test_skills_tooling.py) | Focused regression tests for the skills tooling. |
| [`scripts/update-category-index.py`](scripts/update-category-index.py) | Compatibility wrapper for `update_category_index.py`. |
| [`scripts/update_category_index.py`](scripts/update_category_index.py) | Regenerate `docs/CATEGORY_INDEX.md` and the generated count blocks. |
| [`scripts/validate-frontmatter.py`](scripts/validate-frontmatter.py) | Compatibility wrapper for `validate_frontmatter.py`. |
| [`scripts/validate_frontmatter.py`](scripts/validate_frontmatter.py) | Validate SKILL.md frontmatter across the collection's skill roots. |

### Original skill support files

| File | What it is |
|------|------------|
| [`skills/original/local-llm-optimization/references/inference-tuning.md`](skills/original/local-llm-optimization/references/inference-tuning.md) | Local inference tuning reference (KV cache math, quantization, offload). |
| [`skills/original/local-llm-optimization/templates/Modelfile`](skills/original/local-llm-optimization/templates/Modelfile) | Ollama Modelfile template for a local assistant. |
| [`skills/original/local-llm-optimization/templates/system-prompt.md`](skills/original/local-llm-optimization/templates/system-prompt.md) | System prompts for small local models. |
| [`skills/original/low-memory-app-architecture/references/framework-selection.md`](skills/original/low-memory-app-architecture/references/framework-selection.md) | Desktop and mobile UI framework selection reference. |
| [`skills/original/low-memory-app-architecture/scripts/measure-process.ps1`](skills/original/low-memory-app-architecture/scripts/measure-process.ps1) | Read-only process memory/CPU sampler. |
| [`skills/original/pc-hardware-tuning/references/app-usage.md`](skills/original/pc-hardware-tuning/references/app-usage.md) | Per-app tuning usage and rollback notes. |
| [`skills/original/pc-hardware-tuning/references/optimization-rules.md`](skills/original/pc-hardware-tuning/references/optimization-rules.md) | Optimization rules, capability matrix and tuning playbooks. |
| [`skills/original/pc-hardware-tuning/references/tool-matrix.md`](skills/original/pc-hardware-tuning/references/tool-matrix.md) | Hardware monitoring and tuning tool matrix. |
| [`skills/original/pc-hardware-tuning/scripts/hardware-inventory.ps1`](skills/original/pc-hardware-tuning/scripts/hardware-inventory.ps1) | Read-only hardware and system inventory. |
| [`skills/original/system-maintenance-repair/references/android-maintenance.md`](skills/original/system-maintenance-repair/references/android-maintenance.md) | Android maintenance reference. |
| [`skills/original/system-maintenance-repair/references/windows-repair.md`](skills/original/system-maintenance-repair/references/windows-repair.md) | Windows repair reference. |
| [`skills/original/system-maintenance-repair/scripts/windows-health-check.ps1`](skills/original/system-maintenance-repair/scripts/windows-health-check.ps1) | Read-only Windows health report. |
| [`skills/original/system-maintenance-repair/scripts/windows-safe-cleanup.ps1`](skills/original/system-maintenance-repair/scripts/windows-safe-cleanup.ps1) | Conservative Windows cache/temp cleanup with a dry run by default. |
| [`skills/original/ui-ux-design-router/references/android-ui-skills.md`](skills/original/ui-ux-design-router/references/android-ui-skills.md) | Android UI/UX skill map. |
| [`skills/original/ui-ux-design-router/references/desktop-web-ui-skills.md`](skills/original/ui-ux-design-router/references/desktop-web-ui-skills.md) | Desktop and web UI/UX skill map. |
| [`skills/original/ui-ux-design-router/references/shared-craft-skills.md`](skills/original/ui-ux-design-router/references/shared-craft-skills.md) | Shared motion, visual quality, accessibility and writing skill map. |
| [`skills/original/windows-performance-diagnostics/scripts/collect-baseline.ps1`](skills/original/windows-performance-diagnostics/scripts/collect-baseline.ps1) | Read-only Windows performance baseline collector. |

### Skills index and third-party provenance

| File | What it is |
|------|------------|
| [`skills/AGENT-NAVIGATION.md`](skills/AGENT-NAVIGATION.md) | Agent Navigation - Skills Without Installation |
| [`skills/README.md`](skills/README.md) | Skills overview and install instructions |
| [`skills/original/agent-operating-rules/SKILL.md`](skills/original/agent-operating-rules/SKILL.md) | Project operating rules: evidence-first work, root-cause fixes, consent-gated git, coverage checklists, test discipline. |
| [`skills/original/agent-skill-security-audit/SKILL.md`](skills/original/agent-skill-security-audit/SKILL.md) | Audit AI skills/plugins/MCP for prompt injection, perms, exfil, supply-chain. Static only. |
| [`skills/original/beyond-vibe-coding-autonomous-development/SKILL.md`](skills/original/beyond-vibe-coding-autonomous-development/SKILL.md) | AI-era software development: intent-driven workflows, prompting, the 70% problem, review/refinement, prototyping, autonomous agents, production readin |
| [`skills/original/book-to-skill/SKILL.md`](skills/original/book-to-skill/SKILL.md) | Convert a book or article into a reusable skill using AI and web data. |
| [`skills/original/create-individual-calendar-events-from-earnings-dates-list/SKILL.md`](skills/original/create-individual-calendar-events-from-earnings-dates-list/SKILL.md) | Create individual calendar events from an earnings dates list, one event per ticker with company name and reminder. |
| [`skills/original/detailed-source-rewrite-guide/SKILL.md`](skills/original/detailed-source-rewrite-guide/SKILL.md) | Rewrite a source document (e.g., article, research paper) into a structured, step-by-step guide using AI. |
| [`skills/original/document-editing-general/SKILL.md`](skills/original/document-editing-general/SKILL.md) | General-purpose skill for creating, reading, editing and managing documents (markdown, text, code, etc.) in an editor panel. |
| [`skills/original/ds-note-formatter/SKILL.md`](skills/original/ds-note-formatter/SKILL.md) | Format content for Synology DS Note / Note Station so it pastes cleanly and preserves structure, readability and checklist usability. |
| [`skills/original/enable-wake-on-lan-and-auto-shutdown-on-network-loss-for-ras/SKILL.md`](skills/original/enable-wake-on-lan-and-auto-shutdown-on-network-loss-for-ras/SKILL.md) | Enable Wake-on-LAN and auto-shutdown on network loss for Raspberry Pi. |
| [`skills/original/fix-inconclusive-skills/SKILL.md`](skills/original/fix-inconclusive-skills/SKILL.md) | Identify and fix skills marked as inconclusive due to missing tools or other issues. |
| [`skills/original/focus-my-energy/SKILL.md`](skills/original/focus-my-energy/SKILL.md) | Prioritize tasks by cognitive demand and recommend one action matched to current energy. Use when asked what to do next, tired/overwhelmed, or setting |
| [`skills/original/frontend-design-resources/SKILL.md`](skills/original/frontend-design-resources/SKILL.md) | React UI references: animated components/backgrounds from React Bits; 12k+ shadcn/Tailwind components, templates and themes from 21st.dev. |
| [`skills/original/generate-findings-report-from-pipeline-logs/SKILL.md`](skills/original/generate-findings-report-from-pipeline-logs/SKILL.md) | Verify that all expected sections and data are present in generated files by comparing logs and output artifacts, and summarize discrepancies. |
| [`skills/original/generate-fresh-ideas/SKILL.md`](skills/original/generate-fresh-ideas/SKILL.md) | Remix articles/posts/briefs/notes into 5 distinct content angles (Contrarian, Personal Story, Data, Playbook, What They Missed). Not for summaries, vo |
| [`skills/original/get-more-perspectives/SKILL.md`](skills/original/get-more-perspectives/SKILL.md) | Stress-test a decision across 5 advisor lenses (Operator, Skeptic, Visionary, Customer, Finance) with vote split and verdict. Not for Q&A, remixes, me |
| [`skills/original/github-code-documentation/SKILL.md`](skills/original/github-code-documentation/SKILL.md) | Skill for creating detailed descriptions and high-quality README.md files for scripts and programs intended for GitHub upload, push and commit. Includ |
| [`skills/original/lenswright/SKILL.md`](skills/original/lenswright/SKILL.md) | Operate Lenswright, a local OpenAI-compatible AI server on PC and Android: images, OCR, VLM, audio, FFmpeg, models, jobs. Port 8101. |
| [`skills/original/local-llm-optimization/SKILL.md`](skills/original/local-llm-optimization/SKILL.md) | Use when running or tuning local LLMs (LM Studio, Ollama, llama.cpp): VRAM/KV cache, quantization, GPU offload, speed, or better answers without a bigger model. |
| [`skills/original/low-memory-app-architecture/SKILL.md`](skills/original/low-memory-app-architecture/SKILL.md) | Use when choosing a UI stack or cutting an app's RAM, startup time, CPU or size: Tauri vs Electron, Slint, egui, Rust profiling, measurement. |
| [`skills/original/match-my-writing-style/SKILL.md`](skills/original/match-my-writing-style/SKILL.md) | Draft/reply/rewrite in the user's voice by inferring tone, greetings, sign-offs and registers from sent Gmail and Docs. Also builds a Voice Card. Not  |
| [`skills/original/pc-hardware-tuning/SKILL.md`](skills/original/pc-hardware-tuning/SKILL.md) | Tune or diagnose PC hardware: undervolt, overclock, power limits, fan curves, thermals, stability. Audit first, change one variable, validate, roll back. |
| [`skills/original/pen-testing/SKILL.md`](skills/original/pen-testing/SKILL.md) | Authorized penetration testing: scoping, recon, scanning, controlled testing, reporting. Refuses targets without written approval. |
| [`skills/original/prep-for-meetings/SKILL.md`](skills/original/prep-for-meetings/SKILL.md) | Prep for a meeting/1:1: scan Calendar, Gmail, Docs, Tasks for what you owe and need to know; deliver a 30-second glance card + TL;DR (Must Do, Must Kn |
| [`skills/original/project-security-audit/SKILL.md`](skills/original/project-security-audit/SKILL.md) | Security audit for repos: detect stack, run scanners, manual reasoning, structured findings. Read-only. |
| [`skills/original/repository-hygiene/SKILL.md`](skills/original/repository-hygiene/SKILL.md) | Clean a repository, prepare a commit, remove temporary/generated files and ad-hoc fix scripts. |
| [`skills/original/system-maintenance-repair/SKILL.md`](skills/original/system-maintenance-repair/SKILL.md) | Clean, repair or troubleshoot a Windows PC or Android phone: temp cleanup, disk space, DISM/SFC, boot/update repair, BSOD triage, ADB storage and battery. |
| [`skills/original/testing-skills/SKILL.md`](skills/original/testing-skills/SKILL.md) | Test skills that enforce discipline, compliance and verification using pressure scenarios and rationalization tables. |
| [`skills/original/ticktick-tasks/SKILL.md`](skills/original/ticktick-tasks/SKILL.md) | Manage TickTick tasks, projects, tags, habits, comments and focus through a connected MCP server. |
| [`skills/original/ui-ux-design-router/SKILL.md`](skills/original/ui-ux-design-router/SKILL.md) | Route a UI/UX task on Android, desktop or web to the right design, motion, accessibility and review skills instead of stacking overlapping ones. |
| [`skills/original/universal-listing-template/SKILL.md`](skills/original/universal-listing-template/SKILL.md) | Generate structured lists (TODO lists, inventory, tables) using AI and file operations. |
| [`skills/original/webapp-security-testing-stack/SKILL.md`](skills/original/webapp-security-testing-stack/SKILL.md) | Authorized web app security testing stack - XBOW + PentestGPT offensive testing with HAProxy, CrowdSec and OWASP CRS WAF defense-in-depth. |
| [`skills/original/windows-performance-diagnostics/SKILL.md`](skills/original/windows-performance-diagnostics/SKILL.md) | Diagnose a slow Windows PC: gather read-only evidence from processes, startup, drivers, ETW and event logs before tuning RAM, CPU or disk. |
| [`skills/original/write-research-projects/SKILL.md`](skills/original/write-research-projects/SKILL.md) | Deep research, academic writing, source verification, hardware/software design, experiments, presentations, multi-AI workflows. |
| [`skills/original/write-research-projects/references/ai-collaboration.md`](skills/original/write-research-projects/references/ai-collaboration.md) | Cooperation with AI Agents |
| [`skills/original/write-research-projects/references/engineering-hardware.md`](skills/original/write-research-projects/references/engineering-hardware.md) | Engineering and Hardware |
| [`skills/original/write-research-projects/references/experiments-data.md`](skills/original/write-research-projects/references/experiments-data.md) | Quantitative Work and Data |
| [`skills/original/write-research-projects/references/presentation.md`](skills/original/write-research-projects/references/presentation.md) | Presentation and Defense |
| [`skills/original/write-research-projects/references/software-embedded.md`](skills/original/write-research-projects/references/software-embedded.md) | Software and Embedded Systems |
| [`skills/original/yfinance-ai/SKILL.md`](skills/original/yfinance-ai/SKILL.md) | World-class AI-powered Yahoo Finance integration: 56+ tools for stocks, crypto, forex, commodities and ETFs. |

### Shared collection and machine evidence

| File | What it is |
|------|------------|
| [`sync/README.md`](sync/README.md) | How to apply the shared collection to a computer |
| [`sync/CINDY-INSTALL.md`](sync/CINDY-INSTALL.md) | Cindy installation notes |
| [`sync/UPDATE.md`](sync/UPDATE.md) | Procedure for updating the shared collection |
| [`sync/_common.py`](sync/_common.py) | Shared roots, JSON loader, CRLF hash and catalog-source translation for the sync pipeline. |
| [`sync/build-collection.py`](sync/build-collection.py) | Compatibility wrapper for `build_collection.py`. |
| [`sync/build_collection.py`](sync/build_collection.py) | Build the one shared collection from every machine snapshot. |
| [`sync/cindy-plugins.json`](sync/cindy-plugins.json) | Cindy plugin marketplace checklist per device |
| [`sync/collection.json`](sync/collection.json) | Generated shared collection of all skills and plugins |
| [`sync/generate-manifest.py`](sync/generate-manifest.py) | Compatibility wrapper for `generate_manifest.py`. |
| [`sync/generate_manifest.py`](sync/generate_manifest.py) | Record this computer's installed skills as evidence for the collection. |
| [`sync/manifest.json`](sync/manifest.json) | Generated install manifest consumed by sync-skills.ps1 |
| [`sync/optional.json`](sync/optional.json) | Skills kept in catalog but disabled for installation |
| [`sync/prune-optional.py`](sync/prune-optional.py) | Compatibility wrapper for `prune_optional.py`. |
| [`sync/prune_optional.py`](sync/prune_optional.py) | Move disabled skills out of every agent root. |
| [`sync/unresolved.md`](sync/unresolved.md) | Generated list of skills without a verified upstream |
| [`sync/verify-installed.py`](sync/verify-installed.py) | Compatibility wrapper for `verify_installed.py`. |
| [`sync/verify_installed.py`](sync/verify_installed.py) | Check that every installed skill matches the version recorded in the collection. |

### Shared collection and machine evidence / machines

| File | What it is |
|------|------------|
| [`sync/machines/dracievajko.json`](sync/machines/dracievajko.json) | Evidence snapshot: machine dracievajko |
| [`sync/machines/randall.json`](sync/machines/randall.json) | Evidence snapshot: machine randall |

## Related repositories

- [OpenCode](https://github.com/anomalyco/opencode) - the agent this collection targets first
- [Superpowers](https://github.com/obra/superpowers) - upstream skill framework referenced here
- [Odysseus](https://github.com/DracieVajko/odysseus) - consume the plain URL lists directly

---

Maintained by [@DracieVajko](https://github.com/DracieVajko).

---

## Support this work

If you find this project useful, consider supporting its ongoing development, maintenance, and improvements.

[![Sponsor](https://img.shields.io/badge/Sponsor-GitHub-ea4aaa?logo=github)](https://github.com/sponsors/DracieVajko)
