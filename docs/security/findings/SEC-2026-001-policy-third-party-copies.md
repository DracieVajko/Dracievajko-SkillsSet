---
id: SEC-2026-001
title: Bundled third-party skill copies conflict with link-only policy
severity: medium
confidence: confirmed
status: open
type: policy
affected_path: skills/third-party/
affected_lines: "all"
source: repository-policy-review
disposition: pending-user-decision
---

## What was found

Six skills are stored as full copies under `skills/third-party/`:
apk-reverse, binary-diff, ghidra-reverse, js-reverse, mobile-reverse,
reverse-engineer-anything. The repository policy is link-only for third-party
content (only upstream links and metadata in the repo).

## Why it matters

Bundled copies may carry upstream copyright and license obligations and can
drift from upstream. They also blur authorship boundaries.

## Resolution

Migrated to link-only references in catalog/items.json. The six bundled
copies were removed from skills/third-party/. They are now installed only
from their upstream repositories via git sparse-checkout.

## Scanner

Manual policy review (no scanner).