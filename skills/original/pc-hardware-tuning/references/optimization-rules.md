# Optimization rules, agent capabilities and overclock/undervolt playbooks

## Capability matrix - what an agent may do

| Action | Automatable | Admin | Risk | Rule |
|---|---|---|---|---|
| Read sensors, clocks, event logs, SMART | Yes (CLI/CIM) | Sometimes | None | Always first |
| Parse logs, compare before/after | Yes | No | None | Required for every claim |
| Change power plan | Yes (`powercfg`) | Yes | Low | Record the old GUID |
| Remove a startup item | Yes (registry/task) | Sometimes | Low-medium | One at a time, note the path |
| Disable a service | Yes | Yes | Medium-high | Only with evidence, note how to restore |
| Registry tweak | Yes | Yes | High | Export the key first |
| CPU/GPU power limit | Partly (vendor CLI) | Yes | High | Small steps, validate |
| CPU/GPU voltage offset | Mostly GUI | Yes | High | Per-core tests, WHEA watch |
| RAM timings / XMP | No - BIOS, manual | - | High | Backup, full memory test |
| BIOS settings | No - reboot, manual | - | High | The user does it |
| BIOS/EC/firmware flash | Never autonomous | - | Critical | Explicit consent, vendor file only |
| Click GUI controls | Only with desktop automation | Sometimes | Medium-high | Verify in the app's telemetry, not by "it clicked" |
| Repaste / dust / physical | No | - | - | The user does it |

An agent that cannot click a GUI must say so and hand over exact steps, instead
of pretending a setting was applied. An agent that can click must still prove the
setting took effect.

## Universal rules (every OS)

1. Read-only audit first. Write the baseline down before changing anything.
2. State the problem in measurable terms and the hypothesis for each change.
3. One variable at a time. Record old value, new value, expected effect.
4. Classify risk before acting: none / low / medium / high / critical.
5. Keep a rollback path for every change, and test it if the change is risky.
6. Never disable thermal protection, security features, error correction or
   watchdogs to win performance.
7. Stress-test attended, then verify in the real workload.
8. Compare on the same ambient temperature, power source and workload.
9. Report what was measured, what was not, and what remains uncertain.
10. Back up before RAM, storage or registry work - instability corrupts data
    silently.

## Windows rules

- Create a restore point and export the registry key before any registry or
  service change.
- Never disable Microsoft Defender, Firewall or Windows Update as "optimization".
- Never use registry cleaners as a performance step.
- Distinguish the iGPU from the dGPU: a game may run on the wrong one.
- Laptop power limits are usually controlled by firmware/EC. If the vendor does
  not expose it, that is the answer.
- Watch for: WHEA-Logger 17/18/19/47, Kernel-Power 41, display TDR 4101, disk
  129/153/157.
- Prefer built-in levers first: `powercfg`, startup items, drivers, disk health,
  background tasks.
- Useful read-only commands:
  `powercfg /batteryreport`, `powercfg /energy`, `powercfg /sleepstudy`,
  `Get-CimInstance Win32_PnPSignedDriver`, `Get-WinEvent`,
  `Get-Counter '\Processor(_Total)\% Processor Time'`,
  `wpr`/`wpa` for traces.

## Linux rules

- Run exactly one power daemon: TLP, TuneD, auto-cpufreq or power-profiles-daemon.
- Read `dmesg`, `journalctl -b -p err`, `sensors` and `turbostat` before/after.
- Prefer the kernel's own interfaces (`amd_pstate`, `cpupower`, `amdgpu` sysfs)
  over raw MSR writes.
- Secure Boot can block unsigned tuning modules; do not disable it casually.
- Watch for machine-check errors: `journalctl -k | grep -iE "mce|machine check"`,
  `rasdaemon`.
- Keep a root shell or a recovery path open when changing kernel modules or boot
  parameters. Never tune a remote machine without out-of-band recovery.
- Validate with `stress-ng`, `mprime`, `y-cruncher`, `memtester` and a real workload.
- Rollback: revert the config file, restart the daemon, reboot. Keep the old file.

## macOS rules

