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
| Skill format specification | [docs/SKILL_SPEC.md](docs/SKILL_SPEC.md) |
| Open improvement backlog | [docs/SKILL-QUALITY-REVIEW.md](docs/SKILL-QUALITY-REVIEW.md) |

## What this repository is

Three kinds of content live here, and they are **never** the same category:

1. **Original content** - skills, prompts, personas, rules and tooling written
   and maintained here. MIT licensed.
2. **External skills referenced by URL** - upstream skills you can open and
   install yourself. No content is copied; their licenses stay with their
   authors.
3. **Third-party skills physically bundled** - a small, explicit set of
   upstream skills copied into `skills/third-party/`, each with its upstream
   copyright notice and license text preserved.

Read [docs/THIRD-PARTY-LICENSES.md](docs/THIRD-PARTY-LICENSES.md) before
copying anything from this repository into your own project.

## Platforms I use and test

| Platform | How it consumes this collection |
|----------|---------------------------------|
| **OpenCode** | `scripts/install-skills.ps1` copies `skills/original/` into `~/.config/opencode/skills/`; `scripts/sync-skills.ps1` applies the shared collection from `sync/manifest.json`. |
| **Cindy** | Reads `~/.agents/skills/`. The repository keeps one installed copy there and mirrors it with directory junctions; Cindy's four built-in skills are managed by the app and never copied. |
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
| Original skills | 25 | `skills/original/` - authored and maintained here |
| Bundled third-party skills | 0 | `skills/third-party/` - local copies of upstream `SKILL.md` files |
| External link-only skills | 250 | referenced by URL; no content copied |
| Stable-branch links | 205 | `catalog/links/skill-links.txt` |
| Pinned links | 45 | `catalog/links/pinned-links.txt` |
| Catalog records | 275 | `catalog/items.json` |
| System prompts | 12 | `prompts/system/` |
| Personas | 10 | `prompts/personas/` |
| Image prompts | 4 | `prompts/image/` |
| Instruction modules | 11 | `instructions/modules/` |
| Agent profiles | 9 | `instructions/profiles/` |

<!-- counts:end -->

### What you can install

| Content | Install it? | How |
|---------|-------------|-----|
| Original skills | Yes | `scripts/install-skills.ps1` / `scripts/install-skills.sh` |
| Bundled third-party skills | Optional | Copy the folder from `skills/third-party/` |
| External link-only skills | By reference | Open the upstream link and copy it yourself |
| System prompts, personas | Yes | Copy the Markdown file |
| Agent rules and profiles | Yes | Copy `AGENTS.md` + `instructions/`, or `AGENTS-combined.md` |
| Catalog and tooling | Yes | Read `catalog/`, run `scripts/` |

## Machine sync

`sync/` holds one shared collection: every skill and plugin any of my
computers has, described once, so any computer can be brought to the same
state without duplicating skill content. A computer only writes its own
evidence file; the shared files are built from all of them. The current
collection has **118 enabled skills**; `sync/collection.json` is the source of
truth.

