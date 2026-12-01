---
name: ticktick-tasks
description: Manage TickTick tasks, projects, tags, habits, comments and focus through a connected MCP server.
version: 1.2.0
author: DracieVajko
tags: [ticktick, tasks, productivity, mcp, habits]
category: productivity
source_repository: https://github.com/DracieVajko/Dracievajko-SkillsSet
source_file: skills/original/ticktick-tasks/SKILL.md
license: MIT
local_modifications: original
verification_status: verified
authorship: original
---

# TickTick Tasks

Manage TickTick through the connected MCP server.

## Core rules

- Use only runtime-available TickTick MCP tools; the runtime schema is the
  source of truth for names, params, values, limits and capabilities.
- Never invent tools, params, IDs or unsupported features.
- Prefer the most specific read tool when the request is unambiguous.
- Identify the exact object and ID before modifying/deleting.
- Never delete without an explicit request; never act on an approximate title
  match; ask when multiple objects match.
- Confirm mutations briefly; report failures truthfully, never claim success.

## Retrieval

- Today / specific date → `list_undone_tasks_by_time_query` or
  `list_undone_tasks_by_date` (respect max range).
- Title/keyword → `search_task` or `search`.
- Known ID → `get_task_by_id` or `get_task_in_project`.
- Project/date/priority filter → `filter_tasks`.
- Completed → `list_completed_tasks_by_date`.
- Full contents → `get_task_by_id` or `fetch`.
Never infer an ID from a title.

## Create

1. Exact title. 2. Resolve project → `projectId`. 3. Set `startDate`/`dueDate`
only when explicit/unambiguous. 4. Priority only when requested. 5. Other fields
only when requested/implied. 6. Convert dates in the user's TickTick timezone.
7. Ask if a time expression is genuinely ambiguous. 8. No test tasks in the real
account. 9. Many tasks → `batch_add_tasks` when supported.
Examples: "Add buy milk" → title only; "Remind me tomorrow 18:00 to call John" →
local date/time; "Add these five" → batch if supported.

## Edit

Search exact task → resolve `taskId` → verify title/project/date when multiple →
change only what was requested. Do not clear unmentioned fields. Use
`update_task`, `move_task`, `complete_task`, `complete_tasks_in_project` (scope
must match), `batch_update_tasks` only when safe.

## Delete

Destructive. `delete_task` needs an explicit request; verify exact ID; ask if
multiple match; never broaden to project/tag/group/multiple related tasks; no
automatic cleanup.

## Projects/columns/tags

Projects: `list_projects`, `get_project_by_id`, `get_project_with_undone_tasks`,
`create_project`, `update_project`, `list_project_members`, `move_task`.
Resolve project name → exact `projectId`; ask if several match.
Columns: `list_columns`, `create_column`, `update_column`.
Tags: `list_tags`, `create_tag`, `update_tag`, `rename_tag`, `delete_tag`; never
delete without request; check equivalent tag before creating.

## Checklists/subtasks/comments

Respect actual MCP capabilities: `complete_checklist_item`; do not claim
checklist creation if no tool exists; parent/child only via supported schema.
Comments: `get_comment`, `add_comment`, `delete_comment`; respect limits; delete
only on request; never silently replace/delete.

## Shared projects

`list_project_members`, `assign_task`, `unassign_task`. Get usernames from
`list_project_members`; ask if several match.

## Habits/focus/countdowns

Habits: `list_habits`, `list_habit_sections`, `get_habit`, `create_habit`,
`update_habit`, `upsert_habit_checkins`, `get_habit_checkins`. A habit is not a
task; use habit tools when clearly requested.
Focus: `get_focus`, `get_focuses_by_time`, `create_focus`, `update_focus`,
`delete_focus`; respect type/time limits; never invent types.
Countdowns: `list_countdowns`. If no tool exists, say the connection does not
support it.

## Timezone/dates

`get_user_preference` when timezone/preferences affect the request. Interpret
"today", "tomorrow", "tonight", "this evening" and relative times in the user's
timezone; never assume UTC. Before date mutations: resolve to a concrete value,
confirm no ambiguity, preserve timezone/format, do not invent a clock time from a
date alone, be careful around midnight/DST/recurrence. Preserve requested
recurrence exactly when the schema supports it.

## Search/disambiguation

Search identifying info → compare metadata (title, project, dates, priority,
tags) → resolve exact ID → mutate. Ask if still ambiguous; never guess IDs.

## Natural-language mapping (guidance; schema wins)

Add/schedule → `create_task`; find → `search_task`/`search`; today →
`list_undone_tasks_by_time_query`/`_by_date`; project tasks → resolve
`projectId` then `get_project_with_undone_tasks`/filter; rename → `update_task`;
done → `complete_task`; move → `move_task`; delete → `delete_task`; comment →
`add_comment`.

## Batch

Only when scope matches: `batch_add_tasks` (new), `batch_update_tasks` (updates),
`complete_tasks_in_project` (one project). Respect limits; never turn a single
request into bulk.

## Verification

Read/identify → mutate → re-read when practical → verify state → report success.
A successful call is not enough if the returned state contradicts the request.

## Safety

No automatic test tasks in the real account; no automatic delete/cleanup; no
silent broadening; treat bulk as potentially destructive; for vague requests
("clean up my TickTick") inspect and clarify first; if unsupported, say so.

## Response style

Concise: `Created: Submit project report — today at 18:00.` /
`Completed: Buy printer filament.` / `Moved: Thesis draft → University.` /
`Deleted: Old grocery reminder.` Summarize counts + failures for batches; hide
internal IDs unless useful; ask before mutating when clarification is needed.

## Version history

| Version | Date | Changes |
|---|---|---|
| 1.0.0 | 2026-10-20 | Initial generalized TickTick MCP skill |
| 1.2.0 | 2026-12-01 | Condensed; same rules |