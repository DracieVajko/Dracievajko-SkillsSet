<#
.SYNOPSIS
Read-only Windows health report for maintenance and repair.

.DESCRIPTION
Collects disk health, free space, pending-reboot state, restore points, temp and
cache sizes, crash dumps, recent critical errors and update/Defender status.
With -Deep (admin) it also runs the read-only DISM /ScanHealth and
sfc /verifyonly checks, which can take a long time. It changes nothing.

.PARAMETER Deep
Also run DISM /ScanHealth and sfc /verifyonly. Requires an elevated session.

.PARAMETER OutputPath
Optional file to write the report to.

.EXAMPLE
.\windows-health-check.ps1
.\windows-health-check.ps1 -Deep -OutputPath .\health.txt
#>
[CmdletBinding()]
param(
    [switch]$Deep,
    [string]$OutputPath
)

$ErrorActionPreference = 'Continue'
$lines = New-Object System.Collections.Generic.List[string]

function Add-Section([string]$title) {
    $lines.Add('')
    $lines.Add("== $title ==")
}

function Add-Value([string]$label, $value) {
    if ($null -eq $value -or "$value".Trim() -eq '') { $value = 'n/a' }
    $lines.Add(('{0}: {1}' -f $label, $value))
}

function Invoke-Safely([scriptblock]$block) {
    $previous = $ErrorActionPreference
    try {
        $ErrorActionPreference = 'Stop'
        & $block
    } catch {
        "n/a ($($_.Exception.Message))"
    } finally {
        $ErrorActionPreference = $previous
    }
}

function Get-FolderSize([string]$path) {
    if (-not (Test-Path -LiteralPath $path)) { return 0 }
    try {
        $sum = (Get-ChildItem -LiteralPath $path -Recurse -Force -File -ErrorAction SilentlyContinue |
            Measure-Object -Property Length -Sum).Sum
        if ($null -eq $sum) { return 0 }
        return [int64]$sum
    } catch { return 0 }
}

