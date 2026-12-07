---
name: low-memory-app-architecture
description: "Use when choosing a UI stack or cutting an app's RAM, startup time, CPU or size: Tauri vs Electron, Slint, egui, Rust profiling, measurement."
version: 1.0.0
author: DracieVajko
authorship: original
tags: [rust, tauri, slint, egui, electron, ram, performance, desktop, android, profiling]
category: development
---

# Low-Memory App Architecture

Framework choice follows measurement, not fashion. Pick the stack from the
workload, then prove the resource claims with the same workload on both options.

## When to Use

- "which UI framework", "Tauri vs Electron", "my Electron app uses too much RAM"
- "make this app faster / lighter", "reduce startup time", "Rust desktop app"
- Windows / tablet / Android app architecture decisions
- NOT for: hardware tuning (`pc-hardware-tuning`) or Windows-level slowness
  (`windows-performance-diagnostics`).

## Prerequisites

- The real workload (not a hello-world) and a machine to measure on
- Rust: stable toolchain, `cargo-bloat`, `cargo-flamegraph`, `samply`
- Android: adb, Android Studio profiler or Perfetto

## Core Principle

Measure five things on the same hardware and workload:

1. idle RAM (working set / PSS)
2. RAM under realistic load
3. cold startup to interactive
4. idle CPU and CPU during interaction
5. install size and UI responsiveness

A framework that wins idle RAM can lose under load, and vice versa. Language
does not decide memory use - architecture and dependencies do.

## Procedure

### Step 1 - Write the workload spec

Screens, lists, images, background work, offline mode, target devices. A
comparison is only valid for this spec.

### Step 2 - Shortlist by constraint

Full table in `references/framework-selection.md`. Default reasoning:

- Web team, rich UI, desktop + mobile, system WebView acceptable -> Tauri 2.
- Native-feeling lightweight UI, low RAM, Rust -> Slint.
- Technical tool, dashboard, immediate mode, fast iteration -> egui.
- Existing React/Electron investment -> keep Electron only if measurement justifies it.
- Android-first, Material 3 -> Kotlin + Jetpack Compose.
- One codebase for Android + desktop -> Compose Multiplatform or Tauri.

### Step 3 - Build the smallest real prototype in two candidates

Same screens, same data, same assets. No framework-specific tricks yet.

### Step 4 - Measure

- Windows: `scripts/measure-process.ps1 -Name <process>` for working set and
  private bytes; Task Manager for startup impact; VMMap for a breakdown.
- Rust: `cargo bloat --release`, `cargo flamegraph`, `samply record`.
- Android: `adb shell dumpsys meminfo <pkg>` (PSS), a Perfetto trace, and
  Macrobenchmark for startup.
- Repeat every measurement at least three times and record a table.

### Step 5 - Optimize only what the profile shows

- Rust release profile: `lto = true`, `codegen-units = 1`, `strip = true`,
  `panic = "abort"`; choose `opt-level = 3` for speed vs `"s"` for size and measure both.
- Skip a full async runtime for a small desktop tool; add it when I/O concurrency needs it.
- Lazy-load screens, virtualize long lists, decode images at display size, cache deliberately.
- Prefer SQLite or redb over a heavy embedded stack unless you need its features.
- Compare the system allocator with mimalloc on the real workload.
- Webview: reuse one window, avoid duplicate processes, keep the DOM small.
- Android: R8, Baseline Profiles, no oversized bitmaps, lazy Compose.

### Step 6 - Decide and document

Record the decision, the numbers, and the trade-offs (team skills, ecosystem,
licensing, maintenance).

## Rules & Constraints

- Do not claim "Rust is faster/lighter" without measurement; architecture dominates language.
- Do not compare different workloads or different hardware.
- Check licenses before adopting a framework (Slint and Qt in particular).
- Never present hello-world benchmarks as evidence.

## Anti-Patterns

- Hello-world benchmarks.
- Optimizing binary size when the bottleneck is startup I/O.
- Rewriting a working app in Rust "for speed" without a profile.
- Ignoring the WebView cost in Tauri.
- Using `unsafe` to win a micro-benchmark.

## Verification

A measurement table (idle/load RAM, startup, CPU, size), the chosen option and
why, and what remains unmeasured.

## Related Skills

- `pc-hardware-tuning` - when the machine itself is the limit
- `windows-performance-diagnostics` - when the OS is the limit
- `local-llm-optimization` - when the app embeds a local inference engine
- `android-profiler`, `jetpack-compose-performance` - Android-specific depth

## Version History

| Version | Date | Changes |
|---------|------|---------|
| 1.0.0 | 2026-12-07 | Initial release |
