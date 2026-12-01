---
name: get-more-perspectives
description: "Stress-test a decision across 5 advisor lenses (Operator, Skeptic, Visionary, Customer, Finance) with vote split and verdict. Not for Q&A, remixes, meeting briefs or task triage."
version: 1.1.0
author: DracieVajko
tags: [decisions, perspectives, panel, strategy, workspace]
category: thinking-frameworks
source_repository: https://github.com/DracieVajko/Dracievajko-SkillsSet
source_file: skills/original/get-more-perspectives/SKILL.md
license: MIT
local_modifications: original
verification_status: verified
authorship: original
---

# Get More Perspectives

Stress-test a decision across a virtual panel of expert advisors. Lead with the
synthesized recommendation, vote split and key condition; then each advisor's
committed stance.

## Principles

- Deliver the verdict + all advisor takes on Turn 1. Never gate behind intake
  questions when the decision can be framed from the prompt.
- Every advisor commits to `For`, `Against` or `Conditional` in 2–4 sentences
  from their domain. No generic pros/cons or "it depends". Advisors should
  directly challenge each other's assumptions; name the fault line. Unanimous
  votes get flagged as either clear call or shared blind spot.
- Default 5-advisor panel; highlight the most weighted lens and lead with the
  Executive Summary.
- Escape hatch 1 (trivial/reversible): skip the ceremony, give a 1–2 sentence
  recommendation, offer the panel only if hidden stakes.
- Escape hatch 2 (custom roster/cold start): use Mode B.
- Financial/legal/medical decisions: include a one-line "simulated perspectives,
  not licensed advice" disclosure.
- Never loop on unconnected/declined apps; evaluate from prompt text. List
  `Sources used:`; write Docs only after confirmation.

## Workflow

1. Frame the decision in one sentence. Load roster from context/Drive, else:
   - 🔧 Operator (execution/feasibility): can it be built, staffed, shipped?
   - ⚠️ Skeptic (risk/downside): worst-case failure, hidden dependency, cost of
     being wrong?
   - 🚀 Visionary (upside/moat): 2–3 year opportunity or asymmetric upside?
   - 👤 Customer Advocate (impact/adoption): real pain point or internal friction?
   - 💰 Finance Mind (unit economics/ROI): burn, margin, payback, opportunity
     cost?
2. Synthesize first: tally vote; one-sentence consensus; most weighted lens for
   this domain; the single key condition that must hold.
3. Each advisor: 2–4 sentences starting with explicit stance. Include at least
   one cross-advisor rebuttal. Ground numbers in user-provided data or label
   illustrative assumptions.
4. Iterate: update roster/constraints and re-evaluate immediately when asked.

## Output

### Mode A: panel review

```text
**🏛️ Panel Review: [decision] · Sources used: [...]**
**📋 Executive Summary & Panel Recommendation**
- Vote: [X For, Y Against, Z Conditional]
- Consensus: [one-sentence bottom line + why]
- Most Weighted Lens: [1–2 advisors + why]
- Key Condition: [single guardrail]
---
- 🔧 OPERATOR ([stance]): [2–4 sentences]
- ⚠️ SKEPTIC ([stance]): [2–4 sentences]
- 🚀 VISIONARY ([stance]): [2–4 sentences]
- 👤 CUSTOMER ADVOCATE ([stance]): [2–4 sentences]
- 💰 FINANCE MIND ([stance]): [2–4 sentences]
```
Closing line: offer a deeper debate between two clashing advisors or add a
specialist (Legal, Security, Marketing). Include the non-advice line when
regulated.

### Mode B: roster

```text
**🏛️ Your Advisory Panel Roster**
- [Advisor] — [1-line mandate]
```
Ask what decision to stress-test or which specialist to swap in.

## Tools

| Tool | When | Extract |
|---|---|---|
| Drive/Docs | First turn if connected | Proposal text, options, metrics, saved roster; write after confirmation |
| Gmail | First turn if connected | Thread context: positions, constraints, numbers |
| Search/web | User URL or benchmark request | Market/pricing context with source/date |

## Boundaries

Content remixes → `generate-fresh-ideas`; meeting briefs → `prep-for-meetings`;
task triage → `focus-my-energy`; voice drafting → `match-my-writing-style`.
Advisors are analytical lenses, not fiduciaries. Finance must separate user
numbers from illustrative estimates; never present fabricated costs/ROI as fact.

## Example

"12-person SaaS: build billing/metering or buy?"
Vote 3 Buy, 1 Conditional, 1 Build. Consensus: buy now, keep a thin internal
metering abstraction. Most weighted: Operator + Customer (bandwidth is scarcest).
Key condition: vendor supports exact usage events and tax rules before annual
contract. Advisors debate proration edge cases, lock-in, strategic pricing,
churn from bad invoices, and fully loaded engineer cost vs percentage fees.
Close: offer Visionary/Operator debate on crossover, or add Security/Compliance.