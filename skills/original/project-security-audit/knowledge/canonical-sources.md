# Canonical Security Sources (load on demand)

Use these as primary references. Prefer the official, current page over summaries. When a version matters, cite the version and date you checked.

## How to pick the right source

| Need | Use | Where to start |
|------|-----|----------------|
| Web/app weakness category & common risk language | OWASP Top 10:2025 | https://owasp.org/Top10/2025/ |
| Verifiable security requirements (what must hold) | OWASP ASVS 5.0.0 | https://owasp.org/www-project-application-security-verification-standard/ |
| How to test a web control (test cases) | OWASP WSTG (stable) | https://owasp.org/www-project-web-security-testing-guide/stable/ |
| How to implement/fix securely | OWASP Cheat Sheet Series | https://cheatsheetseries.owasp.org/ (index: https://cheatsheetseries.owasp.org/index.html) |
| API-specific risks | OWASP API Security Top 10 (2023) | https://owasp.org/API-Security/editions/2023/en/0x11-t10/ |
| Mobile app testing | OWASP MASTG / MASVS | https://mas.owasp.org/ |
| Root-cause weakness taxonomy | MITRE CWE | https://cwe.mitre.org/ (Top 25: https://cwe.mitre.org/top25/) |
| Real-world adversary tactics/techniques (threat modeling, detection mapping) | MITRE ATT&CK | https://attack.mitre.org/ |
| Attack patterns (how weaknesses are exploited) | MITRE CAPEC | https://capec.mitre.org/ |
| Vulnerability records / IDs | CVE | https://www.cve.org/ |
| Known exploited vulnerabilities (prioritization) | CISA KEV Catalog | https://www.cisa.gov/known-exploited-vulnerabilities-catalog |
| Secure development lifecycle practice framework | NIST SSDF (SP 800-218) | https://csrc.nist.gov/projects/ssdf |
| Security maturity program | OWASP SAMM | https://owaspsamm.org/model/ |
| Severity scoring (with vector) | CVSS v4.0 (FIRST) | https://www.first.org/cvss/v4.0/ |

## Mapping rule (use in findings)

- **CWE** = root cause (e.g. CWE-89 SQL Injection). Pick the most specific CWE supported by evidence.
- **OWASP Top 10** = risk category (e.g. A05:2025 Injection). Useful for reporting, not a substitute for CWE.
- **ASVS** = requirement that should have been satisfied (cite versioned requirement where possible, e.g. `v5.0.0-<id>`).
- **WSTG** = how to verify (test scenario). Cite when giving a reproduction/verification step.
- **ATT&CK** = adversary behavior/technique when relevant (e.g. T1190 Exploit Public-Facing Application, T1552 Unsecured Credentials). Use for threat context, not as a vuln taxonomy.
- **CAPEC** = attack pattern (how the weakness is exploited).
- **CVE/KEV** = known vulnerability / active exploitation signal for dependencies or products.

## Self-lookup (when you are unsure)

1. Identify the asset and weakness type (input handling, auth, crypto, config, supply chain, secrets, etc.).
2. Open the matching primary source above and confirm the current name/version.
3. For an OWASP topic, prefer the Cheat Sheet Series page for the exact topic (search within https://cheatsheetseries.owasp.org/index.html).
4. For a weakness, resolve the CWE first, then map to OWASP/ASVS/WSTG as needed.
5. For a dependency CVE, check NVD/CVE record and CISA KEV (is it exploited?).
6. Record the source URL and the date/version checked in the finding/report.

## Notes

- Do not treat Top 10 / Top 25 as a complete test plan.
- Do not claim compliance with ASVS/SSDF unless you checked the actual requirements.
- ATT&CK is for adversary behavior/threat modeling; it complements (not replaces) AppSec testing.
- Prefer stable/versioned references in durable reports.
