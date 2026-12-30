# Canonical Security Sources (load on demand)

Use these as primary references. Prefer the official, current page over summaries. When a version matters, cite the version and date you checked.

## How to pick the right source

### AppSec / Web / API / Mobile

| Need | Use | Where to start |
|------|-----|----------------|
| Web/app risk categories | OWASP Top 10:2025 | https://owasp.org/Top10/2025/ |
| Verifiable security requirements (what must hold) | OWASP ASVS 5.0.0 | https://owasp.org/www-project-application-security-verification-standard/ |
| Web test methodology (how to verify) | OWASP WSTG (stable) | https://owasp.org/www-project-web-security-testing-guide/stable/ |
| Secure implementation/fix patterns | OWASP Cheat Sheet Series | https://cheatsheetseries.owasp.org/ (index: https://cheatsheetseries.owasp.org/index.html) |
| API-specific risks | OWASP API Security Top 10 (2023) | https://owasp.org/API-Security/editions/2023/en/0x11-t10/ |
| Mobile app verification/testing | OWASP MASVS / MASTG | https://mas.owasp.org/ |
| Client-side/browser risks | OWASP Client-Side Top 10 | https://owasp.org/www-project-top-10-client-side-security-risks/ |
| CI/CD security risks | OWASP Top 10 CI/CD Security Risks | https://owasp.org/www-project-top-10-ci-cd-security-risks/ |
| LLM/AI app risks | OWASP Top 10 for LLM Applications | https://owasp.org/www-project-top-10-for-large-language-model-applications/ |
| Proactive secure design controls | OWASP Proactive Controls | https://top10proactive.owasp.org/ |
| Threat modeling method | OWASP Threat Modeling | https://owasp.org/www-community/Threat_Modeling |
| Practical web testing labs/reference | PortSwigger Web Security Academy | https://portswigger.net/web-security |

### Weaknesses / vulnerabilities / exploitation

| Need | Use | Where to start |
|------|-----|----------------|
| Root-cause weakness taxonomy | MITRE CWE | https://cwe.mitre.org/ (Top 25: https://cwe.mitre.org/top25/) |
| Attack patterns (how weaknesses are exploited) | MITRE CAPEC | https://capec.mitre.org/ |
| Vulnerability records / IDs | CVE | https://www.cve.org/ |
| Vulnerability enrichment (CVSS/CPE/CWE refs) | NIST NVD | https://nvd.nist.gov/ |
| Known exploited vulnerabilities (prioritization) | CISA KEV Catalog | https://www.cisa.gov/known-exploited-vulnerabilities-catalog |
| Exploit prediction (prioritization signal) | FIRST EPSS | https://www.first.org/epss/ |
| Severity scoring (with vector) | FIRST CVSS v4.0 | https://www.first.org/cvss/v4.0/ |
| Vulnerability disclosure program / advisories | CERT/CC (VINCE) | https://kb.cert.org/vuls/ |
| CISA alerts/advisories | CISA Cybersecurity Advisories | https://www.cisa.gov/news-events/cybersecurity-advisories |

### Adversary behavior / threat intelligence / detection

| Need | Use | Where to start |
|------|-----|----------------|
| Adversary tactics/techniques (enterprise/mobile/ICS) | MITRE ATT&CK | https://attack.mitre.org/ |
| Defensive countermeasures mapped to ATT&CK | MITRE D3FEND | https://d3fend.mitre.org/ |
| AI/ML adversary tactics/techniques | MITRE ATLAS | https://atlas.mitre.org/ |
| Embedded device threat model | MITRE EMB3D | https://emb3d.mitre.org/ |
| Common attack patterns | MITRE CAPEC | https://capec.mitre.org/ |
| Threat-informed defense / detection engineering | MITRE CTID / ATT&CK resources | https://attack.mitre.org/resources/ |
| Cyber threat framework / intel sharing | CISA resources | https://www.cisa.gov/topics/cyber-threats-and-advisories |

### Secure SDLC / governance / maturity

| Need | Use | Where to start |
|------|-----|----------------|
| Secure development lifecycle practices | NIST SSDF (SP 800-218) | https://csrc.nist.gov/projects/ssdf |
| Cybersecurity risk framework (governance/management) | NIST CSF 2.0 | https://www.nist.gov/cyberframework |
| Security/privacy controls catalog | NIST SP 800-53 | https://csrc.nist.gov/publications/sp800 |
| Risk assessment | NIST SP 800-30 | https://csrc.nist.gov/pubs/sp/800/30/r1/final |
| Zero Trust Architecture | NIST SP 800-207 | https://csrc.nist.gov/pubs/sp/800/207/final |
| Incident response handling | NIST SP 800-61r2 | https://csrc.nist.gov/pubs/sp/800/61/r2/final |
| Security maturity program | OWASP SAMM | https://owaspsamm.org/model/ |
| Security controls (prioritized) | CIS Critical Security Controls | https://www.cisecurity.org/controls |
| Secure by Design principles | CISA Secure by Design | https://www.cisa.gov/securebydesign |