- There is no supported undervolt/overclock on Apple Silicon. Do not install SMC hacks.
- Use `pmset`, `powermetrics` and Activity Monitor for diagnosis.
- Fan control only on supported models with Macs Fan Control.
- "Optimizer" apps mostly change caches and settings; measure before believing.

## Undervolt / overclock playbooks

### AMD Ryzen (desktop or laptop)
1. Inventory: CPU model, cooling, whether the vendor exposes PBO/Curve Optimizer.
2. Baseline: idle and load Tctl/Tdie, package power, effective clocks, Cinebench score.
3. Undervolt with Curve Optimizer, negative steps of 5, one core at a time.
4. Stability: CoreCycler per core (30-60 min), then all-core OCCT/Prime95/y-cruncher.
5. Watch clock stretching: if effective clock drops while the core clock stays
   high, the "undervolt" is just throttling - compare HWiNFO effective clocks.
6. Stop on any error, reboot, WHEA, or crash; revert the last step.
7. Power limits (PPT/TDC/EDC) only after the voltage curve is stable; watch
   VRM and SoC temperatures.
8. Rollback: Ryzen Master Reset or BIOS defaults.

### Intel Core
1. Baseline: package power, core temp, package temp, throttling reasons
   (EDP/thermal/PL), Cinebench score.
2. Start with a modest core/cache voltage offset (-30 to -50 mV), watch WHEA.
3. Set PL1/PL2/Tau only if cooling allows; do not raise limits to hide throttling.
4. Newer CPUs may lock undervolting ("Undervolt Protection"). Do not bypass it.
5. CEP (Current Excursion Protection) can turn an unstable undervolt into
   throttling instead of a crash - check effective clocks, not only stability.
6. Stability: OCCT, Prime95 Small FFT, y-cruncher; 30-60 min per step, 2 h final.
7. Rollback: ThrottleStop "Restore defaults" or delete the INI and reboot.

### NVIDIA GPU
1. Baseline: GPU-Z perf-cap reason, core/mem clocks, temp, power, 3DMark score.
2. Undervolt with the Afterburner curve: fixed voltage point, raise frequency,
   flatten above.
3. Validate: 3DMark stress (>= 97% pass), FurMark artifacts, then a real game
   for 20+ minutes.
4. Memory offset separately - memory errors can show as silent corruption or
   crashes much later.
5. Power limit: lower it for quiet/efficiency, raise it only if temperatures allow.
6. Rollback: stock profile or `nvidia-smi -rgc`.

### AMD GPU
1. Baseline: Adrenalin metrics - core clock, memory clock, junction/hotspot,
   power, fan RPM.
2. Undervolt and overclock separately; watch the hotspot, not only the edge temp.
3. Validate: 3DMark, FurMark, then a real game.
4. Rollback: Adrenalin "Reset" or the saved profile.

### RAM
1. XMP/EXPO first - the vendor-rated profile.
2. Manual timings only with a backup and a known CMOS-reset method.
3. Test: MemTest86+ (4+ passes) or TestMem5 anta777, plus y-cruncher; zero errors.
4. On AMD watch FCLK/UCLK; on Intel watch gear mode and VCCSA/VDDQ.
5. Any error means revert - RAM errors corrupt files silently.

### Laptop-specific
- Tune on AC power, with the charger connected.
- CPU and GPU often share heatpipes: GPU load raises CPU temperature and vice versa.
- Many power limits are locked by the EC; do not flash the EC to bypass them.
- VRM temperatures are often not exposed - if you cannot see them, be conservative.
- Battery life tuning is the opposite direction: lower PL/PPT, cap GPU clocks,
  keep the dGPU off when idle (vendor MUX/optimus behavior).

## Optimization plan format

```markdown
## Baseline
- Hardware / OS / BIOS:
- Metric 1 (idle):     Metric 2 (load):     Benchmark:

## Finding
- Symptom:
- Evidence:
- Root cause (confidence):

## Proposed changes (ordered by benefit/risk)
| # | Change | Expected effect | Risk | Rollback |

## Validation
- Test:            Duration:        Pass criteria:

## Result
- Before/after table:
- Not verified:
```