| File | Purpose |
|------|---------|
| `sync/collection.json` | **The collection**: every skill and plugin, how it installs, which agents see it, where it was seen, plus coverage gaps and hash drift. |
| `sync/manifest.json` | The same collection in the schema the installer reads. This is the only install manifest, never a per-computer snapshot. |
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
│   ├── items.json               # 275 records: 25 original + 250 link-only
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
│   ├── SKILL-QUALITY-REVIEW.md  # prioritized improvement backlog
│   ├── THIRD-PARTY-LICENSES.md  # upstream licenses of bundled content
│   └── templates/               # project, plan, decisions, handoff, sources
├── instructions/
│   ├── modules/                 # 11 domain rule modules
│   ├── profiles/                # 9 specialized agent profiles
│   └── opencode/                # OpenCode integration + project template
├── prompts/
│   ├── system/                  # 9 system prompts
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
│   ├── original/                # 25 original skills, one folder each
│   └── third-party/             # provenance and license notes; all skills linked, no bodies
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
| [`agent-operating-rules`](skills/original/agent-operating-rules/SKILL.md) | Project operating rules: evidence-first work, root-cause fixes, consent-gated git, coverage checklists, test discipline |
| [`agent-skill-security-audit`](skills/original/agent-skill-security-audit/SKILL.md) | Audit AI skills/plugins/MCP for prompt injection, perms, exfil, supply-chain |
| [`beyond-vibe-coding-autonomous-development`](skills/original/beyond-vibe-coding-autonomous-development/SKILL.md) | AI-era software development: intent-driven workflows, prompting, the 70% problem, review/refinement, prototyping, autonomous ag... |
| [`book-to-skill`](skills/original/book-to-skill/SKILL.md) | Convert a book or article into a reusable skill using AI and web data |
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
| [`lenswright`](skills/original/lenswright/SKILL.md) | Operate Lenswright, a local OpenAI-compatible AI server on PC and Android: images, OCR, VLM, audio, FFmpeg, models, jobs |
| [`match-my-writing-style`](skills/original/match-my-writing-style/SKILL.md) | Draft/reply/rewrite in the user's voice by inferring tone, greetings, sign-offs and registers from sent Gmail and Docs |
| [`pen-testing`](skills/original/pen-testing/SKILL.md) | Authorized penetration testing: scoping, recon, scanning, controlled testing, reporting |
| [`prep-for-meetings`](skills/original/prep-for-meetings/SKILL.md) | Prep for a meeting/1:1: scan Calendar, Gmail, Docs, Tasks for what you owe and need to know; deliver a 30-second glance card +... |
| [`project-security-audit`](skills/original/project-security-audit/SKILL.md) | Security audit for repos: detect stack, run scanners, manual reasoning, structured findings |
| [`repository-hygiene`](skills/original/repository-hygiene/SKILL.md) | Clean a repository, prepare a commit, remove temporary/generated files and ad-hoc fix scripts |
| [`testing-skills`](skills/original/testing-skills/SKILL.md) | Test skills that enforce discipline, compliance and verification using pressure scenarios and rationalization tables |
| [`ticktick-tasks`](skills/original/ticktick-tasks/SKILL.md) | Manage TickTick tasks, projects, tags, habits, comments and focus through a connected MCP server |
| [`universal-listing-template`](skills/original/universal-listing-template/SKILL.md) | Generate structured lists (TODO lists, inventory, tables) using AI and file operations |
| [`write-research-projects`](skills/original/write-research-projects/SKILL.md) | Deep research, academic writing, source verification, hardware/software design, experiments, presentations, multi-AI workflows |
| [`yfinance-ai`](skills/original/yfinance-ai/SKILL.md) | World-class AI-powered Yahoo Finance integration: 56+ tools for stocks, crypto, forex, commodities and ETFs |

### Skills by Task

| Area | Original skills | Personas, prompts and rules |
|------|-----------------|----------------------------|
| **Research** | `write-research-projects`, `detailed-source-rewrite-guide`, `book-to-skill`, `generate-findings-report-from-pipeline-logs` | `orion-researcher` persona; `deep-research-writing-long.md` / `-short.md` prompts; `research-learning` module; `research-agent` profile |
| **Software engineering** | `beyond-vibe-coding-autonomous-development`, `github-code-documentation`, `document-editing-general`, `enable-wake-on-lan-and-auto-shutdown-on-network-loss-for-ras`, `fix-inconclusive-skills` | `bruno-coder` persona; `coding`, `debugging`, `testing` modules; `coding-agent`, `debugging-agent` profiles |
| **Architecture** | `get-more-perspectives` (trade-off stress tests) | `atlas-architect` persona; `planning` module; `planning-agent` profile |
| **Critical thinking** | `get-more-perspectives`, `generate-fresh-ideas` | `victor-thinker` persona; `thinking-frameworks` external skill category |
| **Writing** | `match-my-writing-style`, `detailed-source-rewrite-guide` | `elias-writer` persona |
| **Decision-making** | `get-more-perspectives`, `focus-my-energy` | `marcus-advisor` persona |
| **Security and penetration testing** | `pen-testing`, `agent-skill-security-audit`, `project-security-audit` | `security` module |
| **Frontend / React UI** | `frontend-design-resources` | `frontend` module; `design-taste-frontend` external link |
| **Local AI server** | `lenswright` | `local-ai-infra` module |
| **Repository upkeep** | `repository-hygiene`, `agent-operating-rules`, `testing-skills`, `fix-inconclusive-skills`, `generate-findings-report-from-pipeline-logs` | `repository-hygiene.md` system prompt |

