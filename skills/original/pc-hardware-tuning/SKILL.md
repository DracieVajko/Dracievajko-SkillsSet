---
name: pc-hardware-tuning
description: "Use when tuning or diagnosing PC hardware: undervolt, overclock, power limits, fan curves, thermals, stability. Audit first, change one variable, validate, roll back."
version: 1.2.0
author: DracieVajko
authorship: original
tags: [pc-tuning, undervolt, overclock, hardware, thermal, stability, windows, linux]
category: engineering-3d
---

# PC Hardware Tuning

Evidence-driven CPU, GPU and RAM tuning. The goal is a stable, cooler, quieter
machine - not a bigger benchmark number. Every change is one variable, measured,
stress-tested and reversible.

## When to Use

- "undervolt my CPU / GPU", "overclock it", "set a fan curve", "raise the power limit"
- a laptop or desktop that throttles, runs hot or gets loud under load
- battery-life or idle-power tuning
- designing or reviewing a PC optimization tool or agent workflow
- NOT for: app-level performance (use `low-memory-app-architecture`), general
  Windows slowness with no tuning intent (use `windows-performance-diagnostics`),
  or hardware buying advice.

## Prerequisites

- Admin rights; hardware sensors available (HWiNFO on Windows, `sensors` or
  `powermetrics` elsewhere)
- Vendor tool support confirmed for the exact CPU/GPU model
- A stability-test set and a known way back (vendor profile, BIOS defaults)
- For laptops: charger connected and the model's cooling limits known
- App-by-app usage and automation surfaces: `references/app-usage.md`
- Rules, capability limits and undervolt/overclock playbooks:
  `references/optimization-rules.md`

## Procedure

### Step 1 - Inventory and baseline (read-only)

Run `scripts/hardware-inventory.ps1` on Windows. Record one baseline table:

- CPU, GPU, RAM modules and speed, storage, BIOS version/date
- active power plan, AC/battery state
- idle: package power, clocks, temperatures, fan RPM
- one repeatable benchmark (Cinebench, 3DMark, or the real workload)

No baseline, no tuning. "It feels faster" is not evidence.

### Step 2 - State the objective and risk tier

| Objective | Typical lever | Risk |
|---|---|---|
| Lower temps/noise at same performance | Undervolt, fan curve | Low-medium |
| More performance in a thermal-limited laptop | Power limits, undervolt | Medium-high |
| Longer battery life | Power plan, PL/PPT limits | Low-medium |
| Stable RAM at rated speed | XMP/EXPO | Medium |
| Manual RAM timings | Timings, voltage | High (data corruption) |
| More GPU headroom | Core/memory offset or curve | Medium |

Proceed only when the baseline shows a real problem: thermal throttling,
power-limit throttling, unstable clocks, excessive fan noise, or a workload
clearly limited by one component.

### Step 3 - Prefer the low-risk levers first

1. Power plan or platform profile (balanced / performance / power-saver).
2. Background load and startup items (see `windows-performance-diagnostics`).
3. Fan curve: smooth ramp, no aggressive steps, no zero-RPM if the case needs airflow.
4. Dust, vents, surface, ambient temperature, and - if capable - repaste.
5. Only then voltage, clock and power-limit changes.

### Step 4 - Change one variable at a time

- CPU (AMD): Curve Optimizer per core in steps of 5; test each core before all-core.
- CPU (Intel): core voltage offset in small steps; watch for clock stretching and
  WHEA errors, not just crashes.
- GPU: fixed-voltage curve point or a small core offset; memory offset separately.
- RAM: XMP/EXPO first. Manual timings only with a backup and a full memory test.
- Laptop power: PL1/PL2 (Intel) or PPT/TDC/EDC (AMD) through the vendor tool; do
  not exceed what the cooling can remove.

Write down the old value and the new value every time.

### Step 5 - Validate stability

- CPU: OCCT CPU, Prime95 Small FFT, y-cruncher. 30-60 min per step; 2 h+ for a
  keeper profile.
- GPU: 3DMark stress test (pass >= 97%), FurMark, then a real game.
- RAM: MemTest86+ 4+ passes or TestMem5 (anta777) overnight; zero errors.
- Check Event Viewer: WHEA-Logger (17, 18, 19, 47), Kernel-Power 41, display TDR 4101.
- Any WHEA error, artifact or test failure = revert the last step immediately.

A profile is "stable" only after the full test set passes - not after it boots.

### Step 6 - Compare and record

Re-run the same benchmark and record: score, max temperature, package power,
average clock, fan noise, stability duration, error count. Keep the profile only
if it wins on the objective without losing stability.

### Step 7 - Rollback

Keep a named stock profile in the vendor tool, screenshot BIOS values, and know
the CMOS-reset procedure for the board. If Windows becomes unstable, boot into
BIOS safe defaults before chasing drivers.

## Rules & Constraints

- NEVER flash BIOS/firmware or exceed vendor voltage limits autonomously. Propose
  it, explain the risk, and wait for explicit consent.
- NEVER disable thermal protection, watchdog timers or error correction to win a
  benchmark.
- Automate only what is actually automatable. CLI tools (nvidia-smi, powercfg,
  RyzenAdj, cpupower, TLP) can be scripted. GUI-only tools (Afterburner,
  ThrottleStop, Ryzen Master) are operable only when the runtime provides
  desktop automation (mouse/keyboard). Without it, hand over exact steps; with
  it, still require approval before risky settings and verify the result in the
  tool's own telemetry - a click is not evidence that a setting was applied.
  See the capability matrix in `references/optimization-rules.md`.
- Laptop firmware may simply not expose a setting. That is an answer, not a
  reason to bypass it.
- Stress-test attended; a crashed run can take unsaved work with it.
- Back up before RAM tuning - RAM instability corrupts data silently.

## Anti-Patterns

- Applying a forum profile wholesale to different silicon.
- Registry cleaners or "PC booster" tools as a tuning step.
- Judging stability by booting and playing for five minutes.
- Max fans permanently: noise and bearing wear for little thermal gain.
- Comparing before/after at different ambient temperatures or power plans.

## Verification

Present a before/after table (clocks, temps, power, benchmark, error count) and
state explicitly which tests were run, for how long, and which were not.

## Related Skills

- `windows-performance-diagnostics` - when the problem is the OS, not the hardware
- `low-memory-app-architecture` - when the problem is the app, not the machine
- `local-llm-optimization` - GPU power limits and offload interact with inference

## Version History

| Version | Date | Changes |
|---------|------|---------|
| 1.0.0 | 2026-12-07 | Initial release |
| 1.1.0 | 2026-12-07 | Added app usage guide, optimization rules and undervolt/overclock playbooks |
| 1.2.0 | 2026-12-07 | Desktop automation is now a conditional capability; GUI result must be verified |
