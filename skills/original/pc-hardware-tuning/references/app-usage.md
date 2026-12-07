# Tuning app usage guide

Per-app: what it changes, how to use it, what an agent can automate, risk and
rollback. Versions and menus change - verify the current UI before following a
step. "GUI-only" means an agent can prepare the steps but cannot click for you.

## Monitoring (read-only, start here)

### HWiNFO (Windows)
- Shows sensors, clocks, effective clocks, power, voltages, fan RPM, and a
  shared-memory interface other tools can read.
- Use: sensors-only mode; enable logging to CSV; add the fields you will compare
  (CPU package power, Tctl/Tdie, per-core effective clock, GPU power, hotspot).
- Automation: CSV log parsing is fully automatable. Do not run it in the same
  session as another monitoring tool that fights for the same sensors.
- Risk: none (read-only).

### LibreHardwareMonitor (Windows, open source)
- Same idea as HWiNFO, scriptable through its local web server and log files.
- Use when you want an open-source, automatable monitor instead of a GUI-only one.

### GPU-Z / CPU-Z / CrystalDiskInfo
- Quick facts: GPU clocks and perf-cap reason, CPU stepping and voltage, disk SMART.
- Read "Perf Cap Reason" in GPU-Z during a load test - it tells you whether you
  are limited by power, temperature, voltage or utilization.

### LatencyMon
- Measures DPC/ISR latency and names the worst driver.
- Use: idle 2-5 minutes, then while reproducing the stutter. High latency with a
  named driver is a clue, not yet a diagnosis.

### Linux
- `sensors` (lm-sensors), `turbostat`, `powertop --html=report.html`,
  `btop`, `smem`, `perf stat`.

### macOS
- `sudo powermetrics --samplers cpu_power,gpu_power -i 1000`,
  Activity Monitor, `pmset -g`.

## GPU tuning (Windows)

### MSI Afterburner + RivaTuner Statistics Server (RTSS)
- Changes: core clock offset, memory offset, power limit, temp limit, fan curve,
  voltage-frequency curve, OSD, profiles.
- Safe sequence:
  1. Save the stock profile (Profile 1) and note stock values.
  2. Enable the OSD for GPU temp, power, core clock, memory clock, fan.
  3. For an undervolt, open the curve editor (Ctrl+F), pick a target voltage,
     raise the frequency at that point, apply, then flatten the curve above it.
  4. Change one thing, run a load test, check for artifacts.
  5. Save the winner as a separate profile and apply-at-startup only after it passes.
- Automation: profiles and hotkeys; there is no full official CLI. Do not edit
  the profile files while the app is running.
- Risk: medium. Rollback: reapply the stock profile / reset.

### NVIDIA App or AMD Adrenalin
- One-click autotuning plus manual controls. Vendor-supported and easier to
  reset than third-party tools.
- Use the automatic scan first, then validate the result yourself - "optimized"
  presets can still be unstable in real workloads.
- Adrenalin exposes undervolt/overclock/VRAM tuning and per-game profiles; watch
  junction/hotspot temperatures on AMD cards.

### nvidia-smi (CLI, Windows and Linux)
```powershell
nvidia-smi -q -d POWER,TEMPERATURE,CLOCK
nvidia-smi --query-gpu=name,power.draw,power.limit,clocks.sm,temperature.gpu --format=csv
nvidia-smi -pl 90            # set power limit in watts (admin; supported GPUs only)
nvidia-smi -lgc 300,1800     # lock graphics clock range (supported GPUs only)
```
- Automation: read-only queries are safe everywhere. `-pl` and `-lgc` are
  system-changing and often locked on laptops. Verify support before relying on them.
- Rollback: `nvidia-smi -rgc` for clocks; restore the original power limit.

## CPU tuning (Windows)

### ThrottleStop (Intel)
- Changes: core/cache voltage offsets, Speed Shift EPP, turbo ratios, PL1/PL2/Tau,
  IccMax, C-states.
- Safe sequence: read everything -> set a modest offset (-30 to -50 mV) -> TS Bench
  + a real workload -> check WHEA -> only then try more.
- Newer Intel CPUs may show "Undervolt Protection" and a locked FIVR. A locked
  firmware setting is a stop sign, not a bypass target.
- Automation: GUI-only; settings persist in an INI and can be started by a
  scheduled task. Editing the INI while the app is closed is possible but risky.
- Risk: medium-high. Rollback: delete the task and the INI, reboot.

### QuickCPU
- Changes: Windows power-plan internals - core parking, frequency scaling,
  processor performance boost mode, latency sensitivity.
- Safe sequence: snapshot the current power plan GUID, change one setting, measure
  idle power and latency, keep only what wins.
- Automation: it drives documented power settings that `powercfg` can also set,
  so prefer `powercfg` in scripts.
- Risk: medium. Rollback: `powercfg -restoredefaultschemes` or reactivate the old plan.

### AMD Ryzen Master (AMD)
- Changes: PBO limits (PPT/TDC/EDC), Curve Optimizer per core, memory timings,
  and saves profiles.
