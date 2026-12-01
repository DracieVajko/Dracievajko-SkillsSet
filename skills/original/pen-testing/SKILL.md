---
name: pen-testing
description: "Authorized penetration testing: scoping, recon, scanning, controlled testing, reporting. Refuses targets without written approval."
version: 1.1.0
author: DracieVajko
tags: [security, penetration-testing, recon, reporting, authorization]
category: custom
source_repository: https://github.com/DracieVajko/Dracievajko-SkillsSet
source_file: skills/original/pen-testing/SKILL.md
license: MIT
local_modifications: original
verification_status: verified
authorship: original
---

# Pen-Testing

Authorized, non-destructive testing to find weaknesses before attackers do.
Structured engagement: authorization gate → five phases → remediation report.
Findings must be reproducible, in-scope and useful to defenders.

## Authorization Gate (read first)

Start only when all three are true:
1. **Ownership/permission** — user owns the target or has written owner
   approval (contract, bug-bounty scope, sanctioned assessment, owned lab).
2. **Explicit scope** — assets (hosts, domains, apps, accounts), locations,
   time window, permitted techniques.
3. **Rules of engagement** — forbidden actions (destructive tests, DoS,
   contacting employees), breakage procedure, stop rule for critical findings.

If any is missing, ask one precise question listing what is missing. If the user
cannot show ownership/authorization, refuse; explain written approval is
required; offer a defensive alternative (hardening checklist, public-CVE review,
sandbox assessment). Silence, prior login or "I have access" is not
authorization.

## When to use

Owned homelab/app/server/cloud/network; "check if my setup is vulnerable";
sanctioned assessment; practice on deliberately vulnerable labs. Do not use to
access third-party accounts/devices/systems, recover accounts, or probe an
employer's infrastructure without documented approval.

## Prerequisites

Scope document or complete in-chat agreement; controlled lab or written
permission; only tools actually available at runtime (prefer config review,
version lookup, code inspection before active probing); current knowledge of
OWASP Top 10, CIS benchmarks, vendor advisories.

## Workflow

Five phases in order; every phase leaves a written, timestamped evidence trail.
The report is assembled from it.

### 1. Recon
Understand attack surface before touching it. Passive first: public docs, DNS,
certificate transparency, banners, user-supplied repos, exposed metadata. Build
asset inventory (hosts, services, domains, apps, admin interfaces,
integrations). No packets to target before the gate closes. Social-context data
only with explicit rules-of-engagement approval.
Output: asset inventory + ranked attack surface, each item sourced/timestamped.

### 2. Scan
Map reachability and service identity: versions, TLS config, exposed admin
panels, default/stale endpoints. Rate-limit; exclude fragile devices (legacy,
printers, ICS) unless in scope. Cross-check versions against public CVE data;
prefer advisory analysis over exploitation. No exploitation yet.
Output: service matrix (asset, service, version, config note, risk); raw tool
output saved with command/date.

### 3. Controlled access
Prove exploitability with the least invasive method. Stop at proof; read-only
demonstration is the target. Writing data needs explicit ROE approval; deleting
is out. Large stores: sample 1–3 rows, mask values, never retain user data. Web
checks: auth flows, sessions, broken access control, injection points,
misconfig — report class and location, do not weaponize.
Output: finding record (vuln, proof, asset, impact); timestamped transcript.

### 4. Escalate (blast radius)
Ask what the foothold reaches, what an attacker chains next, where crown jewels
are. Document the likely chain with evidence at each demonstrated step. No
persistence. Produce a blast-radius analysis: one employee account + one exposed
app + one weak password — how much damage?
Output: privilege/lateral map + blast-radius narrative with proof per step.

### 5. Report
The report is the deliverable. Structure:
```text
# Penetration Test Report - <target>
## Executive Summary (business language; biggest risk first)
## Scope and Authorization (assets, window, ROE, evidence)
## Findings (one per: ID/title, severity High/Medium/Low/Info, assets,
   description + masked PoC, impact, prioritized remediation)
## Blast Radius / Attack Path
## Timeline of Testing Activity (timestamped)
## Appendix (raw evidence, retest recommendations)
```
Every severity needs proof; every finding needs an applicable remediation;
recommend retest.

## Focus areas

| Area | Typical weaknesses | Notes |
|---|---|---|
| Web apps | Code/API/form/auth/session/access-control/misconfig bugs | Test server config too |
| Network | Firewall/router config, exposed services, legacy protocols, flat segments | Determines pivot depth |
| Cloud | Misconfig, exposed storage, over-permissive IAM, leaked keys, open SGs | Check identity, not just compute |
| Social engineering | Phishing/pretexting | Needs explicit written approval; no real employee data without consent |

## Hard rules

1. No written authorization/confirmed ownership → no testing; offer defensive
   alternative.
2. Stay in the approved asset list; out-of-scope reachable assets get a note,
   not a test.
3. Non-destructive by default: no DoS, brute-force flooding or destructive PoC
   without explicit scope approval.
4. Stop at proof of access/impact: no persistence, data theft, anti-forensics or
   payload development.
5. Stop and escalate on real personal data exposure at scale, instability, prior
   compromise signs, or an active third-party attack.
6. Never store/copy/print secrets; recommend rotation; treat found secrets as
   compromised.
7. Log every action with timestamps; if it is not logged, do not do it.
8. Respect law and platform terms; flag prohibited techniques in scope.
9. Use only runtime-available tools; never invent tools/params. If a technique
   has no tool, do the manual equivalent and say so.

## Error handling

Scope unclear → one precise question. Target unreachable → verify path/scope
before retry; note it. WAF/rate limit blocks → do not force; record control as
effective. Test degrades service → stop, notify, document, include incident.

## Examples

Authorized homelab: restate scope/stop rule → passive inventory → rate-limited
scan → confirm default creds/unpatched service with read-only proof → blast
radius (flat VLAN reaches NAS) → prioritized report.

Unauthorized request: identify no ownership → refuse → explain written approval
path → offer sanctioned-test request + hardening checklist.

## Anti-patterns

Testing before authorization; raw scanner output as a report; escalating to show
off; missing evidence log; brute-forcing without approval; hoarding credentials;
assuming social-engineering approval from other scope.

## Related skills

`code-reviewer` (source issues), `security-and-hardening` (fixes),
`verification-before-completion` (claims need executed checks) — all link-only.

## Version history

| Version | Date | Changes |
|---|---|---|
| 1.0.0 | 2026-10-21 | Initial five-phase methodology |
| 1.1.0 | 2026-12-01 | Condensed; same rules |