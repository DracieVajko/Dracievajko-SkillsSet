---
name: agent-skill-security-audit
description: Audits AI agent skills, plugins, MCP servers and agent configurations for prompt injection, excessive permissions, data exfiltration, supply-chain risk and provenance problems. Uses SkillSpector and SkillEvaluator where available; never executes untrusted skills during static inspection.
version: 1.0.0
author: DracieVajko
tags: [security, ai-agents, skills, plugins, mcp, prompt-injection, supply-chain]
category: security
source_repository: https://github.com/DracieVajko/Dracievajko-SkillsSet
source_file: skills/original/agent-skill-security-audit/SKILL.md
license: MIT
local_modifications: original
verification_status: verified
authorship: original
---

# Agent Skill Security Audit

Audit AI agent skills, plugins, MCP server definitions and agent configuration
for security risks. Static inspection only: never execute an untrusted skill,
plugin or MCP server as part of the audit.

## What to inspect

- `SKILL.md` and all supporting files (scripts, references, config).
- Hidden or indirect instructions, prompt injection patterns.
- Tool permissions and declared capabilities.
- Shell and script execution, network requests, data access.
- MCP server definitions and their permissions.
- Plugin configuration and dependency installation steps.
- Arbitrary code execution and obfuscated content.
- Instructions that bypass security controls or claim capabilities the tools
  do not provide.
- Provenance, license and attribution.

## Workflow

1. **Inventory.** List every skill/plugin/MCP server in scope with source
   location and authorship.
2. **Run SkillSpector** (if installed) on each skill directory. Record
   findings with tool version.
3. **Run SkillEvaluator Tier 1** (if installed): structure, security,
   license/provenance, script integrity, dependency risks, unicode/PII,
   harness compatibility, duplicates.
4. **Manual review.** Read full skill content. Check trust boundaries, data
   flows, tool misuse, excessive autonomy, context poisoning risks.
5. **MCP and config review.** Inspect OpenCode/Cindy config, MCP servers,
   allowed tools, filesystem and network access, shell access.
6. **Reporting.** Produce persistent findings and a summary. Classify each
   as keep / review manually / restrict permissions / replace / remove
   (suggestion only).

## Specific checks for agent security

- Prompt injection in skill text or fetched content.
- Instructions to ignore safety rules or exfiltrate data.
- Unbounded shell or filesystem access.
- Network calls to unknown endpoints.
- Secrets or credentials referenced or embedded.
- Skills that install dependencies without pinning.
- Mismatch between claimed and actual capabilities.
- Unicode tricks, hidden text, encoded payloads.
- Third-party content presented as original.
- Missing or unclear license/provenance.

## Tooling

- NVIDIA SkillSpector (priority) for skill scanning.
- NVIDIA SkillEvaluator Tier 1 for quality/security evaluation.
- Semgrep for any bundled scripts.
- Gitleaks/Trivy for secrets in skill repos.

If a tool is unavailable, record the gap rather than skipping silently.

## Output

- Per-skill verdict: keep / review / restrict / replace / remove (suggestion).
- Findings in persistent Markdown format.
- A summary with counts and items requiring user decision.

## Safety rules

- Never execute untrusted skills, plugins or MCP servers during audit.
- Never send private skill contents to external providers without approval.
- Default to local/static/no-LLM operation.
- Do not disable or remove anything; recommend only.