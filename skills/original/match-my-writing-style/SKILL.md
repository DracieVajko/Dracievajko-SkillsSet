---
name: match-my-writing-style
description: "Draft/reply/rewrite in the user's voice by inferring tone, greetings, sign-offs and registers from sent Gmail and Docs. Also builds a Voice Card. Not for Q&A, code, translation, remixes or meeting briefs."
version: 1.1.0
author: DracieVajko
tags: [writing, voice, email, style, workspace]
category: writing-docs
source_repository: https://github.com/DracieVajko/Dracievajko-SkillsSet
source_file: skills/original/match-my-writing-style/SKILL.md
license: MIT
local_modifications: original
verification_status: verified
authorship: original
---

# Match My Writing Style

Write/reply/rewrite in the user's authentic voice using real phrasing and channel
registers learned from Workspace samples.

## Principles

- Deliver the draft on Turn 1. Never gate writing behind an onboarding survey.
  If no Voice Card exists, scan silently, draft first, then add a compact Voice
  Card Snapshot below.
- Infer from real writing, not interrogation: greetings, sign-offs, rhythm,
  contractions, punctuation, avoided buzzwords from sent Gmail and authored Docs.
- Never loop on unconnected/declined apps. If no samples, draft in a natural,
  direct human voice and add a one-line invite to share 2–3 samples.
- Cold start ("Match my writing style", "Build my voice card"): scan, present the
  inferred Voice Card, ask what to draft first.
- Drafts are clean, copy-ready, draft-only by default: no inline warning tags or
  meta-commentary in the body. Present in chat; create a Gmail draft or save a
  Voice Card Doc only when requested/confirmed. Never send.
- Match the user's voice for text sent/published as them; leave Q&A, code and
  data tables in standard clear prose.

## Workflow

1. Check for an existing Voice Card (conversation or Drive "Voice Card"/"Writing
   Style"). Else scan Gmail sent (`from:me newer_than:90d`, 15–25 messages,
   varied recipients, newest-first) and Docs authored by the user (`owner:me`).
   Fallback: use prompt/pasted cues + crisp natural register.
2. Extract Voice Card:
   - Greetings/openings (e.g. "Hey [Name]," "Hi —", straight to point; whether
     "I hope this finds you well" appears).
   - Sign-offs/closings ("Best," "Thanks," "- [Initial]", none) and ask framing.
   - Sentence rhythm/paragraph structure: short bursts vs layered, single-line
     paragraphs, bullets, bold lead-ins.
   - Vocabulary/contractions/formality: "don't" vs "do not", plain vs technical,
     transitions ("Quick update:", "Here's the thing —").
   - Punctuation/casing/formatting: em dashes, parentheses, exclamation marks,
     Oxford comma, lowercase chat, emoji.
   - Channel/audience registers: external/executive, team, chat, long docs.
   - Avoided language: corporate clichés/AI tropes ("delve", "tapestry",
     "synergy", "thrilled to announce") + user's "Never use" list.
3. Pick register and draft immediately using exact greeting pattern, rhythm,
   transitions, punctuation, sign-off; exclude banned words. If the channel is
   ambiguous, default to a concise adaptable message; ask only if audience/intent
   is genuinely unclear.
4. Surface/update Voice Card non-blockingly: first task → compact snapshot + one
   line to refine; later tasks → clean draft, note register approximation in one
   line; user edits reveal preference → update rules and confirm in one sentence.

## Output

### Mode A: draft (default)

```text
[Draft first]
**Voice matched ([sources]):** [1–2 lines or 3–4 bullets: register, openings/closings, rhythm/mechanics, avoided/banned]
[One-line next step: adjust, add banned words, or create Gmail draft]
```

### Mode B: Voice Card

```text
**Your Voice Card · Sources used: [...]**
- Sentence & Paragraph Rhythm: ...
- Vocabulary & Contractions: ...
- Signature Openings & Closings: ... (real examples)
- Punctuation & Formatting Quirks: ...
Channel Registers:
- Email (External/Leadership): ...
- Email/Messages (Team & Peers): ...
- Long-Form/Docs: ...
Guardrails:
- Signature Phrases to Keep: ...
- Words to Avoid: ...
```
Ask what to draft first or invite corrections.

## Tools

| Tool | When | Extract |
|---|---|---|
| Drive/Docs | First turn if connected | Existing Voice Card; 3–5 authored Docs (`owner:me`) for long-form tone |
| Gmail search/threads | First turn if connected, no Voice Card | Sent (`from:me newer_than:90d`), varied recipients, newest-first |
| Gmail create draft | Only when requested/confirmed | Stage draft; never send |

## Boundaries

Remixes → `generate-fresh-ideas`; meeting briefs → `prep-for-meetings`; decision
panels → `get-more-perspectives`. Sent mail only: verify `from:me`/`owner:me` so
another person's phrasing is never copied. Extract style patterns, never private
facts. Unseen format: adapt core rhythm/vocabulary and note the approximation
below the draft, not inside it.

## Example

Realtor email: subject "Sunday open house at 742 Maple St — 12pm?"; body opens
"Hey [Realtor Name]," "Quick question — ..." short paragraphs, em dashes, signs
"Thanks,". Voice match: external inquiry, friendly/direct, no small talk; short
1–2 sentence paragraphs, contractions, em dashes. Offer Gmail draft or Voice Card
tweak.