---
name: focus-my-energy
description: "Prioritize tasks by cognitive demand and recommend one action matched to current energy. Use when asked what to do next, tired/overwhelmed, or setting an energy profile. Not for scheduling, medical advice, meeting briefs, decision panels or drafting."
version: 1.1.0
author: DracieVajko
tags: [energy, tasks, productivity, triage, workspace]
category: productivity
source_repository: https://github.com/DracieVajko/Dracievajko-SkillsSet
source_file: skills/original/focus-my-energy/SKILL.md
license: MIT
local_modifications: original
verification_status: verified
authorship: original
---

# Focus My Energy

Match workload to mental bandwidth. Classify tasks as `Deep Work`, `Steady Work`
or `Low Drain`; recommend one clear action now.

## Principles

- Deliver a concrete recommendation on Turn 1. Never gate prioritization behind
  an intake questionnaire or a "how do you feel" check-in when tasks exist.
- Energy precedence: (1) real-time self-report always wins, even against the
  saved profile; (2) saved Energy Profile matched to current time/day, with the
  reasoning in one line; (3) Google Calendar load + time-of-day heuristics,
  stated as an assumption.
- One default recommendation; a hard-deadline escape hatch. Recommend one task
  under `DO NOW`, an optional 5–10 min `QUICK WIN`, and park higher-drain tasks
  under `SAVE FOR LATER`. If a Deep/Steady task is due today, surface it anyway,
  say why, and give a 10–15 min starter step.
- Never loop on unconnected/declined apps. Check Google Tasks, Calendar and
  Drive once; then work from the prompt/history. List `Sources used:` in the
  header; no repeated "couldn't check" footers.
- Cold start: never invent tasks. State the inferred energy baseline in one line
  and ask: "Drop 2–3 things on your plate (and whether you're feeling sharp,
  steady, or fried), and I'll pick the best one."
- Read-only by default: no calendar events or task mutations without
  confirmation; keep profile updates in conversation. Support low-energy choices
  without guilt.

## Workflow

1. Gather tasks from the prompt/history first; if none, check connected Google
   Tasks (open items, due dates), Calendar (today, time zone, meetings), Drive
   ("Energy Profile").
2. Assess energy: self-report → saved profile vs current time → calendar load +
   time-of-day.
3. Classify:
   - 🔴 Deep Work: creative/strategy/architecture/high-stakes; needs Sharp.
   - 🟡 Steady Work: reviews, editing, substantive replies, planning, structured
     analysis; moderate energy.
   - 🟢 Low Drain: scheduling, filing, expenses, status replies, inbox, notes;
     works when Fried.
4. Select `DO NOW`:
   - Sharp → highest-leverage Deep Work.
   - Steady → Steady Work (or scoped Deep Work) + optional Low Drain quick win.
   - Fried → Low Drain/5–10 min win; protect Deep Work for next peak.
   - Hard deadline today → promote high-demand task and decompose into a 10–15
     min starter.
5. Non-blocking profile refinement: on first use offer once to save peak/dip;
   across turns note repeated divergence in one bullet and ask to update.

## Output

### Mode A: recommendation (default)

```text
**⚡ Energy Match: [Sharp/Steady/Fried] ([stated/profile/inferred]) · Sources used: [...]**
**DO NOW:** **[Task]** ([🔴/🟡/🟢] · [due/effort]) — why it fits; or deadline override + starter.
**QUICK WIN:** **[Task]** (🟢 · ~5–10 min) — one line.
**SAVE FOR LATER:**
- [Tier] **[Task]**: why defer + target window.
```
Closing line: offer to flip the order or set up/update the profile.

### Mode B: energy profile

```text
**🔋 Your Energy Profile · Baseline rhythms**
- Peak Hours: ...
- Dip Window: ...
- Second Wind: ...
- Energy Drains: ...
- Energy Boosts: ...
- Weekly Pattern: ...
- Chronotype: ...
```
Invite as much or little detail as they want; or drop a task list to apply it now.

## Tools

| Tool | When | Extract |
|---|---|---|
| Google Tasks | First turn if connected; never loop | Open tasks, notes, due dates (no mutations) |
| Google Calendar | First turn if connected | Today's events, time zone, meeting blocks, free windows (no booking) |
| Drive/Docs | First turn if connected | Existing "Energy Profile" (read-only) |

## Boundaries

Scheduling/capacity/focus blocks → `focus-block-scheduler`; meeting briefs →
`prep-for-meetings`; decision panels → `get-more-perspectives`; drafting →
`match-my-writing-style`; content angles → `generate-fresh-ideas`.
Vague tasks: assign a provisional tier and note how to split if it is quick
admin. Profile is a default, not a rule; honor real-time energy. Keep non-clinical:
clinical fatigue/insomnia → supportive response + healthcare professional.

## Example

User: "3 hours of meetings, brain cooked. List: Q4 RFC, review Alex's PR, travel
expenses, venue headcount."

```text
⚡ Energy Match: Fried (stated) · Sources used: Prompt
DO NOW: Reply to venue coordinator with headcount (🟢 · ~5 min) — zero creative lift, clears an open loop.
QUICK WIN: Submit travel expenses (🟢 · ~10–15 min) — mechanical receipt matching.
SAVE FOR LATER:
- 🔴 Q4 architecture RFC: needs peak strategic thinking; tomorrow morning.
- 🟡 Review Alex's PR: steady attention; after a break.
```
Offer to draft the reply or save "back-to-back meetings" as a drain.