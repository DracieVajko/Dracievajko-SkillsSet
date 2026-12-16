# Tool matrix - hardware monitoring and tuning

Risk reflects the chance of instability or data loss, not the quality of the tool.
Always check the tool's current documentation for the exact CPU/GPU support.

## Windows

| Tool | Purpose | Risk | Notes |
|---|---|---|---|
| [HWiNFO](https://www.hwinfo.com/) | Sensors, clocks, power, inventory | None (read-only) | Start here for every baseline |
| [MSI Afterburner](https://www.msi.com/Landing/afterburner) | GPU clocks, voltage curve, fan curve, overlay | Medium | Works on most GPUs, not only MSI |
| [Universal x86 Tuning Utility (UXTU)](https://github.com/JamesCJ60/Universal-x86-Tuning-Utility) | AMD/Intel CPU tuning, power limits | High | Recently added CLI and MCP support; verify per CPU |
| [ThrottleStop](https://www.techpowerup.com/download/techpowerup-throttlestop/) | Intel CPU undervolt, power limits | Medium-high | Laptop-focused |
| [QuickCPU](https://coderbag.com/product/quickcpu) | CPU power management, parking | Medium | Prefer understanding over "max performance" |
| [AMD Ryzen Master](https://www.amd.com/en/products/software/ryzen-master.html) | Ryzen OC/undervolt, curves | High | Vendor tool, per-CCD controls |
| [RyzenAdj](https://github.com/FlyGoat/RyzenAdj) | Mobile Ryzen power limits | High | CLI; good for automation |
| [CoreCycler](https://github.com/sp00n/CoreCycler) | Per-core stability for PBO/Curve Optimizer | None (test) | Essential before trusting an undervolt |
| [OCCT](https://www.ocbase.com/) | CPU/GPU/RAM stress + telemetry | None (test) | Log sensors during the run |
| [Prime95](https://www.mersenne.org/download/) | CPU stress | None (test) | Small FFT for thermals, blend for memory |
| [y-cruncher](http://www.numberworld.org/y-cruncher/) | CPU/RAM stability | None (test) | Sensitive to memory errors |
| [FurMark](https://geeks3d.com/furmark/) | GPU stress | None (test) | Artifact watch, not a game proxy |
| [MemTest86](https://www.memtest86.com/) | RAM test | None (test) | Bootable; the vendor tool |
| [MemTest86+](https://www.memtest.org/) | RAM test (open source) | None (test) | Overnight, 4+ passes |
| [LatencyMon](https://www.resplendence.com/latencymon) | DPC/ISR latency | None (read-only) | Driver-caused stutter |
| [CrystalDiskInfo](https://crystalmark.info/en/software/crystaldiskinfo/) | SMART / SSD health | None (read-only) | Check before optimizing |
| [CrystalDiskMark](https://crystalmark.info/en/software/crystaldiskmark/) | Disk benchmark | None (test) | |
| [NVIDIA-SMI](https://developer.nvidia.com/nvidia-system-management-interface) | GPU monitoring, supported limits | Low | `nvidia-smi` is already on PATH |

## Linux

| Tool | Purpose | Risk |
|---|---|---|
| [CoreCtrl](https://gitlab.com/corectrl/corectrl) | AMD GPU/CPU tuning | Medium |
| [LACT](https://github.com/ilya-zlobintsev/LACT) | GPU monitoring and tuning | Medium |
| [TLP](https://linrunner.de/tlp/) | Laptop power management | Low-medium |
| [auto-cpufreq](https://github.com/AdnanHodzic/auto-cpufreq) | Automatic CPU profiles | Low-medium |
| [TuneD](https://github.com/redhat-performance/tuned) | Adaptive system profiles | Low-medium |
| [PowerTOP](https://github.com/fenrus75/powertop) | Power analysis | None (audit) |
| [thermald](https://github.com/intel/thermal_daemon) | Thermal management | Low |
| `cpupower` | CPU frequency governor | Medium |
| `perf`, `bpftrace`, `btop`, `smem` | Profiling and memory truth | None |

Run only one power daemon at a time: TLP, TuneD, auto-cpufreq and
power-profiles-daemon conflict.

## macOS

| Tool | Purpose | Risk |
|---|---|---|
| `powermetrics` | CPU/GPU power and frequency | None (read-only, needs sudo) |
| `pmset` | Power management settings | Low-medium |
| `launchctl` | Services and agents | Medium |
| [Stats](https://github.com/exelban/stats) | Open-source monitoring | None |
| [Macs Fan Control](https://crystalidea.com/macs-fan-control) | Fan curves on supported Macs | Low-medium |
| [OnyX](https://www.titanium-software.fr/en/onyx.html) | System maintenance | Low-medium |

macOS exposes far fewer tuning knobs than Windows or Linux; prefer diagnostics
and fixing a real cause over "optimization".
