# Security Tooling

## Priority tools

| Tool | Purpose | Upstream | Status |
|------|---------|----------|--------|
| NVIDIA SkillSpector | Scan AI agent skills for unsafe/malicious instructions | https://github.com/NVIDIA/SkillSpector | To be installed |
| NVIDIA SkillEvaluator (Tier 1) | Static evaluation of skill quality/security/provenance | https://github.com/NVIDIA/SkillEvaluator | To be installed |
| Semgrep | SAST for multiple languages | https://github.com/semgrep/semgrep | To be installed |
| Trivy | CVE, secrets, misconfig, licenses | https://github.com/aquasecurity/trivy | To be installed |
| Gitleaks | Secret detection in repos/history | https://github.com/gitleaks/gitleaks | To be installed |
| OSV-Scanner | Dependency vulnerability scanning | https://github.com/google/osv-scanner | To be installed |

## Trail of Bits skills

Upstream: https://github.com/trailofbits/skills (recorded as link-only references).
Selected capabilities to evaluate individually before install:
audit-context-building, differential-review, insecure-defaults,
supply-chain-risk-auditor, agentic-actions-auditor, static-analysis,
variant-analysis, fp-check, sharp-edges, semgrep-rule-creator.
Compatibility with OpenCode/Cindy must be verified per skill.

## Microsoft Security Skills

Upstream: https://github.com/vinayaklatthe/microsoft-security-skills (MIT).
Link-only reference. Selected skills only; most are Microsoft-infra specific.

## Microsoft Defender Code Security

Documented agents: GitHub Copilot CLI and Claude. OpenCode compatibility not
confirmed. Optional; recorded as limitation.

## Optional additional tools

bandit (Python), pip-audit, npm audit, govulncheck, Hadolint, checkov,
dependency-check. Install only when a concrete gap exists.

## Installation notes

- Prefer user-level installs without admin privileges.
- Prefer Python 3.13 for Python tooling where compatible.
- Pin releases/commits for third-party components.
- Record actual installed versions in AUDIT-REPORT.