---
name: webapp-security-testing-stack
description: Authorized web app security testing stack - XBOW + PentestGPT offensive testing with HAProxy, CrowdSec and OWASP CRS WAF defense-in-depth.
author: DracieVajko
authorship: original
version: 1.0.0
category: security
tags:
  - security
  - pentesting
  - waf
  - owasp-crs
  - haproxy
  - crowdsec
  - xbow
  - pentestgpt
---

# Web App Security Testing Stack

A layered, defense-in-depth setup for **authorized** security testing of web
applications. The stack pairs offensive tooling (XBOW, PentestGPT) with
defensive infrastructure (HAProxy, CrowdSec, OWASP CRS) so that findings can be
validated against the controls that are supposed to stop them.

> **Authorization first.** Only test systems you own or have written
> permission to test. See the `pen-testing` skill for scoping rules.

---

## The components

| Component | Role | Layer |
|-----------|------|-------|
| **XBOW** | Autonomous AI pentesting platform that probes a target web app, chains findings and reports validated vulnerabilities | Offensive |
| **PentestGPT** | LLM-assisted pentesting assistant that reasons through recon, enumeration and exploitation steps interactively | Offensive |
| **Strix** | Open-source AI hacking agents that run autonomous pentest-style attacks (recon, exploit attempts, reporting) against an authorized target | Offensive |
| **HAProxy** | Edge reverse proxy / load balancer; terminates TLS, routes traffic, supports ACLs, rate limiting and stick tables | Defensive edge |
| **CrowdSec** | Collaborative intrusion prevention system: parses logs, makes decisions, bans IPs via "bouncers" | Defensive detection |
| **OWASP CRS** | The Core Rule Set: generic WAF rules for ModSecurity / Coraza; anomaly scoring with paranoia levels | Defensive detection rules |

---

## Reference architecture

```
                       ┌───────────────────────────┐
  Internet ───────────►│        HAProxy            │  TLS termination, ACLs,
                       │  (edge reverse proxy)     │  rate limiting, stick tables
                       └────────────┬──────────────┘
                                    │
                     ┌──────────────▼───────────────┐
                     │  CrowdSec security engine    │  log parsing → decisions
                     │  ├─ AppSec component         │
                     │  │   └─ OWASP CRS (WAF)      │
                     │  └─ HAProxy bouncer          │  ban / challenge IPs
                     └──────────────┬───────────────┘
                                    │
                       ┌────────────▼──────────────┐
                       │   Target web application  │
                       └────────────▲──────────────┘
                                    │
             ┌──────────────────────┴───────────────────────┐
             │ Offensive side (authorized testing only)     │
             │   XBOW  ── autonomous probing + reporting    │
             │   PentestGPT ── assisted reasoning / payloads │
             └──────────────────────────────────────────────┘
```

CrowdSec's AppSec component is designed to run the OWASP CRS rule set, so the
two are complementary rather than competing: CRS provides the signatures,
CrowdSec provides the decision engine, reputation and banning.

---

## 1. HAProxy (edge)

Use HAProxy as the single entry point so every request passes through one place
you can observe and throttle.

Minimal frontend/backend sketch:

```haproxy
global
    log stdout format raw local0

defaults
    mode http
    option httplog
    timeout connect 5s
    timeout client  30s
    timeout server  30s

frontend https_in
    bind *:443 ssl crt /etc/haproxy/certs/site.pem
    # hand the request to CrowdSec's AppSec via its HTTP inspection
    http-request set-header X-Real-IP %[src]
    acl is_api path_beg /api
    # simple rate limit per IP using stick tables
    stick-table type ip size 100k expire 30s store http_req_rate(30s)
    http-request track-sc0 src
    http-request deny deny_status 429 if { sc_http_req_rate(0) gt 100 }
    default_backend app

backend app
    server app1 127.0.0.1:8080 check
```

Practical notes:
- Terminate TLS here; keep the app on plain HTTP behind the proxy.
- Use `stick-table` for per-IP rate limiting (CrowdSec also adds bans).
- Enable `option httplog` so CrowdSec can parse the access log.
- Install CrowdSec's HAProxy **bouncer** so decisions are enforced at the edge.

---

## 2. CrowdSec + AppSec

CrowdSec reads logs, builds decisions, and bouncers enforce them.

```bash
# Install (see upstream docs for your OS), then:
sudo cscli hub update
sudo cscli collections install crowdsecurity/haproxy
sudo cscli collections install crowdsecurity/appsec-virtual-patching
sudo cscli appsec-configs list
sudo cscli bouncers add haproxy-bouncer   # prints an API key for the bouncer
```

Key concepts:
- **Parsers/Scenarios** → turn log lines into "decisions" (ban, captcha).
- **Bouncers** → enforce decisions (HAProxy, nginx, firewall, Cloudflare…).
- **AppSec component** → inline WAF using CRS rules, separate from log-based IP bans.
- **Console** → shared reputation across installs (opt-in).

Verify what is happening:

```bash
sudo cscli decisions list
sudo cscli alerts list
sudo cscli metrics
```

---

## 3. OWASP CRS (WAF rules)

CRS is the rule set, not a product. It runs inside ModSecurity, Coraza, or
CrowdSec's AppSec.

- Start at **paranoia level 1** (few false positives) and raise to 2–3 only
  after tuning.
- **Anomaly scoring**: each rule adds a score; the request is blocked when the
  inbound/outbound threshold is crossed.
