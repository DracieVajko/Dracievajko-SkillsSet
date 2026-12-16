# Framework selection - desktop and mobile UI

RAM ratings are qualitative expectations, not benchmark results. They are useful
for shortlisting; the decision must come from `SKILL.md` Step 4 measurements.

## Desktop / cross-platform

| Framework | Language | Platforms | RAM potential | Best for | Caveats |
|---|---|---|---|---|---|
| Tauri 2 | Rust + JS/TS | Windows, Linux, macOS, Android, iOS | Very good | Web-team productivity, rich UI, mobile too | System WebView differs per OS; each window can be heavy |
| Slint | Rust/C++ | Desktop, Android, iOS, embedded | Excellent | Low-RAM tools, embedded, native feel | Own UI language; check license for your distribution |
| egui/eframe | Rust | Desktop, web, Android | Very good | Dashboards, monitors, technical tools | Immediate mode; not a native widget set |
| Iced | Rust | Desktop | Very good | Elm-style desktop apps | Smaller ecosystem |
| Dioxus | Rust | Desktop, Android, iOS, web | Good | React-like Rust UI | Android uses WebView by default |
| GPUI | Rust | Desktop | Very good | GPU-accelerated desktop | Young ecosystem |
| Floem / Freya / Xilem | Rust | Desktop | Good | Experimentation | Young; verify maturity |
| Qt/QML | C++/Python | Desktop, Android, embedded | Very good | Serious cross-platform products | Licensing (LGPL/commercial) and deployment size |
| Flutter | Dart | Desktop, Android, iOS, web | Medium-good | One UI everywhere | Own renderer; memory heavier than native |
| Compose Multiplatform | Kotlin | Desktop, Android, iOS, web | Medium-good | Kotlin teams, shared UI | Newer desktop story |
| Avalonia | C# | Desktop, Android, iOS | Medium | .NET teams | Memory heavier than Rust native |
| WinUI 3 | C#/C++ | Windows | Good | Windows-native UX | Windows only |
| Wails | Go + web UI | Desktop | Good | Go backend + web UI | WebView cost like Tauri |
| GTK4/libadwaita | Rust/C | Desktop, mostly Linux | Good | Linux-native apps | Platform look differs |
| Electron | JS/TS + Chromium | All desktop | Heavy | Huge ecosystem, existing investment | Bundles Chromium + Node per app |

## Android UI

| Framework | Language | Best for | Caveats |
|---|---|---|---|
| Jetpack Compose | Kotlin | Default modern Android UI | Follow performance guidance |
| Compose Multiplatform | Kotlin | Shared UI with desktop | Verify desktop maturity |
| Flutter | Dart | Cross-platform product UI | Own renderer |
| React Native / Expo | JS/TS | Web-team mobile | Bridge/new architecture matters |
| Capacitor | Web | Wrapping an existing web app | WebView cost |
| Native Views/XML | Kotlin/Java | Legacy maintenance | Migrate when touching heavily |

## Decision tree

1. Must it run on Android, iOS, Windows and the web from one codebase?
   - Kotlin team -> Compose Multiplatform.
   - Web team -> Tauri 2 (or React Native for mobile-first).
2. Is minimum RAM the dominant constraint (embedded, appliance, low-end tablet)?
   - Rust -> Slint or egui.
3. Is it a technical dashboard or monitoring tool? -> egui.
4. Is it a polished consumer desktop app with a web UI team? -> Tauri 2.
5. Is it Android-only? -> Jetpack Compose.
6. Do you already own a large Electron app? -> Profile first; migrate only the hot
   window, not the whole product, unless the numbers justify it.

## Measurement commands

```powershell
# Windows process memory
.\scripts\measure-process.ps1 -Name MyApp -Seconds 15

# Rust binary size and symbols
cargo bloat --release --crates
cargo bloat --release -n 20

# Rust CPU profile
cargo flamegraph --bin myapp

# Android PSS
adb shell dumpsys meminfo com.example.app
```

On Linux use `smem`/`ps_mem` for PSS and `heaptrack` for allocation trails. On
macOS use Activity Monitor's memory column and `leaks`/Instruments.
