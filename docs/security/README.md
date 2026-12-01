# Security Architecture

This directory documents the security tooling, audit methodology and findings
for the Dracievajko-SkillsSet repository and its installed environments.

## Layers

1. **Agent skills and plugin security** - inspect SKILL.md, scripts, MCP
   servers, plugin config, permissions, provenance.
2. **Application and repository security** - SAST, SCA, secrets, IaC, CI/CD,
   configuration.
3. **AI agent and automation security** - OpenCode/Cindy config, tool access,
   shell/browser/filesystem access, credentials, context poisoning.

## Tools

See `TOOLING.md` for the full list, upstream URLs, versions and requirements.

## Methodology

See `AUDIT-METHODOLOGY.md`.

## Findings

Individual findings live in `findings/`. The index is `SECURITY-REGISTER.md`.

## Audit reports

- `AUDIT-REPORT-2026-12-01.md` - first full audit summary.