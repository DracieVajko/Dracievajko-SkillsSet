<#
.SYNOPSIS
Sample a process's memory and CPU use over time (read-only).

.DESCRIPTION
Repeatedly samples working set, private memory, handles, threads and CPU time
for processes matching -Name, then reports min/max/average working set and
private bytes. Use it to compare frameworks or before/after an optimization
with the same workload. It changes nothing.

.PARAMETER Name
Process name (without .exe) or a wildcard pattern.

.PARAMETER Seconds
How long to sample. Default 10.

.PARAMETER IntervalMs
Sampling interval in milliseconds. Default 500.

.EXAMPLE
.\measure-process.ps1 -Name MyApp
.\measure-process.ps1 -Name MyApp -Seconds 30 -IntervalMs 250
#>
[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [string]$Name,
    [int]$Seconds = 10,
    [int]$IntervalMs = 500
)

$ErrorActionPreference = 'Stop'

$targets = Get-Process -Name $Name -ErrorAction SilentlyContinue
if (-not $targets) {
    throw "No running process matches '$Name'. Start the app with the target workload first."
}

$samples = New-Object System.Collections.Generic.List[object]
$deadline = (Get-Date).AddSeconds($Seconds)
$startCpu = ($targets | Measure-Object -Property CPU -Sum).Sum

while ((Get-Date) -lt $deadline) {
    $procs = Get-Process -Name $Name -ErrorAction SilentlyContinue
    if (-not $procs) { break }
    $samples.Add([pscustomobject]@{
        Time        = Get-Date
        WorkingSet  = ($procs | Measure-Object -Property WorkingSet64 -Sum).Sum
        Private     = ($procs | Measure-Object -Property PrivateMemorySize64 -Sum).Sum
        Handles     = ($procs | Measure-Object -Property HandleCount -Sum).Sum
        Threads     = ($procs | ForEach-Object { $_.Threads.Count } | Measure-Object -Sum).Sum
        Count       = @($procs).Count
    })
    Start-Sleep -Milliseconds $IntervalMs
}

if ($samples.Count -eq 0) {
    throw "The process '$Name' exited before any sample was taken."
}

$endCpu = (Get-Process -Name $Name -ErrorAction SilentlyContinue | Measure-Object -Property CPU -Sum).Sum
if ($null -eq $endCpu) { $endCpu = $startCpu }
$cpuSeconds = [math]::Max(0, $endCpu - $startCpu)
$elapsed = ($samples[-1].Time - $samples[0].Time).TotalSeconds
$cpuPercent = if ($elapsed -gt 0) { [math]::Round(100 * $cpuSeconds / $elapsed, 1) } else { 0 }

$ws = $samples | Measure-Object -Property WorkingSet -Minimum -Maximum -Average
$priv = $samples | Measure-Object -Property Private -Minimum -Maximum -Average
$handles = $samples | Measure-Object -Property Handles -Maximum

"Process:        $Name ($($samples[-1].Count) instance(s))"
"Samples:        $($samples.Count) over $([math]::Round($elapsed, 1)) s"
"Working set:    min {0:N0} MB / avg {1:N0} MB / max {2:N0} MB" -f
    ($ws.Minimum / 1MB), ($ws.Average / 1MB), ($ws.Maximum / 1MB)
"Private bytes:  min {0:N0} MB / avg {1:N0} MB / max {2:N0} MB" -f
    ($priv.Minimum / 1MB), ($priv.Average / 1MB), ($priv.Maximum / 1MB)
"Max handles:    $($handles.Maximum)"
"CPU (avg):      $cpuPercent %  ($([math]::Round($cpuSeconds, 1)) s over $([math]::Round($elapsed, 1)) s)"
