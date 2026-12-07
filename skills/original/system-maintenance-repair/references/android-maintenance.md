# Android maintenance reference

All commands are `adb shell ...` unless stated. They are read-only unless marked
as changing. No root is required for anything in the safe section.

## 0. Prerequisites

```powershell
adb devices -l          # authorize the computer on the phone
adb shell getprop ro.product.model
adb shell getprop ro.build.version.release
```

- USB debugging must be enabled (Developer options).
- The phone must be backed up before any data-changing step: photos via
  `adb pull` or the vendor tool, app data via the vendor backup or Google backup.
- Keep a note of every package you remove.

## 1. Read-only inventory

```powershell
adb shell df -h
adb shell dumpsys meminfo
adb shell dumpsys battery
adb shell dumpsys diskstats
adb shell dumpsys package <pkg> | Select-String -Pattern 'versionName|firstInstallTime|lastUpdateTime'
adb shell pm list packages -3            # third-party apps
adb shell pm list packages -d            # disabled apps
adb shell pm list packages -e            # enabled apps
adb shell dumpsys batterystats --charged # long output; use Battery Historian
```

## 2. Storage cleanup (safe order)

1. Settings > Storage > review categories. Delete media you no longer want.
2. Per-app cache: Settings > Apps > <app> > Storage > Clear cache (not Clear data).
3. Big media folders: `DCIM`, `Download`, `Movies`, `Music`, WhatsApp/Telegram
   media (also inside their own settings).
4. `adb shell pm trim-caches <desiredFreeBytes>` frees app cache space on many
   Android versions - verify with `adb shell pm help`. It never touches app data.
5. Uninstall unused third-party apps: `adb uninstall <pkg>` (user app, reversible
   by reinstalling from the store).

Never use `pm clear <pkg>` for cleanup - it deletes ALL app data (accounts,
messages, saves). Only use it when the user explicitly wants a factory reset of
one app, after a backup.

## 3. Debloat (system apps, reversible)

Prefer a maintained GUI: Universal Android Debloater NG, Canta (with Shizuku),
or Hail. They carry package descriptions and recommended lists.

If you must use raw commands:

```powershell
adb shell pm uninstall --user 0 <pkg>       # removes for this user only
adb shell cmd package install-existing <pkg> # restores it
```

Rules:
- One package at a time, test calls, Wi-Fi, Bluetooth, updates and the launcher.
- NEVER remove: `com.android.systemui`, `com.android.settings`,
  `com.android.packageinstaller`, the launcher, telephony/service providers,
  `com.google.android.gms` (if apps depend on it).
- Some apps break after an OTA update and come back - re-check after updates.
- Keep the restore command list in a file.

## 4. Battery drain

1. `adb shell dumpsys battery` for health/level/status.
2. `adb shell dumpsys batterystats --charged > stats.txt`, open in Battery Historian
   (web) or read the top wake locks and processes.
3. Settings > Battery > usage by app; restrict background for the worst offender
   instead of installing a "battery saver".
4. Radios: weak signal and GPS are real causes. Airplane mode comparison is a
   valid experiment.
5. Do not use task killers or "RAM booster" apps.

## 5. Performance

```powershell
adb shell dumpsys gfxinfo <pkg>
adb shell dumpsys meminfo <pkg>
```

Use Perfetto / Android Studio Profiler for traces. `adb shell setprop debug.hwui.profile true`
is a debug toggle, not a user optimization - remove it afterwards.

## 6. Security check

```powershell
adb shell dumpsys package <pkg> | Select-String -Pattern 'requested permissions|granted=true'
adb shell pm list packages -3
adb shell settings get global package_verifier_enable
```

- Review sideloaded APKs and accessibility-service grants (a common malware vector).
- Keep Play Protect on. Do not disable verification to install something.
- For a suspected compromise, back up what matters, remove suspicious apps,
  revoke device admins, and consider a factory reset.

## 7. What ADB cannot do without root

- Read another app's private data.
- Change kernel settings, governors or voltages.
- Remove system packages for all users (only `--user 0`).
- True deep clean of app-owned caches outside the documented APIs.

If the user asks for root, treat it as a separate, explicit decision with
bootloader-unlock and warranty consequences - never a default.

## 8. iOS note

There is no general ADB equivalent. Use Finder/iTunes backups, Settings >
General > iPhone Storage for cleanup, and the built-in Battery/Privacy reports.
Do not promise filesystem-level maintenance on iOS.