External link-only skills extend these areas - the `deep-research` link for
research, `frontend-design-systems` for frontend work, or the day-trader suite
for trading workflows. The complete external list is in
[docs/CATEGORY_INDEX.md](docs/CATEGORY_INDEX.md).

### What the files are

- **Original skills** use the `SKILL.md` frontmatter convention (`name`,
  `description`, `version`, `author`, `authorship`, `category`). OpenCode reads
  this format directly; the other tested platforms use the routes above.
- **Third-party skills** are link-only references; no upstream `SKILL.md` body
  is stored in this repository. Authorship and licenses stay with upstream.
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

**No bundled third-party bodies** - the six reverse-engineering skills that
were once copied from `zhaoxuya520/reverse-skill` and `morluto/rea` are now
link-only catalog records. `skills/third-party/` keeps provenance and license
notes only, so upstream authorship and licenses stay with their owners; see
[docs/THIRD-PARTY-LICENSES.md](docs/THIRD-PARTY-LICENSES.md).

| Bundled skill | Upstream |
|---------------|----------|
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
- **Bundled third-party skills** live in `skills/third-party/`, keep their
  upstream copyright and license notices, and are limited to the six
  reverse-engineering skills listed above.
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
for UI and code audits and the compact `deep-research-writing-short.md` -
chat personas in `prompts/personas/`, and image prompts in `prompts/image/`.
All plain Markdown - copy them in.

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

The current improvement backlog for existing skills is tracked in
[docs/SKILL-QUALITY-REVIEW.md](docs/SKILL-QUALITY-REVIEW.md).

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

A living list, not a promise of dates. Inputs come from
[docs/SKILL-QUALITY-REVIEW.md](docs/SKILL-QUALITY-REVIEW.md) and everyday use.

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
| Bundled third-party skills | Upstream MIT licenses - [docs/THIRD-PARTY-LICENSES.md](docs/THIRD-PARTY-LICENSES.md) |

[ATTRIBUTION.md](ATTRIBUTION.md) records authorship and provenance for every
item, and [docs/SAFETY-AND-LICENSES.md](docs/SAFETY-AND-LICENSES.md) covers the
safety boundaries. Upstream copyright notices are never removed.

## Security

A dedicated Security & AppSec division now lives in this collection:

- Original skills: `project-security-audit`, `agent-skill-security-audit`.
- Security rule module: `instructions/modules/security.md`.
- Documentation and findings: `docs/security/` (`README.md`, `TOOLING.md`,
  `AUDIT-METHODOLOGY.md`, `SECURITY-REGISTER.md`, `AUDIT-REPORT-2026-12-01.md`,
  `findings/`).
- Curated third-party tooling (link-only): NVIDIA SkillSpector, NVIDIA
  SkillEvaluator, Semgrep, Trivy, Gitleaks, OSV-Scanner, Trail of Bits skills,
  Microsoft Security Skills. See `docs/security/TOOLING.md`.
- SkillSpector OpenCode extension installed globally (`~/.config/opencode/.opencode/`).
- Six bundled third-party copies under `skills/third-party/` are flagged as
  policy conflicts pending migration to link-only references.

Reusable verification prompt: `prompts/system/security-project-verify.md`.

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
