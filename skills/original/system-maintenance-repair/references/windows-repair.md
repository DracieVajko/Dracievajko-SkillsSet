# Windows repair reference

Order matters: evidence -> safe cleanup -> image repair -> system files -> update
/ boot -> last resort. Every command below is either read-only or marked as
changing.

## 1. Evidence first (read-only)

```powershell
# Disk health - a failing disk is not a software problem
Get-PhysicalDisk | Select-Object FriendlyName, MediaType, HealthStatus, OperationalStatus
Get-CimInstance Win32_DiskDrive | Select-Object Model, Status, Size

# Recent critical/system errors
Get-WinEvent -FilterHashtable @{LogName='System'; Level=1,2; StartTime=(Get-Date).AddDays(-7)} -MaxEvents 50 |
    Group-Object ProviderName, Id | Sort-Object Count -Descending | Select-Object -First 15 Count, Name

# Crashes (BSOD) and unexpected shutdowns
Get-WinEvent -FilterHashtable @{LogName='System'; Id=1001,41} -MaxEvents 20

# Disk warnings
Get-WinEvent -FilterHashtable @{LogName='System'; Id=7,51,129,153,157} -MaxEvents 20
```

- Minidumps: `C:\Windows\Minidump\*.dmp`. Analyze with WinDbg (`!analyze -v`) or
  BlueScreenView. Read the bugcheck code and the blamed driver before acting.
- `C:\Windows\MEMORY.DMP` is the full dump and can be many GB.
- Reliability Monitor (`perfmon /rel`) shows what broke and when.
- CBS log: `C:\Windows\Logs\CBS\CBS.log`. DISM log:
  `C:\Windows\Logs\DISM\dism.log`. They are the evidence for image repair.
- Get-WindowsUpdateLog writes `WindowsUpdate.log` to the desktop.

## 2. Disk space (find before deleting)

Use WizTree, TreeSize or `Get-ChildItem` to find the big consumers:

| Usual culprit | Safe handling |
|---|---|
| Downloads / media | User decides what to delete |
| Hibernation file | `powercfg /h off` if hibernation is not used |
| Page file | Leave managed; change only deliberately |
| System Restore points | `vssadmin list shadowstorage`, keep at least one |
| Docker / WSL VHDX | `docker system prune`, `Optimize-VHD` |
| Windows Update cache | Use Disk Cleanup / Settings, not manual deletion |
| WinSxS | NEVER delete. `Dism /Online /Cleanup-Image /StartComponentCleanup` |
| Browser caches | Clear inside the browser |

`Dism /Online /Cleanup-Image /StartComponentCleanup` is safe but can take a long
time and removes the ability to uninstall old updates. Consent first.

## 3. Image and system-file repair

```powershell
# Admin PowerShell. Read-only checks first.
DISM /Online /Cleanup-Image /CheckHealth      # fast, read-only
DISM /Online /Cleanup-Image /ScanHealth       # slow, read-only
sfc /verifyonly                              # read-only

# Changes:
DISM /Online /Cleanup-Image /RestoreHealth    # repairs the component store
sfc /scannow                                 # repairs protected system files
```

Rules:
- DISM before SFC; SFC after a successful RestoreHealth to finish the job.
- If RestoreHealth fails with a source error, use a matching Windows ISO as
  `/Source:W:\sources\install.wim /LimitAccess` - only with the correct version.
- Never stop a running DISM/SFC, and never run two at once.
- The logs are the evidence; "DISM said something" is not.

## 4. Windows Update repair

```powershell
Get-Service wuauserv, bits, cryptsvc, msiserver
Get-WinEvent -FilterHashtable @{LogName='System'; ProviderName='Microsoft-Windows-WindowsUpdateClient'} -MaxEvents 30
```

Order of attempts:
1. `DISM /RestoreHealth` + `sfc /scannow` (fixes many update failures).
2. Settings > System > Troubleshoot > Other troubleshooters > Windows Update.
3. Reset the update cache only with consent:
   stop `wuauserv`/`bits`/`cryptsvc`, rename `C:\Windows\SoftwareDistribution`
   to `SoftwareDistribution.old`, restart services, retry.
4. Check disk space (updates need several GB) and the system date/time.
5. If it still fails, an in-place upgrade with the current ISO is more reliable
   than endless cache resets.

## 5. Disk check

```powershell
Get-Volume
# Read-only, can take a long time:
chkdsk C:
# Changes, may require a reboot for the system volume:
chkdsk C: /f
```

- Run `chkdsk /r` only when bad sectors are suspected (SMART evidence), not by habit,
  and never unattended on a failing disk.
- Stop and back up if SMART reports reallocated or pending sectors.

## 6. Boot repair (Windows Recovery Environment only)

Only after backing up data:

```
bootrec /fixmbr
bootrec /fixboot
bootrec /rebuildbcd
bcdedit /enum
bcdboot C:\Windows /s S: /f UEFI
```

- Do this from WinRE, not from a running system.
- BitLocker: have the recovery key before touching boot files.
- If the disk is failing, repair is pointless - clone it first.

## 7. Crash / hang triage

1. Read the bugcheck code and the blamed module from the minidump.
2. Common codes: `0x124` = hardware (WHEA), `0x1A` / `0x50` = memory, `0x7E` /
   `0xD1` = driver, `0xEF` = boot device, `0x9F` = power/driver.
3. Check WHEA-Logger events. `0x124` with WHEA points at hardware or firmware.
4. Memory: MemTest86+ overnight if `0x1A`/`0x50` appear.
5. Driver: update or roll back the blamed driver. Driver Verifier only with WinRE
   recovery ready - it can boot-loop.
6. Power: Kernel-Power 41 with no bugcheck = power loss, PSU, battery or driver.
7. Only after the evidence: consider a clean install.

## 8. Last resort: in-place upgrade

Using the matching Windows ISO, run `setup.exe` from the mounted ISO and choose
"Keep personal files and apps". It repairs the system without wiping data. Back
up first - it is still a major operation.

## 9. Malware suspicion

Do not "clean" by hand. Use Defender Offline Scan, a second-opinion scanner, and
the security workflow in `project-security-audit`. Autoruns + Process Explorer
are for evidence, not for blind deletion.

## Do-not list

- Do not delete `C:\Windows\WinSxS`, `System32`, `DriverStore` or `Installer`.
- Do not disable Defender, Firewall or Windows Update to "fix" a problem.
- Do not use registry cleaners.
- Do not run "one-click optimizer" scripts from the internet.
- Do not reinstall Windows before reading the crash dump.
