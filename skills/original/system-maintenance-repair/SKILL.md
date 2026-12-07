---
name: system-maintenance-repair
description: "Use when cleaning, repairing or troubleshooting a Windows PC or Android phone: temp/cache cleanup, disk space, DISM/SFC, boot and update repair, BSOD triage, ADB storage and battery checks."
version: 1.0.0
author: DracieVajko
authorship: original
tags: [windows, android, maintenance, cleanup, repair, dism, sfc, adb, bsod, disk-space]
category: custom
---

# System Maintenance and Repair

Fix a broken or full computer or phone in the right order: evidence first,
cleanup second, repair third, verify last. Never "clean" by deleting things
you do not understand.

## When to Use

- "clean up my PC", "C: is full", "free disk space"
- Windows is broken: update fails, boot problems, BSOD, corruption, hangs
- "repair Windows", "DISM", "SFC", "chkdsk", "Windows Update won't work"
- Android: storage full, battery drain, slow phone, debloat, app problems
- "phone cleanup", "clear cache", "uninstall bloatware"
- NOT for: pure performance diagnosis (`windows-performance-diagnostics`),
  hardware tuning (`pc-hardware-tuning`), a suspected malware incident
  (`project-security-audit` / `pen-testing`).

## Prerequisites

- Windows: admin PowerShell for repair commands; a restore point; backups of
  anything irreplaceable
- Android: ADB (`adb devices` authorized), USB debugging, no root required for
  the safe operations in this skill
- Read `references/windows-repair.md` and `references/android-maintenance.md`
  before touching a broken system - the command order matters

## Procedure

### Step 1 - Define the problem and take a backup

Symptoms ("C: 98% full", "update 0x800f081f", "random BSOD", "phone 2 GB free"),
the last change, and what would be lost if something went wrong. Create a restore
point (Windows) and confirm backups (Android: at least copy photos).

### Step 2 - Triage by layer

| Symptom | Layer | First move |
|---|---|---|
| Disk full | Storage | Find what is big before deleting |
| Update fails / corruption | Image / components | DISM then SFC |
| BSOD / random reboot | Driver / hardware | Minidump + WHEA, not "reinstall Windows" |
| Slow boot | Startup / disk | `windows-performance-diagnostics` |
| Phone storage full | App/media cache | Settings storage, then ADB |
| Battery drain | App / radio | Battery stats, not "booster" apps |
| App crashes | App / data | Clear cache, then data with backup |

### Step 3 - Windows: collect the health report

Run `scripts/windows-health-check.ps1`. Add `-Deep` as admin when you are ready
for the long read-only DISM/SFC verification.

### Step 4 - Clean only what is safe

Run `scripts/windows-safe-cleanup.ps1` first (report only), review the numbers,
then `-Apply` after approval. It removes only: user/Windows temp, WER reports,
thumbnail and DirectX shader caches, Delivery Optimization cache, and - only
with explicit switches - crash dumps and the recycle bin. It never touches user
documents, browser profiles, Windows Update cache or WinSxS.

### Step 5 - Repair (Windows, in this order)

1. `DISM /Online /Cleanup-Image /ScanHealth`
2. `sfc /verifyonly` (read-only) -> `sfc /scannow` if it reports problems
3. `DISM /Online /Cleanup-Image /RestoreHealth` if DISM reports corruption
4. `sfc /scannow` again after a successful RestoreHealth
5. Only then Windows Update repair, `chkdsk`, or boot repair

The exact commands, logs and last resort (in-place upgrade) are in
`references/windows-repair.md`.

### Step 6 - Android: inspect before removing

Use the read-only commands in `references/android-maintenance.md`: device info,
storage, package list, battery stats. Use a maintained GUI debloater (Universal
Android Debloater NG, Canta with Shizuku, Hail) instead of raw `pm uninstall`
unless you have a restore list. `pm uninstall --user 0 <pkg>` is reversible with
`cmd package install-existing <pkg>` - keep the list.

### Step 7 - Verify and report

Before/after: free space, error count, boot time, battery stats over a real
discharge, update result. State what was not verified.

## Platform notes

### Linux

- Evidence: `journalctl -b -p err`, `systemd-analyze blame`, `dmesg`, `smartctl -a`.
- Space: `ncdu`, then package caches (`apt clean`, `dnf clean all`, `pacman -Sc`),
  `flatpak uninstall --unused`, old snap revisions, `docker system prune` (consent).
- Repair: `fwupdmgr` for firmware, `fsck` only from a rescue environment for the
  root filesystem, `timeshift` or another backup before changes.
- Keep exactly one power daemon (TLP, TuneD, auto-cpufreq or power-profiles-daemon).

### macOS

- Evidence: `log show --last 1h --style compact`, Activity Monitor, `pmset -g`.
- Space: System Settings > General > Storage, `brew cleanup`,
  `tmutil listlocalsnapshots /` and `tmutil thinlocalsnapshots / <bytes> 4`.
- Repair: Disk Utility First Aid, `softwareupdate --list`, safe mode for triage.
- No SMC/kext hacks on Apple Silicon.


- Back up first. Cleanup and repair can delete rollback options.
- Dry-run before deleting; one category at a time; report what would be freed.
- NEVER delete WinSxS, System32, DriverStore, user documents or app data by hand.
- NEVER disable Defender, updates, or security services as a "fix".
- NEVER use registry cleaners as repair.
- Android: no root by default; never uninstall critical system packages
  (`com.android.systemui`, `settings`, `packageinstaller`, launcher, telephony);
  never `pm clear` an app before backing up its data.
- If a disk is failing (SMART), stop and back up - repair cannot fix hardware.
- If the runtime provides desktop automation (mouse/keyboard), GUI tools become
  operable - but still require explicit approval before risky settings, and
  verify the result in the tool's own telemetry or log, not by "it clicked".

## Pitfalls

- Deleting the Windows Update cache or WinSxS "to free space" and breaking updates.
- Running `chkdsk /r` on an SSD unnecessarily (hours, wear) - use SMART first.
- Reinstalling Windows before reading the minidump.
- Debloating a phone until calls or updates break.
- "Phone booster" and "RAM cleaner" apps - they make things worse.
- Driver Verifier can cause a boot loop - always have WinRE recovery first.

## Verification

A before/after table (free space, error events, update status, battery, boot) and
an explicit list of what was not tested.

## Related Skills

- `windows-performance-diagnostics` - when the machine is slow but not broken
- `pc-hardware-tuning` - thermals, power, instability under load
- `project-security-audit` - when malware or persistence is suspected
- `android-adb-control` (if installed) - driving an Android device safely

## Version History

| Version | Date | Changes |
|---------|------|---------|
| 1.0.0 | 2026-12-07 | Initial release |
