---
name: project-security-audit
description: "Comprehensive security audit for software repositories. Detects technologies, selects appropriate scanners, performs manual security reasoning, and produces structured findings with remediation recommendations. Non-destructive: reports only, never changes code."
version: 1.0.0
author: DracieVajko
tags: [security, audit, appsec, sast, sca, secrets, configuration, threat-modeling]
category: security
source_repository: https://github.com/DracieVajko/Dracievajko-SkillsSet
source_file: skills/original/project-security-audit/SKILL.md
license: MIT
local_modifications: original
verification_status: verified
authorship: original
---

# Project Security Audit

Perform a structured, evidence-based security audit of a software repository.
This skill never modifies the target. It produces a report and a list of
recommendations; the user decides what changes.

## Scope and safety

- Read-only. Do not edit, delete, disable or rewrite target files.
- Do not run active penetration tests, network scans against external hosts,
  or destructive tests.
- Do not upload private source code to external services. Use local/static
  tooling only unless the user explicitly approves a cloud step.
- Never print secret values. Redact them in every report and log.
- State what was not tested. A clean scan is not proof of security.

## Audit workflow

1. **Inventory.** Detect languages, frameworks, build systems, package managers,
   containers, IaC, CI/CD, APIs and entry points. Record the file tree and
   dependency manifests.
2. **Trust boundaries.** Identify actors, assets, entry points, data flows,
   privileged operations and external integrations. Sketch a STRIDE-style
   threat model for the highest-risk paths.
3. **Static analysis.** Run available SAST (Semgrep with auto + language rules)
   on the codebase. Record rule ids, files and lines.
4. **Dependency and CVE scan.** Run OSV-Scanner / Trivy on lockfiles and
   manifests. Record CVEs, severities and fixed versions.
5. **Secret detection.** Run Gitleaks (and Trivy secrets) on working tree and
   Git history where practical. Record locations only, never values.
6. **Configuration and IaC.** Run Trivy config on Dockerfiles, compose files,
   Kubernetes, Terraform and cloud templates. Check defaults, exposed ports,
   privileged containers, missing resource limits.
7. **CI/CD review.** Inspect GitHub Actions / pipelines for untrusted input
   injection, excessive permissions, unpinned actions, secret leakage.
8. **Manual reasoning.** Review authentication, authorization, input validation,
   SQL/command injection, XSS, SSRF, path traversal, deserialization,
   cryptography, logging, error handling and business logic. Cross-check
   scanner output for false positives and missed issues.
9. **Reporting.** Write findings using the persistent finding format (see
   docs/security) and a summary report. Classify each as confirmed,
   suspicious, weak practice, or false positive.

## Finding classification

- **Confirmed vulnerability**: reproducible, clear impact.
- **Suspicious pattern**: needs manual verification.
- **Weak practice**: not directly exploitable but reduces safety.
- **False positive**: scanner noise; document why.
- **License / policy concern**: separate from technical risk.

## Severity guidance

Critical / High / Medium / Low / Info, with confidence (confirmed, likely,
possible) and exploitability (trivial, moderate, hard, theoretical).

## Tool selection by detected technology

- Python: Semgrep python rules, pip-audit if available, bandit optional.
- JavaScript/TypeScript: Semgrep, npm audit, eslint security plugin optional.
- Go: Semgrep, govulncheck optional.
- Java/Kotlin: Semgrep, dependency-check optional.
- Containers: Trivy image/fs, Hadolint optional.
- IaC: Trivy config, checkov optional.
- Secrets: Gitleaks, Trivy secrets.

Only run tools that are installed. If a tool is missing, record the gap.

## Output

- A Markdown report under docs/security/findings/ or the user-specified path.
- A summary with counts by severity and a list of findings requiring decisions.
- A "not tested" section listing uncovered areas and missing tools.

## Integration

Works with `dependency-scan`, `safe-anything`, `security-reviewer` and
`pen-testing`. Does not duplicate them; orchestrates and extends them.
When those skills are unavailable, perform the equivalent manual checks.

## Limitations

- Static analysis cannot prove absence of vulnerabilities.
- Dynamic behavior, runtime configuration and production data are out of scope
  unless explicitly provided.
- Findings require human triage; scanner output alone is insufficient.