- Safe sequence: stock profile saved -> undervolt via Curve Optimizer in steps of
  5 -> per-core test with CoreCycler -> all-core test -> only then memory.
- Laptop support is often absent or limited.
- Automation: GUI-only. Risk: high. Rollback: "Reset" and reboot.

### Universal x86 Tuning Utility (UXTU)
- Changes: CPU power limits and curve presets for AMD/Intel; recently gained CLI
  and MCP support (verify in your installed version).
- Safe sequence: identify the exact CPU -> apply a conservative preset -> validate
  -> adjust.
- Automation: check `--help` of the installed version; if CLI exists, script it
  with logging. Risk: high. Rollback: reset to defaults, reboot.

### RyzenAdj (AMD mobile, Windows/Linux)
```powershell
ryzenadj --info
ryzenadj --stapm-limit=25000 --fast-limit=30000 --slow-limit=28000 --tctl-temp=90
```
- Changes: mobile Ryzen power limits and temperature target.
- Needs admin, a supported SMU and sometimes a kernel module on Linux.
- Risk: high - the numbers are milliwatts and celsius. Keep a log of stock values
  from `--info`. Rollback: reapply the stock values and reboot.

## GPU/CPU tuning (Linux)

### CoreCtrl / LACT (AMD GPU, GUI)
- Power profile, clocks, fan curve, per-app profiles.
- One of them, not both. Snapshot stock settings before changing.
- Risk: medium.

### amdgpu sysfs (advanced)
- Under `/sys/class/drm/card*/device/`:
  `power_dpm_force_performance_level`, `pp_dpm_*`, `hwmon/hwmon*/pwm1`.
- Read first; write only one file at a time; values are driver-specific.
- Desktop RDNA overdrive (`pp_od_clk_voltage`) is not available on most laptops.
- Risk: high if you write voltage tables. Rollback: reboot restores defaults.

### cpupower / amd_pstate
```bash
cpupower frequency-info
cpupower frequency-set -g powersave   # or performance/schedutil
cat /sys/devices/system/cpu/amd_pstate/status   # active | passive | disabled
```
- Low-medium risk, easily reverted. Prefer these over raw MSR writes.

### TLP / auto-cpufreq / TuneD / power-profiles-daemon
- Pick exactly one. They fight each other over the same knobs.
- TLP: `/etc/tlp.conf` (or `/etc/tlp.d/*.conf`), inspect with `tlp-stat -b -t`.
- auto-cpufreq: `auto-cpufreq --monitor`, `--install`.
- TuneD: `tuned-adm list`, `tuned-adm profile <name>`, `tuned-adm active`.
- power-profiles-daemon: `powerprofilesctl`.
- Rollback: uninstall or disable the daemon, restore the old config, reboot.

### stress-ng / memtester / rasdaemon
- `stress-ng --cpu 0 --verify --metrics-brief` for CPU validation.
- `rasdaemon` or `journalctl -k | grep -iE "mce|machine check"` for hardware errors.
- Risk: none (tests).

## macOS

- `pmset -g` to read power settings; `pmset -b` / `-c` to view battery/AC groups.
- `powermetrics` for CPU/GPU power and frequency.
- Apple Silicon has no supported undervolt/overclock path. Do not install SMC hacks.
- Intel Macs: Macs Fan Control only on supported models; keep macOS updates intact.
- Risk of "optimizer" utilities is mostly harming battery life or stability, not
  gaining performance.

## Windows debloat and tweak utilities - use with care

### Chris Titus WinUtil
- A menu of installs, tweaks, fixes. Read the exact tweak before applying it.
- Prefer using it as a reference for one operation, not "apply all".
- Automation: it is PowerShell under the hood; copy the single command you need.
- Risk: medium. Rollback: system restore point first.

### O&O ShutUp10++, Winaero Tweaker, BloatyNosy
- Privacy and UI settings, not performance. A privacy tweak can break updates or
  a feature you use. Export/import the settings file and keep the original.

### Autoruns, RAMMap, VMMap, Process Explorer (Sysinternals)
- Autoruns: disable one entry at a time, note the path, re-enable if nothing changes.
- RAMMap: "Empty Standby List" is not an optimization - it throws away cache.
  Read the working set/standby/modified breakdown instead.
- VMMap: private vs shared memory for the suspect process.

### Process Lasso / ParkControl
- CPU affinity, priorities, parking. Useful when a specific process misbehaves;
  not a blanket "speed up Windows" button.
- Keep the original affinity/priority before changing.

## Stress-test automation reality

- Fully scriptable: y-cruncher, MemTest86+ (boot), stress-ng, nvidia-smi queries,
  log parsing, WPR/WPA traces.
- GUI-first: Prime95, FurMark, OCCT UI, ThrottleStop, Afterburner, Ryzen Master.
- An agent can launch them, wait, read logs and screenshots, but cannot honestly
  claim a stability result without the test actually completing error-free.
