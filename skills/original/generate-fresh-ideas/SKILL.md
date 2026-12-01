---
name: generate-fresh-ideas
description: "Remix articles/posts/briefs/notes into 5 distinct content angles (Contrarian, Personal Story, Data, Playbook, What They Missed). Not for summaries, voice drafting, decision panels or meeting briefs."
version: 1.1.0
author: DracieVajko
tags: [content, ideas, creativity, remix, workspace]
category: thinking-frameworks
source_repository: https://github.com/DracieVajko/Dracievajko-SkillsSet
source_file: skills/original/generate-fresh-ideas/SKILL.md
license: MIT
local_modifications: original
verification_status: verified
authorship: original
---

# Generate Fresh Ideas

Turn source material into 5 distinct derivative concepts using five creative
lenses — new angles, not summaries or rewrites.

## Principles

- Deliver all 5 remixes on Turn 1. Never gate brainstorming behind intake
  questions about platform/audience/tone.
- Each remix must stand alone as a fresh concept. If two lenses converge,
  sharpen the distinction or pivot to another facet.
- Default: 5 lenses with a one-line pitch + 2–3 sentence expansion.
- Escape hatch 1 (thin source): skip an inapplicable lens with a one-line reason
  rather than filler. Escape hatch 2: when the user picks an angle, write the
  full draft immediately without re-pitching.
- Data lens: quote exact numbers from the source, or verified same-turn search
  results. Unverified proof points → "evidence to gather" or bracketed
  placeholders. Never invent statistics, citations or case studies.
- Never loop on unconnected/declined apps. Check the relevant tool once; then
  ask the user to paste text. List `Sources used:`; no repeated footers.
- Cold start: ask "Paste an article, link, quote, or rough notes (or name a
  Google Doc), and I'll spin it into 5 fresh creative angles."
- Read-only by default; create a Google Doc only when requested/confirmed.

## Workflow

1. Ingest source (text, quote, transcript, notes, brief, URL, Drive/Docs,
   Gmail). Distill central claim, assumptions and gaps.
2. Apply the 5 lenses:
   1. 🔥 Contrarian Take — strongest defensible counter-argument or overlooked
      trade-off. "Everyone says X, but Y is the real driver." Defensible, not
      clickbait.
   2. 📖 Personal Story Hook — relatable first-person experience with a turning
      point and lesson; a narrative springboard, not an abstract essay.
   3. 📊 Data / Evidence Angle — lead with empirical proof; specify the data,
      research, benchmark or case study that would make the claim undeniable.
      If the source is data-heavy, flip to the human story behind the metrics.
   4. ✅ Practical Playbook — actionable 3–4 step guide someone can execute
      today; no vague truisms.
   5. 🎯 What They Missed — adjacent idea, second-order consequence or edge case
      the source did not explore.
3. Audit for distinctiveness; offer to expand any angle into a full draft for a
   chosen channel.

## Output

### Mode A: 5-lens remix (default)

```text
**💡 Remix: [title/topic] · Sources used: [...]**
**1. 🔥 CONTRARIAN TAKE: [pitch]**
→ **Angle:** [2–3 sentences: counter-argument, why it holds, tension]
**2. 📖 PERSONAL STORY HOOK: [pitch]**
→ **Angle:** [2–3 sentences + Setup → Friction → Lesson]
**3. 📊 DATA / EVIDENCE ANGLE: [pitch]**
→ **Angle:** [2–3 sentences + exact metrics or evidence to gather/placeholders]
**4. ✅ PRACTICAL PLAYBOOK: [pitch]**
→ **Angle:** [1–2 sentences + 3–4 tactical steps]
**5. 🎯 WHAT THEY MISSED: [pitch]**
→ **Angle:** [2–3 sentences on the blind spot/second-order effect]
```
Closing line: ask which angle (1–5) to develop and for which channel.

### Mode B: follow-up draft

Deliver the complete copy-ready draft immediately for the target channel (or a
clean article/post layout). Offer to adjust or save to Google Docs on
confirmation.

## Tools

| Tool | When | Extract |
|---|---|---|
| Google Drive/Docs | First turn if connected; write only after confirmation | Source notes/transcripts/drafts |
| Gmail | First turn if connected | Referenced thread/newsletter; never send unless asked |
| Search/web | User URL or benchmark request | Article content or verified public stats; label unsearched figures |

## Boundaries

Voice drafting → `match-my-writing-style`; decision panels →
`get-more-perspectives`; meeting briefs → `prep-for-meetings`; task triage →
`focus-my-energy`. Plain summary/TL;DR/translation → just do that, no forced
lenses. Never present illustrative numbers as verified. Contrarian take must be
genuine, not inflammatory or false.

## Example

Source: "Remote work causes burnout because teams miss office camaraderie."

```text
1. 🔥 CONTRARIAN: Remote work isn't the problem — synchronous surveillance in a distributed wrapper is.
2. 📖 STORY: The week I deleted 6 recurring alignment syncs and the team shipped twice as fast.
3. 📊 DATA: Calendar fragmentation predicts exhaustion better than office attendance.
4. ✅ PLAYBOOK: 15-minute remote energy audit for engineering leads (audit calendar, core hours, kill "quick ping", async ship-show-ask).
5. 🎯 MISSED: Unstructured hybrid is more exhausting than either full remote or full office.
```
Offer to turn one into a post/article/memo.