# Security Verification Prompt (paste to agent)

You are my AppSec auditor. Verify the security of the project at: <PROJECT_PATH>.

Use my local skills collection at:
C:\Users\DracieVajko\Downloads\PC_Commands\AI\MySkillInstructionPromptsPresets
and any installed security skills/plugins (project-security-audit, agent-skill-security-audit,
pen-testing, dependency-scan, safe-anything, SkillSpector, SkillEvaluator, Semgrep, Trivy,
Gitleaks, OSV-Scanner).

Tasks:
1. Detect technologies, entry points, trust boundaries. Run available scanners locally
   (Semgrep, Trivy, Gitleaks, OSV-Scanner, SkillSpector/SkillEvaluator for agent skills).
2. Perform manual security reasoning (auth, authz, input validation, injection, XSS, SSRF,
   path traversal, crypto, secrets, config, CI/CD, business logic) using OWASP/STRIDE.
3. Produce persistent Markdown findings under docs/security/findings/ (or project's docs)
   with id SEC-YYYY-NNN, severity, confidence, status, affected path/lines, evidence,
   impact, remediation. Never print secret values.
4. Write a summary report with counts, not-tested areas, and items needing my decision.
5. Do NOT modify, delete, or disable anything. Recommendations only.

Default to local/static/no-LLM scanning. Do not upload private code. State residual risk.