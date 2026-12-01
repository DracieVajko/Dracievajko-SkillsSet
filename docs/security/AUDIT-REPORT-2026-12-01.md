# Audit Report 2026-12-01

## Scope

Full repository audit of Dracievajko-SkillsSet: skills/original (27 skills after
additions), skills/third-party (6 copies), instructions, profiles, AGENTS files,
scripts, workflows, catalog metadata.

## Tools installed and versions

- SkillSpector 2.13.7 (CLI + OpenCode extension)
- SkillEvaluator 1.3.1 (Tier 1, security extras)
- Semgrep 1.187.0
- Trivy 0.76.2
- Gitleaks 8.30.1
- OSV-Scanner 2.7.1

## Scans performed

- SkillSpector recursive scan of skills/original: 27 skills, multi-skill summary.
  Notable: agent-skill-security-audit 83/100 CRITICAL (false positives from
  security terminology), enable-wake-on-lan 45 MEDIUM, prism 35 MEDIUM,
  beyond-vibe-coding 27 MEDIUM. Others low/0.
- Gitleaks: no leaks found.
- Trivy fs: no config files / language packages detected in repo root; no findings.
- OSV-Scanner: scanned scripts/requirements.txt; no issues.
- Semgrep (auto): 16 findings (15 mutable GitHub Action tags, 1 dynamic urllib
  in scripts/check-links.py; plus dependabot missing cooldown).

## Confirmed findings

- SEC-2026-001: bundled third-party skill copies conflict with link-only policy
  (6 skills). Medium, pending user decision.
- Semgrep: mutable action tags in .github/workflows (weak practice, medium).
- Semgrep: dynamic urllib use in scripts/check-links.py (review, likely acceptable).
- Dependabot missing cooldown (weak practice).

## Suspicious / false positives

- SkillSpector YARA/P1/AR3 on agent-skill-security-audit: false positives due to
  the skill describing attack patterns. Disposition: review manually.
- SkillSpector EA2 on multiple skills: "autonomous decision making" style text;
  low risk, review.

## Not tested

- SkillSpector on skills/third-party (not run in this pass; recorded as unverified).
- SkillEvaluator Tier 1 beyond spot check.
- No LLM-backed scanning (local/static only, per policy).
- Dynamic testing not performed.

## Validation results

- validate-frontmatter.py: 0 errors, 10 warnings.
- check-sync.py: OK.
- check-markdown-links.py: 0 broken.
- unittest: 76 tests OK.
- build-collection.py: wrote collection/manifest/unresolved; 120 skills.

## Files created/modified

- skills/original/project-security-audit/SKILL.md (new)
- skills/original/agent-skill-security-audit/SKILL.md (new)
- instructions/modules/security.md (rewritten)
- AGENTS-combined.md (security module synced)
- instructions/opencode/project-template/agent-rules/security.md (synced)
- docs/security/* (new structure)
- scripts/sync-skills.ps1 (fetch fix)
- sync/collection.json, sync/manifest.json, sync/unresolved.md (regenerated)
- sync/machines/randall.json (regenerated)

## Remaining risks

- Six third-party copies remain pending user decision.
- OpenCode SkillSpector extension installed globally; Cindy has shared skills
  guidance only (no verified Cindy plugin).
- Microsoft Defender Code Security: OpenCode compatibility not confirmed.