$isAdmin = ([Security.Principal.WindowsPrincipal][Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole(
    [Security.Principal.WindowsBuiltInRole]::Administrator)

$lines.Add("Windows health report - $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')")
Add-Value 'Admin session' $isAdmin
Add-Value 'Computer' (Invoke-Safely { (Get-CimInstance Win32_ComputerSystem).Model })
$os = Invoke-Safely { Get-CimInstance Win32_OperatingSystem }
Add-Value 'OS' $os.Caption
Add-Value 'Build' $os.BuildNumber
Add-Value 'Uptime' ([string]((Get-Date) - $os.LastBootUpTime))

Add-Section 'Disk and storage health'
Invoke-Safely {
    Get-PhysicalDisk | ForEach-Object {
        $lines.Add(('  {0} | {1} | health {2} | {3}' -f $_.FriendlyName, $_.MediaType,
            $_.HealthStatus, $_.OperationalStatus))
    }
} | Out-Null
Get-Volume | Where-Object DriveLetter | ForEach-Object {
    $pct = if ($_.Size -gt 0) { [math]::Round(100 * $_.SizeRemaining / $_.Size, 1) } else { 0 }
    Add-Value ("Volume {0}:" -f $_.DriveLetter) ("{0} GB free of {1} GB ({2}% free)" -f
        [math]::Round($_.SizeRemaining / 1GB, 1), [math]::Round($_.Size / 1GB, 1), $pct)
}

Add-Section 'Pending reboot'
$pending = @()
if (Test-Path 'HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\Component Based Servicing\RebootPending') {
    $pending += 'CBS RebootPending'
}
if (Test-Path 'HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\WindowsUpdate\Auto Update\RebootRequired') {
    $pending += 'Windows Update RebootRequired'
}
$pfro = (Get-ItemProperty 'HKLM:\SYSTEM\CurrentControlSet\Control\Session Manager' -Name PendingFileRenameOperations -ErrorAction SilentlyContinue)
if ($pfro) { $pending += 'PendingFileRenameOperations' }
Add-Value 'Pending' $(if ($pending) { $pending -join ', ' } else { 'none detected' })

Add-Section 'Restore points'
$restore = Invoke-Safely { Get-ComputerRestorePoint }
if ($restore -is [System.Array] -or $restore) {
    $restore | Select-Object -Last 5 | ForEach-Object {
        $lines.Add(('  {0} - {1}' -f $_.CreationTime, $_.Description))
    }
} else {
    $lines.Add("  $restore")
}

Add-Section 'Temp and cache sizes (safe cleanup candidates)'
$cachePaths = [ordered]@{
    'User temp'          = $env:TEMP
    'Windows temp'       = "$env:WINDIR\Temp"
    'WER reports'        = "$env:ProgramData\Microsoft\Windows\WER"
    'Thumbnail cache'    = "$env:LOCALAPPDATA\Microsoft\Windows\Explorer"
    'DirectX shader cache' = "$env:LOCALAPPDATA\D3DSCache"
    'Recycle bin'        = 'C:\$Recycle.Bin'
}
foreach ($entry in $cachePaths.GetEnumerator()) {
    Add-Value $entry.Key ("{0:N0} MB" -f ((Get-FolderSize $entry.Value) / 1MB))
}

Add-Section 'Crash dumps'
$minidumps = Get-ChildItem "$env:WINDIR\Minidump" -Filter *.dmp -ErrorAction SilentlyContinue
Add-Value 'Minidumps' ("{0} files, {1:N0} MB" -f @($minidumps).Count,
    ((($minidumps | Measure-Object Length -Sum).Sum) / 1MB))
$full = Get-Item "$env:WINDIR\MEMORY.DMP" -ErrorAction SilentlyContinue
Add-Value 'MEMORY.DMP' $(if ($full) { "{0:N0} MB" -f ($full.Length / 1MB) } else { 'none' })

Add-Section 'Recent critical/system errors (7 days)'
$events = Invoke-Safely {
    Get-WinEvent -FilterHashtable @{ LogName = 'System'; Level = 1, 2; StartTime = (Get-Date).AddDays(-7) } `
        -ErrorAction SilentlyContinue
}
if ($events) {
    $events | Group-Object ProviderName, Id | Sort-Object Count -Descending |
        Select-Object -First 12 | ForEach-Object {
            $lines.Add(('  {0,4}x  {1}' -f $_.Count, $_.Name))
        }
} else {
    $lines.Add('  none')
}

Add-Section 'Windows Update / Defender status'
foreach ($svc in 'wuauserv', 'bits', 'cryptsvc') {
    $service = Get-Service $svc -ErrorAction SilentlyContinue
    Add-Value $svc $(if ($service) { $service.Status } else { 'not found' })
}
$defender = Invoke-Safely { Get-MpComputerStatus }
if ($defender -is [System.Array] -or $defender) {
    Add-Value 'Defender real-time protection' $defender.RealTimeProtectionEnabled
    Add-Value 'Defender antivirus enabled' $defender.AntivirusEnabled
    Add-Value 'Defender signature age (days)' $defender.AntivirusSignatureAge
    Add-Value 'Defender quick scan age (days)' $defender.QuickScanAge
} else {
    $lines.Add("  Defender: $defender")
}

Add-Section 'Deep check (DISM / SFC)'
if (-not $Deep) {
    $lines.Add('  Skipped. Re-run with -Deep in an elevated session for read-only')
    $lines.Add('  DISM /ScanHealth and sfc /verifyonly (can take 10+ minutes).')
} elseif (-not $isAdmin) {
    $lines.Add('  Skipped: -Deep requires an elevated (admin) session.')
} else {
    $lines.Add('  Running DISM /Online /Cleanup-Image /ScanHealth ...')
    & DISM /Online /Cleanup-Image /ScanHealth | ForEach-Object { $lines.Add("  $_") }
    $lines.Add('  Running sfc /verifyonly ...')
    & sfc /verifyonly | ForEach-Object { $lines.Add("  $_") }
}

$report = $lines -join [Environment]::NewLine
if ($OutputPath) {
    $report | Set-Content -LiteralPath $OutputPath -Encoding UTF8
    Write-Host "Health report written to $OutputPath"
} else {
    $report
}