### Supply chain / SBOM / build integrity

| Need | Use | Where to start |
|------|-----|----------------|
| Supply-chain levels for artifacts | SLSA | https://slsa.dev/ |
| SBOM specification (OWASP/ECMA) | CycloneDX | https://cyclonedx.org/ |
| SBOM specification (Linux Foundation) | SPDX | https://spdx.dev/ |
| Dependency/package security posture | OpenSSF Scorecard | https://securityscorecards.dev/ |
| OpenSSF best practices / guides | OpenSSF | https://openssf.org/ |
| Package/vuln DB (open source) | OSV | https://osv.dev/ |
| Artifact signing / provenance | Sigstore | https://www.sigstore.dev/ |
| Dependency management guidance | OWASP Dependency-Track / SCM | https://owasp.org/www-project-dependency-track/ |

### Hardening / benchmarks / configuration

| Need | Use | Where to start |
|------|-----|----------------|
| OS/app/cloud hardening benchmarks | CIS Benchmarks | https://www.cisecurity.org/benchmarks |
| DISA hardening guides (STIGs) | DISA STIGs | https://public.cyber.mil/stigs/ |
| Kubernetes hardening | NSA/CISA Kubernetes Hardening Guide | https://www.nsa.gov/Press-Room/News-Highlights/Article/Article/2716980/ |
| Docker/container hardening | CIS Docker Benchmark / Docker docs | https://www.cisecurity.org/benchmark/docker |
| Cloud security baseline/matrix | CSA Cloud Controls Matrix (CCM) | https://cloudsecurityalliance.org/research/cloud-controls-matrix |
| TLS/crypto protocol standards | IETF RFCs (TLS 1.3 = RFC 8446) | https://www.rfc-editor.org/ |

### Secrets / crypto / auth implementation references

| Need | Use | Where to start |
|------|-----|----------------|
| Secrets management patterns | OWASP Secrets Management Cheat Sheet | https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html |
| Auth/session/password/MFA | OWASP Cheat Sheet Series (Auth topics) | https://cheatsheetseries.owasp.org/ |
| Key management guidance | NIST SP 800-57 | https://csrc.nist.gov/projects/key-management |
| TLS configuration | Mozilla SSL Config / OWASP TLS Cheat Sheet | https://ssl-config.mozilla.org/ |

## Mapping rule (use in findings)

- **CWE** = root cause (e.g. CWE-89 SQL Injection). Pick the most specific CWE supported by evidence.
- **OWASP Top 10** = risk category (e.g. A05:2025 Injection). Useful for reporting, not a substitute for CWE.
- **ASVS** = requirement that should have been satisfied (cite versioned requirement where possible, e.g. `v5.0.0-<id>`).
- **WSTG** = how to verify (test scenario). Cite when giving a reproduction/verification step.
- **ATT&CK** = adversary behavior/technique when relevant (e.g. T1190 Exploit Public-Facing Application, T1552 Unsecured Credentials). Use for threat context, not as a vuln taxonomy.
- **CAPEC** = attack pattern (how the weakness is exploited).
- **CVE/KEV/EPSS** = known vulnerability / active exploitation / exploitation likelihood signal for dependencies or products.
- **D3FEND** = defensive countermeasure (when recommending detection/hardening).

## Self-lookup (when you are unsure)

1. Identify the asset and weakness type (input handling, auth, crypto, config, supply chain, secrets, cloud, container, CI/CD, AI/LLM, etc.).
2. Open the matching primary source above and confirm the current name/version.
3. For an OWASP topic, prefer the Cheat Sheet Series page for the exact topic (search within https://cheatsheetseries.owasp.org/index.html).
4. For a weakness, resolve the CWE first, then map to OWASP/ASVS/WSTG as needed.
5. For a dependency CVE, check NVD/CVE record, CISA KEV (exploited?) and EPSS (likelihood).
6. For threat modeling, map realistic behaviors to ATT&CK and defenses to D3FEND.
7. Record the source URL and the date/version checked in the finding/report.

## Notes

- Do not treat Top 10 / Top 25 as a complete test plan.
- Do not claim compliance with ASVS/SSDF/CIS/NIST unless you checked the actual requirements/controls.
- ATT&CK is for adversary behavior/threat modeling; it complements (not replaces) AppSec testing.
- Prefer stable/versioned references in durable reports.
- When a source has "draft" status, do not present it as final.
