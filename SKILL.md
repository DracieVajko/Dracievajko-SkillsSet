---
name: dracievajko-skillset
description: Navigate and extend a curated collection of AI agent skills, system prompts, personas, agent rules and workflows - find the right skill for a task, install it into a harness, or add and validate a new one. Use when the user asks for a skill, a persona, agent rules, or wants to install or contribute one.
---

# Dracievajko AI Agent Collection

Plain Markdown and Python: skills, system prompts, personas, agent rules and
workflows, tested on Odysseus, Cindy, OpenCode and OpenDesign. No runtime, no
service, no dependency to trust - you copy what you need.

`master` is the source of truth: there are no releases or tags.

## Layout

| Path | What it holds |
|---|---|
| `skills/` | Installable skills (`SKILL.md` + optional scripts), original and third-party |
| `instructions/` | Agent rules; `modules/` is the source, `opencode/project-template/agent-rules/` a synchronized copy |
| `profiles/` | Platform profiles |
| `catalog/` | Generated index |
| `sync/` | Machine sync state |
| `scripts/` | Tooling: install, link checks, sync check, catalog update |

## When to use

- "Do you have a skill for X?" - search `skills/` first, then the catalog.
- The user wants a skill installed into their harness.
- The user wants to add or fix a skill in the collection.

## Common commands

```bash
python scripts/check_sync.py                 # modules vs template copies, profiles, routing tables
python scripts/check_markdown_links.py       # dead links in the docs
python scripts/update_category_index.py     # regenerate the catalog
./scripts/install-skills.sh                 # install into a harness (see script for targets)
```

`check_sync.py` must stay green: the agent-rule modules are copied into the
project template, and the copies must be identical.

## Cautions

- Original and third-party skills live in separate categories - never mix them.
- Do not edit the copied `agent-rules/` by hand: edit `instructions/modules/` and
  let the sync script propagate it.
