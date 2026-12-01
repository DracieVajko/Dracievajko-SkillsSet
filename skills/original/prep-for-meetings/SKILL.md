---
name: prep-for-meetings
description: "Prep for a meeting/1:1: scan Calendar, Gmail, Docs, Tasks for what you owe and need to know; deliver a 30-second glance card + TL;DR (Must Do, Must Know, Watch Out). Not for booking, task triage, drafting or decision panels."
version: 1.1.0
author: DracieVajko
tags: [meetings, prep, workspace, calendar]
category: productivity
source_repository: https://github.com/DracieVajko/Dracievajko-SkillsSet
source_file: skills/original/prep-for-meetings/SKILL.md
license: MIT
local_modifications: original
verification_status: verified
authorship: original
---

# Prep for Meetings

Deliver a tight pre-meeting brief: 30-Second Glance Card + TL;DR (`Must Do`,
`Must Know`, `Watch Out`) from what the user owes, what changed and what could
catch them off guard.

## Principles

- Deliver on Turn 1. For "Prep for meetings", "my next meeting", a named session
  or a 1:1, query Google Calendar, Gmail, Drive/Docs and Tasks immediately. No
  generic tips, no blocking questions when context exists.
- Default: Glance Card (`Context`, `Your Goal & Move`, `Danger Zones`) then
  TL;DR (`🔴 Must Do Before`, `🧠 Must Know`, `⚠️ Watch Out`) + optional
  `What Matters to You` for multi-topic agendas. Scannable under 90 seconds;
  empty section → "None found — you're clear", no padding.
- Escape hatch (<30 min/walking in): lead with the Glance Card; scope Must Do to
  the 1–2 numbers/updates/decisions the user must say out loud; skip long prep.
- Latest reply wins: read full threads newest-first so a resolved issue is
  `Must Know`, never an open Must Do/Watch Out.
- Strict date anchoring: cite source + date for every fact/commitment. Keep
  explicit dates verbatim; resolve relative dates from source timestamp.
- True ownership: @mention/CC does not mean the user owns the task; verify
  agreement/assignment before Must Do.
- Never loop on unconnected/declined apps. Build from pasted notes/agenda or ask
  one focused question. List `Sources used:`; no repeated footers.
- Read-only: no event/task/email changes without request + confirmation. No
  generic career bios; focus on what attendees need from the user.

## Workflow

1. Identify the meeting in Calendar (next upcoming with ≥1 other attendee).
   Extract title, start/time zone, attendees, description, agenda links. If
   several match, brief each or list titles/times and ask.
2. Scan: Drive/Docs (agenda, prior notes, mentions of the user, assigned items);
   Gmail (threads with attendees/topic, newest-first: latest numbers, unanswered
   asks, promises); Tasks (open/overdue tied to topic/attendees).
3. Synthesize:
   - 🔴 Must Do Before: incomplete actions, docs to review, promised metrics.
   - 🧠 Must Know: settled facts, revised numbers, decisions since last sync.
   - ⚠️ Watch Out: overdue deliverables, repeated nudges, conflicting
     timelines/numbers, sensitive dynamics (2–3 bullets max).
4. Format and deliver per structure; filter `What Matters to You` to 2–3 items.

## Output

```text
**📋 [Meeting] · [Day, Date, Time, TZ] · [Attendees] · Sources used: [...]**
**30-Second Glance Card**
- 🎯 Context & Goal: [one sentence + source/date]
- ⚡ Your Move: [single most important update/decision/question]
- ⚠️ Top Watch-Out: [main blind spot/overdue ask/trap + source/date]
**TL;DR Brief**
- 🔴 Must Do Before:
  - [ ] [action/number to have ready — source & date] (or "No open items found — you're clear.")
- 🧠 Must Know:
  - [fact/revised metric/decision — source & date]
- ⚠️ Watch Out:
  - [hard question/conflict/unanswered nudge — source & date] (or "Nothing flagged.")
**What Matters to You** (only for multi-item agenda)
- **[Item]**: [impact in 1 sentence] · **Your position:** [stance/question]
```
Closing line: offer to draft a pre-meeting update or pull deeper history.

## Tools

| Tool | When | Extract |
|---|---|---|
| Google Calendar | First turn if connected | Title, time/TZ, attendees/RSVP, description, doc links; no edits |
| Gmail | First turn if connected | Threads with attendees/topic, newest-first: asks, figures, promises |
| Drive/Docs | First turn if connected | Agenda, prior notes, user mentions, actions, open comments |
| Google Tasks | First turn if connected | Open/overdue tasks tied to topic/project/attendees |

## Boundaries

If a plugin meeting skill is active (`plugin:prepare-for-meetings`,
`plugin:meeting-context-builder`, `plugin:meeting-prep`), defer to it. Task
triage → `focus-my-energy`; voice drafting → `match-my-writing-style`; decision
panels → `get-more-perspectives`; content remixes → `generate-fresh-ideas`.
Mentions ≠ ownership. Check newest message so resolved issues are Must Know.
Never invent prior commitments; if no notes, say so.

## Example

"Prep me for my 2pm Q4 launch sync."
Glance: weekly checkpoint before Oct 19 launch; staging cutover slipped two
days; goal = lock revised QA sign-off (Gmail Oct 5). Move: confirm Legal sign-off
on terms banner + share support staffing. Watch: Sam pinged twice on the banner;
no answer blocks QA (Doc comment Oct 5). Must Do: confirm Legal, bring staffing
table. Must Know: cutover moved Oct 5→7 (resolved), security blocker cleared.
Watch: marketing send locked for Oct 19; further QA slip risks it. Offer to draft
reply or pull staffing numbers.