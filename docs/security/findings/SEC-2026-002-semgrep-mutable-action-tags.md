---
id: SEC-2026-002
title: GitHub Actions use mutable version tags
severity: medium
confidence: confirmed
status: open
type: configuration
affected_path: .github/workflows/
affected_lines: "link-check.yml:23-24; skills-tooling.yml:27-28,40-41,51-52,62-63,75-76,88-89"
source: Semgrep 1.187.0
disposition: pending-user-decision
---

## What was found

Workflow steps reference actions by mutable tags (e.g. actions/setup-python@v5)
instead of pinned commit SHAs.

## Why it matters

Mutable tags can be moved by upstream, enabling supply-chain tampering.

## Recommendation

Pin actions to full commit SHAs and enable Dependabot cooldowns. User decision.