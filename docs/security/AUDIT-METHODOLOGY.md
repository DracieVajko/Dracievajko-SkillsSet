# Audit Methodology

## Principles

- Read-only. Never modify the audited target.
- Static/local first. No cloud LLM evaluation of private content without
  explicit approval.
- No active penetration testing or external network scans.
- Record gaps honestly. A missing tool means uncovered coverage, not a clean
  result.

## Process

1. Inventory technologies and entry points.
2. Build a trust-boundary and STRIDE-style threat model for high-risk paths.
3. Run available scanners (Semgrep, Trivy, Gitleaks, OSV-Scanner,
   SkillSpector, SkillEvaluator Tier 1).
4. Manual review of authentication, authorization, input handling, crypto,
   secrets, config, CI/CD, business logic.
5. Triage: confirmed / suspicious / weak practice / false positive.
6. Report current findings and a summary; do not commit dated snapshots
   (see the repository policy in `README.md`).
7. List not-tested areas and missing tools.

## Finding format

Use IDs in the form SEC-YYYY-NNN in the current report. Findings are not
committed as dated snapshots; rerun the scanners and report current results.

## Severity and confidence

Critical/High/Medium/Low/Info with confidence (confirmed/likely/possible)
and exploitability (trivial/moderate/hard/theoretical).

## Dispositions

keep / review-manually / restrict-permissions / replace / remove (suggestion
only). The user decides. Nothing is auto-removed.