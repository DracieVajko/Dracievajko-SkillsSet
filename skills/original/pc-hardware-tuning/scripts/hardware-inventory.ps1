<#
.SYNOPSIS
Read-only hardware and system inventory for PC tuning and diagnostics.

.DESCRIPTION
Collects CPU, GPU, memory, storage, BIOS, power and battery information plus
the availability of common tuning/diagnostic tools. It changes nothing. Use it
to establish the baseline described in SKILL.md before touching any setting.

.PARAMETER OutputPath
Optional file to write the report to. Without it the report is printed.

.EXAMPLE
.\hardware-inventory.ps1
.\hardware-inventory.ps1 -OutputPath .\baseline.txt
#>
[CmdletBinding()]
param(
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

$lines.Add("Hardware inventory - $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')")
Add-Value 'Computer' (Invoke-Safely { (Get-CimInstance Win32_ComputerSystem).Model })
Add-Value 'Manufacturer' (Invoke-Safely { (Get-CimInstance Win32_ComputerSystem).Manufacturer })
Add-Value 'User' $env:USERNAME
Add-Value 'Admin session' (Invoke-Safely {
    ([Security.Principal.WindowsPrincipal][Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole(
        [Security.Principal.WindowsBuiltInRole]::Administrator)
})

Add-Section 'Operating system'
Add-Value 'Caption' (Invoke-Safely { (Get-CimInstance Win32_OperatingSystem).Caption })
Add-Value 'Version' (Invoke-Safely { (Get-CimInstance Win32_OperatingSystem).Version })
Add-Value 'Build' (Invoke-Safely { (Get-CimInstance Win32_OperatingSystem).BuildNumber })
Add-Value 'Architecture' $env:PROCESSOR_ARCHITECTURE
Add-Value 'Last boot' (Invoke-Safely { (Get-CimInstance Win32_OperatingSystem).LastBootUpTime })
Add-Value 'Uptime' (Invoke-Safely {
    $boot = (Get-CimInstance Win32_OperatingSystem).LastBootUpTime
    [string]((Get-Date) - $boot)
})

Add-Section 'CPU'
Get-CimInstance Win32_Processor | ForEach-Object {
    Add-Value 'Name' $_.Name
    Add-Value 'Cores / threads' ("{0} / {1}" -f $_.NumberOfCores, $_.NumberOfLogicalProcessors)
    Add-Value 'Max clock (MHz)' $_.MaxClockSpeed
    Add-Value 'Current clock (MHz)' $_.CurrentClockSpeed
    Add-Value 'Socket' $_.SocketDesignation
}

Add-Section 'Memory'
$cs = Invoke-Safely { Get-CimInstance Win32_ComputerSystem }
if ($cs -and $cs.TotalPhysicalMemory) {
    Add-Value 'Total RAM (GB)' ([math]::Round($cs.TotalPhysicalMemory / 1GB, 2))
}
Get-CimInstance Win32_PhysicalMemory | ForEach-Object {
    Add-Value ("Slot {0}" -f $_.DeviceLocator) ("{0} GB {1} MT/s {2}" -f
        [math]::Round($_.Capacity / 1GB, 0), $_.Speed, $_.Manufacturer)
}
Add-Value 'Free RAM (GB)' (Invoke-Safely {
    [math]::Round((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory / 1MB, 2)
})

Add-Section 'GPU'
Get-CimInstance Win32_VideoController | ForEach-Object {
    Add-Value 'Name' $_.Name
    Add-Value 'Driver version' $_.DriverVersion
    Add-Value 'Driver date' $_.DriverDate
    Add-Value 'VRAM (GB, reported)' $(if ($_.AdapterRAM) { [math]::Round($_.AdapterRAM / 1GB, 2) } else { 'n/a' })
}

if (Get-Command nvidia-smi -ErrorAction SilentlyContinue) {
    $lines.Add('')
    $lines.Add('nvidia-smi:')
    & nvidia-smi --query-gpu=name,driver_version,memory.total,memory.used,temperature.gpu,power.draw,power.limit --format=csv 2>$null |
        ForEach-Object { $lines.Add("  $_") }
} else {
    Add-Value 'nvidia-smi' 'not found'
}

Add-Section 'Storage'
Get-CimInstance Win32_DiskDrive | ForEach-Object {
    Add-Value 'Disk' ("{0} | {1} GB | {2}" -f $_.Model,
        [math]::Round($_.Size / 1GB, 1), $_.MediaType)
}
Get-Volume | Where-Object DriveLetter | ForEach-Object {
    Add-Value ("Volume {0}:" -f $_.DriveLetter) ("{0} free of {1} GB" -f
        [math]::Round($_.SizeRemaining / 1GB, 1), [math]::Round($_.Size / 1GB, 1))
}

Add-Section 'BIOS / firmware'
Add-Value 'BIOS vendor' (Invoke-Safely { (Get-CimInstance Win32_BIOS).Manufacturer })
Add-Value 'BIOS version' (Invoke-Safely { (Get-CimInstance Win32_BIOS).SMBIOSBIOSVersion })
Add-Value 'BIOS date' (Invoke-Safely { (Get-CimInstance Win32_BIOS).ReleaseDate })
Add-Value 'Baseboard' (Invoke-Safely { (Get-CimInstance Win32_BaseBoard).Product })
Add-Value 'Secure Boot' (Invoke-Safely { Confirm-SecureBootUEFI })

Add-Section 'Power and battery'
Add-Value 'Active power plan' (Invoke-Safely {
    $out = powercfg /getactivescheme
    ($out -join ' ').Trim()
})
Get-CimInstance Win32_Battery | ForEach-Object {
    Add-Value 'Battery' ("{0}% | {1}" -f $_.EstimatedChargeRemaining, $_.BatteryStatus)
}
Add-Value 'Power source' (Invoke-Safely {
    if ((Get-CimInstance Win32_Battery).BatteryStatus -eq 2) { 'AC' } else { 'Battery or unknown' }
})

Add-Section 'Thermal (best effort)'
Add-Value 'ACPI thermal zone' (Invoke-Safely {
    $zone = Get-CimInstance -Namespace 'root/wmi' -ClassName MSAcpi_ThermalZoneTemperature
    (($zone | ForEach-Object {
        '{0} C' -f [math]::Round(($_.CurrentTemperature / 10) - 273.15, 1)
    }) -join ', ')
})

Add-Section 'Tuning and diagnostic tools on PATH'
foreach ($tool in 'nvidia-smi', 'adb', 'cargo', 'rustc', 'node', 'npm', 'python', 'ollama', 'winget', 'git') {
    $cmd = Get-Command $tool -ErrorAction SilentlyContinue
    Add-Value $tool $(if ($cmd) { $cmd.Source } else { 'not found' })
}

Add-Section 'Top processes by working set'
Get-Process | Sort-Object WorkingSet64 -Descending | Select-Object -First 10 |
    ForEach-Object {
        $lines.Add(('  {0,-28} {1,8:N0} MB' -f $_.ProcessName, ($_.WorkingSet64 / 1MB)))
    }

$report = $lines -join [Environment]::NewLine
if ($OutputPath) {
    $report | Set-Content -LiteralPath $OutputPath -Encoding UTF8
    Write-Host "Inventory written to $OutputPath"
} else {
    $report
}
