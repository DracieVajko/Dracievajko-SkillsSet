---
name: beyond-vibe-coding-autonomous-development
description: "AI-era software development: intent-driven workflows, prompting, the 70% problem, review/refinement, prototyping, autonomous agents, production readiness."
version: 1.1.0
author: DracieVajko
tags: [ai-assisted-development, vibe-coding, autonomous-agents, prompt-engineering, software-engineering]
category: development
source_repository: https://github.com/DracieVajko/Dracievajko-SkillsSet
source_file: skills/original/beyond-vibe-coding-autonomous-development/SKILL.md
license: MIT
local_modifications: original
verification_status: verified
authorship: original
---

# Beyond Vibe Coding: Autonomous Development

Adopt AI coding assistants in real production work.

## When to use

New projects with AI scaffolding; reviewing/debugging/hardening AI code;
prototype→production; autonomous background agents; team AI workflows.

## Procedure

1. Choose position deliberately: vibe coding for spikes/prototypes/learning;
   AI-assisted engineering for production, security-sensitive and long-lived code.
2. Write intent first: problem, constraints (stack, performance, security,
   compliance), acceptance criteria, non-goals. Feed as context, not one line.
3. Structured prompting: role + context + task + constraints + output format;
   few-shot; "think step by step"; iterate; negative constraints.
4. Solve the 70% problem: AI gets ~70%; the last 30% (edge cases, integration,
   tests, hardening) is human. Never commit unread code; run it; tests first
   (TDD with AI); integrate incrementally.
5. Own generated code: trace to intent; check whether common patterns fit your
   context; audit readability; debug via reproduce → isolate → hypothesize →
   verify → fix; refactor for maintainability; test unit/integration/E2E.
6. Prototype: concept → 1-page spec → scaffold → one vertical slice end-to-end →
   feedback loop → hardening checklist (errors, validation, auth, logging,
   monitoring, performance, a11y).
7. Production web: repo/CI/lint/types/tests; schema (AI suggests, you decide);
   API contracts first (OpenAPI) then stubs; AI unit tests for business logic, you
   write integration/E2E; load/security/a11y checks.
8. Security/reliability: audit for SQLi, XSS, traversal, auth bypass, secrets,
   insecure defaults, supply-chain; SAST/DAST; property-based/mutation testing;
   enforce architecture boundaries; ADRs; track AI debt. You are the senior
   reviewer.
9. Autonomous agents: long refactors, test generation, dependency upgrades, docs
   sync, analysis. Define goal, scope, constraints, success criteria, rollback.
   Planner + coder + reviewer; human approval for merges, deletions, external
   calls, schema changes. Log actions, alert failures, track cost.
10. Future: AI test suites, bug reproduction, root-cause analysis, UX iteration,
    a11y audits, sprint planning; executable specs. Shift from code writer to
    intent architect.

## Pitfalls

Vibe coding replacing judgment; accepting unread output; skipping intent/spec;
letting AI pick architecture by default; no test strategy; agents without
safety boundaries; ignoring IP/licensing; no rollback; skill atrophy.

## Verify

You can choose vibe vs AI-assisted per task; every AI commit passes human read,
tests, security scan, lint/types; documented prompting template; prototypes have
a hardening checklist; agents have scope, approval gates, monitoring, cost limits;
team has AI policy/review/sign-off; you can debug AI code without AI.