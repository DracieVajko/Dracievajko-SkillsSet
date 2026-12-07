---
name: windows-performance-diagnostics
description: Use when Windows is slow, laggy, stuttering or high on RAM, CPU or disk. Gather read-only evidence from processes, startup, drivers, ETW and event logs before changing anything.
version: 1.0.0
author: DracieVajko
authorship: original
tags: [windows, performance, diagnostics, etw, wpa, sysinternals, ram, dpc-latency]
category: development
---

# Windows Performance Diagnostics

Find the real cause of a slow Windows machine with read-only evidence, then fix
one thing and re-measure. The loop is: symptom -> measurement -> hypothesis ->
minimal fix -> same measurement again.

## When to Use

- slow boot, long login, app hangs, stutter, audio crackle
- high idle RAM, CPU or disk usage; "100% disk"; suspected memory leak
- fan spinning at idle; game stutter
- reviewing a proposed "optimization" before it is applied
- NOT for: hardware tuning (`pc-hardware-tuning`) or app memory design
  (`low-memory-app-architecture`).

## Prerequisites

- Sysinternals: Process Explorer, Autoruns, RAMMap, VMMap, Process Monitor
- Windows Performance Toolkit (WPR/WPA) for ETW traces
- An admin PowerShell for some read-only commands
- A reproducible symptom and the time window when it happens

## Procedure

### Step 1 - Define the symptom measurably

"Slow" is not a measurement. Decide: boot seconds, a specific app, a game,
idle CPU, disk queue, or time to open a file. Record the baseline and exact
reproduction steps.

### Step 2 - Collect a read-only baseline

Run `scripts/collect-baseline.ps1`. Then:

- Process Explorer: sort by private bytes and working set; watch CPU over time.
- RAMMap: working set vs standby vs modified vs page file. Is RAM actually
  short, or is Windows just caching (which is healthy)?
- VMMap: private vs shared memory for the suspect process.
- Autoruns: logon items, services, scheduled tasks, drivers, shell extensions.
- Resource Monitor: which process is behind disk or network activity.

### Step 3 - Check drivers, disk and events

- LatencyMon: DPC/ISR latency and the worst driver.
- Event Viewer: System errors (Level 2), WHEA-Logger, Kernel-Power 41,
  disk 129/153/157, display TDR 4101.
- `Get-CimInstance Win32_PnPEntity | Where-Object { $_.ConfigManagerErrorCode -ne 0 }`
  for problem devices.
- CrystalDiskInfo / SMART first: a dying disk looks exactly like "Windows is slow".
- Reliability Monitor: crashes clustered around the slowdown.

### Step 4 - Trace when the cause is not obvious

```powershell
wpr -start CPU -filemode
# reproduce the problem for 10-30 seconds
wpr -stop "$env:TEMP\perf.etl"
```

Open the ETL in WPA and inspect one question at a time: CPU by process, wait
reasons, DPC/ISR, disk I/O, memory pressure. For startup use the boot trace
profile in WPA (or `wpr -start GeneralProfile -filemode` plus a reboot capture).
Microsoft also documents an experimental ETW MCP server for AI-assisted trace
analysis - verify it in the current WPT documentation before relying on it.

### Step 5 - Form one hypothesis with evidence

Good: "Disk queue is at 100% because MsMpEng scans the project folder every
morning, supported by ETW file I/O and Defender events."
Bad: "Windows is bloated."

### Step 6 - Apply the minimal fix

Fix the identified cause: exclude one folder, update one driver, remove one
startup item, add RAM if genuinely short, replace a failing disk. Then repeat
the same measurement. Log: change -> expected effect -> observed effect.

### Step 7 - Report

Symptom, evidence, root cause, fix, before/after numbers, remaining risks.

## Rules & Constraints

- Read-only first. No registry cleaner and no service-disabling spree.
- One change at a time, with the rollback noted.
- Do not disable Defender, Windows Update or security services as "optimization".
- Treat third-party "optimizer" tools as untrusted until reviewed.
- If the disk is failing, stop and back up before any tuning.
- Do not claim a speedup you did not measure.

## Anti-Patterns

- Blaming "RAM usage" when standby cache is healthy.
- Disabling services from a random list.
- Measuring while another benchmark runs.
- Calling a placebo tweak a fix because it "feels faster".
- Chasing 1% CPU while the disk is the bottleneck.

## Verification

Before/after numbers for the same workload, and an explicit list of what was
not tested.

## Related Skills

- `pc-hardware-tuning` - thermals, power limits, undervolt
- `low-memory-app-architecture` - when one app is the memory hog
- `project-security-audit` - when persistence or a suspicious process is suspected

## Version History

| Version | Date | Changes |
|---------|------|---------|
| 1.0.0 | 2026-12-07 | Initial release |