- Tune with **rule exclusions** for legitimate app traffic instead of disabling
  whole rule IDs.

```bash
# Typical CRS env knobs (ModSecurity/Coraza style)
export PARANOIA=1
export ANOMALY_INBOUND=5
export ANOMALY_OUTBOUND=4
```

False-positive workflow: run in **DetectionOnly** first, collect blocked
requests, write exclusions for the specific parameter/rule, then re-enable
blocking.

---

## 4. PentestGPT (offensive, assisted)

PentestGPT helps you reason through a target: recon planning, enumeration
checklists, payload ideas, and next-step suggestions. It is a *reasoning aid*,
not an autonomous scanner.

Good usage pattern:
1. Feed it scope and what you already know (ports, stack, auth flow).
2. Ask for a prioritized checklist rather than a payload dump.
3. Execute manually against your authorized target.
4. Have it help you triage results and write the finding up.

Keep a written scope and a stop condition; LLM suggestions can be wrong or
destructive, so validate every command before running it.

---

## 5. Strix (offensive, autonomous AI agents)

[Strix](https://github.com/usestrix/strix) runs AI agents that behave like
human pentesters: they map the target, try exploits and write up findings.
Use it for depth on a specific surface when you want an autonomous agent to
actually attempt exploitation.

Rules:
- Authorized, isolated targets only - a local/staging deployment with
  disposable data, never production.
- Give it a scope (URL, credentials for each role) and a stop condition.
- Reproduce every reported finding manually before you trust it.
- Do not run Strix and Shannon at the same time by default; pick one.
- Do not let it upload private source code to external services.

## 6. XBOW (offensive, autonomous)

XBOW runs continuous, autonomous black-box probing of a web app and reports
validated vulnerabilities with evidence (request/response pairs).

Good usage pattern:
- Point it at a **staging copy**, never production data.
- Give it credentials for each role you want tested (anonymous, user, admin).
- Triage its report: reproduce each finding, confirm impact, dedupe.
- Re-run after fixes to confirm remediation.

Combine the two offensive tools: **XBOW for breadth** (autonomous, continuous),
**PentestGPT for depth** (human-directed reasoning on the findings XBOW
surfaces).

---

## 7. End-to-end workflow

1. **Scope** the target and get written authorization (`pen-testing` skill).
2. **Deploy** HAProxy → CrowdSec(+AppSec/CRS) in front of a staging app.
3. **Baseline**: run CRS in DetectionOnly, collect traffic.
4. **Attack**: run XBOW against staging; drive PentestGPT on interesting spots.
5. **Triage**: every XBOW finding → reproduce → classify (true/false positive).
6. **Tune**: for each true positive, confirm the WAF blocks it; for false positives, add narrow exclusions.
7. **Harden**: fix app code for real vulnerabilities; WAF is defense-in-depth, never the only fix.
8. **Retest**: re-run XBOW + manual payloads; verify blocks and clean traffic.
9. **Report**: findings with evidence, severity, remediation, and WAF coverage status.

---

## Division of responsibility (important)

| Control | What it does | What it does *not* do |
|---------|--------------|----------------------|
| HAProxy | Routing, TLS, rate limiting | Not a WAF by itself |
| OWASP CRS | Signature-based WAF detection | Not vulnerability-free app code |
| CrowdSec | IP reputation, banning, AppSec engine | Not a substitute for patching |
| PentestGPT | Assisted reasoning | Not a scanner; can hallucinate |
| XBOW | Autonomous probing + evidence | Not a guarantee of completeness |

**Rule:** the WAF is a seatbelt, not the fix. A finding blocked by CRS still
needs a code-level remediation.

---

## Quick verification checklist

- [ ] HAProxy logs requests in a format CrowdSec can parse
- [ ] `cscli decisions list` shows bans after attack traffic
- [ ] HAProxy bouncer enforces bans (attacker IP gets 403/429)
- [ ] CRS in DetectionOnly logs anomalies without blocking
- [ ] Legitimate traffic produces zero CRS anomalies at chosen paranoia level
- [ ] XBOW findings reproduced manually and classified
- [ ] Each true positive: blocked by WAF **and** fixed in code
- [ ] Post-fix XBOW re-run shows no reproduction

---

## Common pitfalls

| Pitfall | Symptom | Fix |
|---------|---------|-----|
| Running XBOW on production | Data damage, real bans | Use a staging copy + test accounts |
| Paranoia level 4 on day one | Massive false positives | Start at PL1, tune, then raise |
| Disabling CRS rules wholesale | Blind spots | Use narrow rule/param exclusions |
| WAF as the only fix | Finding returns after bypass | Fix the code too |
| No HAProxy logging | CrowdSec sees nothing | Enable `option httplog` |
| Trusting LLM payloads blindly | Broken/destructive commands | Review every command before running |
| No stop condition | Out-of-scope testing | Written scope + explicit stop rules |

---

## References (upstream, link-only)

- Strix — https://github.com/usestrix/strix
- XBOW — https://xbow.com/
- PentestGPT (GreyDGL) — https://github.com/GreyDGL/PentestGPT
- OWASP Core Rule Set — https://github.com/coreruleset/coreruleset
- HAProxy — https://github.com/haproxy/haproxy
- CrowdSec — https://github.com/crowdsecurity/crowdsec

Related project skills: `pen-testing`, `project-security-audit`,
`agent-skill-security-audit`.
