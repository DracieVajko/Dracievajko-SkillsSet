# Overnight Handoff

Unattended continuation prompt. Give it at the end of the day when a plan
already exists, and the agent keeps executing it while you sleep.

---

## Prompt

I'm going to sleep. You keep working until the plan is done.

Work continuously and autonomously:

- Follow the plan step by step. After every step, run the tests (or build, lint, typecheck) and fix what you broke before moving on.
- Never wait for me and never stop to ask a question mid-run. Make the call yourself, prefer the reversible option, and write the decision and the reason in your notes.
- Keep a running notes file: what is done, what is in progress, what is blocked, the decisions you made, and the exact command to resume. Update it after every step - the morning review and any restart depend on it.
- Commit every working increment with a clear message. If something does not work, leave it on a separate branch with a note saying what you tried and why it failed.
- If one item is blocked, note it, skip it, and continue with the next one.

Stop only if it is critical:

- an action you cannot undo (deleting data, force-push, deploying, spending money, touching credentials or external systems), or
- the plan itself is wrong or impossible.

In that case, write the question at the very top of your notes and wait.

In the morning, show me: what you finished, what broke, and where to start - short enough to read with a coffee.

---

## Provenance

- **Authorship:** Original (user-provided, expanded)
- **Original language:** English
- **Source file:** `Downloads/GoodNight handoff.txt`
