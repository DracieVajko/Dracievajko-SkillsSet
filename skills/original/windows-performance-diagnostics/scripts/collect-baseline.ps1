<#
.SYNOPSIS
Read-only Windows performance baseline for diagnostics.

.DESCRIPTION
Collects the evidence described in SKILL.md: system load, top processes,
startup commands, problem devices, recent system/application errors, WHEA and
disk warnings, power plan and disk space. It changes nothing.

.PARAMETER Days
How many days of event log history to inspect. Default 7.

.PARAMETER OutputPath
Optional file to write the report to. Without it the report is printed.

.EXAMPLE
.\collect-baseline.ps1
.\collect-baseline.ps1 -Days 2 -OutputPath .\baseline.txt
#>
[CmdletBinding()]
param(
    [int]$Days = 7,
    [string]$OutputPath
)

$ErrorActionPreference = 'Continue'
$lines = New-Object System.Collections.Generic.List[string]
$startTime = (Get-Date).AddDays(-$Days)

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

$lines.Add("Windows performance baseline - $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss') (last $Days day(s))")

Add-Section 'System'
$os = Invoke-Safely { Get-CimInstance Win32_OperatingSystem }
Add-Value 'Caption' $os.Caption
Add-Value 'Build' $os.BuildNumber
Add-Value 'Last boot' $os.LastBootUpTime
Add-Value 'Free physical RAM (GB)' $(if ($os) { [math]::Round($os.FreePhysicalMemory / 1MB, 2) })
Add-Value 'Total visible RAM (GB)' $(if ($os) { [math]::Round($os.TotalVisibleMemorySize / 1MB, 2) })
Add-Value 'Active power plan' (Invoke-Safely { (powercfg /getactivescheme) -join ' ' })

Add-Section 'Disk free space'
Get-Volume | Where-Object DriveLetter | ForEach-Object {
    Add-Value ("Volume {0}:" -f $_.DriveLetter) ("{0} GB free of {1} GB" -f
        [math]::Round($_.SizeRemaining / 1GB, 1), [math]::Round($_.Size / 1GB, 1))
}

Add-Section 'Top 15 processes by working set'
Get-Process | Sort-Object WorkingSet64 -Descending | Select-Object -First 15 |
    ForEach-Object {
        $lines.Add(('  {0,-28} {1,8:N0} MB  handles {2,5}  threads {3,4}' -f
            $_.ProcessName, ($_.WorkingSet64 / 1MB), $_.HandleCount, $_.Threads.Count))
    }

Add-Section 'Top 10 processes by CPU time (cumulative)'
Get-Process | Sort-Object CPU -Descending | Select-Object -First 10 |
    ForEach-Object {
        $lines.Add(('  {0,-28} {1,10:N1} s  started {2}' -f
            $_.ProcessName, $_.CPU, (Invoke-Safely { $_.StartTime })))
    }

Add-Section 'Startup commands (Win32_StartupCommand)'
$startup = Invoke-Safely { Get-CimInstance Win32_StartupCommand }
if ($startup -is [System.Array] -or $startup) {
    $startup | ForEach-Object {
        $lines.Add(('  [{0}] {1} -> {2}' -f $_.Location, $_.Name, $_.Command))
    }
} else {
    $lines.Add("  $startup")
}

Add-Section 'Problem devices'
$devices = Invoke-Safely {
    Get-CimInstance Win32_PnPEntity | Where-Object { $_.ConfigManagerErrorCode -ne 0 }
}
if ($devices -is [System.Array] -or $devices) {
    $devices | ForEach-Object {
        $lines.Add(('  error {0}: {1}' -f $_.ConfigManagerErrorCode, $_.Name))
    }
} else {
    $lines.Add('  none reported')
}

Add-Section "Recent System errors (last $Days day(s))"
$systemErrors = Invoke-Safely {
    Get-WinEvent -FilterHashtable @{
        LogName = 'System'; Level = 2; StartTime = $startTime
    } -MaxEvents 25 -ErrorAction SilentlyContinue
}
if ($systemErrors) {
    $systemErrors | ForEach-Object {
        $lines.Add(('  {0} [{1}] {2} - {3}' -f $_.TimeCreated, $_.Id, $_.ProviderName,
            ($_.Message -split "`n")[0]))
    }
} else {
    $lines.Add('  none')
}

Add-Section 'WHEA hardware errors'
$whea = Invoke-Safely {
    Get-WinEvent -FilterHashtable @{
        LogName = 'System'; ProviderName = 'Microsoft-Windows-WHEA-Logger'
        StartTime = $startTime
    } -MaxEvents 20 -ErrorAction SilentlyContinue
}
if ($whea) {
    $whea | ForEach-Object {
        $lines.Add(('  {0} [{1}] {2}' -f $_.TimeCreated, $_.Id, ($_.Message -split "`n")[0]))
    }
} else {
    $lines.Add('  none')
}

Add-Section 'Disk and storage warnings (129, 153, 157)'
$diskEvents = Invoke-Safely {
    Get-WinEvent -FilterHashtable @{
        LogName = 'System'; Id = 129, 153, 157; StartTime = $startTime
    } -MaxEvents 20 -ErrorAction SilentlyContinue
}
if ($diskEvents) {
    $diskEvents | ForEach-Object {
        $lines.Add(('  {0} [{1}] {2} - {3}' -f $_.TimeCreated, $_.Id, $_.ProviderName,
            ($_.Message -split "`n")[0]))
    }
} else {
    $lines.Add('  none')
}

Add-Section "Recent application crashes (Event ID 1000, last $Days day(s))"
$crashes = Invoke-Safely {
    Get-WinEvent -FilterHashtable @{
        LogName = 'Application'; Id = 1000; StartTime = $startTime
    } -MaxEvents 15 -ErrorAction SilentlyContinue
}
if ($crashes) {
    $crashes | ForEach-Object {
        $lines.Add(('  {0} - {1}' -f $_.TimeCreated, ($_.Message -split "`n")[0]))
    }
} else {
    $lines.Add('  none')
}

Add-Section 'Kernel-Power 41 (unexpected shutdown)'
$kernelPower = Invoke-Safely {
    Get-WinEvent -FilterHashtable @{
        LogName = 'System'; Id = 41; StartTime = $startTime
    } -MaxEvents 10 -ErrorAction SilentlyContinue
}
if ($kernelPower) {
    $kernelPower | ForEach-Object {
        $lines.Add(('  {0} - {1}' -f $_.TimeCreated, ($_.Message -split "`n")[0]))
    }
} else {
    $lines.Add('  none')
}

Add-Section 'Notes'
$lines.Add('  This is evidence, not a diagnosis. Next: Process Explorer, RAMMap,')
$lines.Add('  Autoruns, LatencyMon, then a WPR/WPA trace while reproducing the symptom.')

$report = $lines -join [Environment]::NewLine
if ($OutputPath) {
    $report | Set-Content -LiteralPath $OutputPath -Encoding UTF8
    Write-Host "Baseline written to $OutputPath"
} else {
    $report
}
