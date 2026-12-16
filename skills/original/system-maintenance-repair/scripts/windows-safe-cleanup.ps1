<#
.SYNOPSIS
Conservative Windows cache/temp cleanup with a dry run by default.

.DESCRIPTION
Reports the size of safe-to-remove locations and removes them only with -Apply.
It never touches user documents, browser profiles, Windows Update cache or
WinSxS. Crash dumps and the recycle bin are opt-in.

.PARAMETER Apply
Actually delete. Without it the script only reports what would be removed.

.PARAMETER IncludeCrashDumps
Also remove C:\Windows\Minidump\*.dmp and C:\Windows\MEMORY.DMP. Read them first
if you are investigating a crash.

.PARAMETER IncludeRecycleBin
Also empty the recycle bin.

.EXAMPLE
.\windows-safe-cleanup.ps1
.\windows-safe-cleanup.ps1 -Apply
.\windows-safe-cleanup.ps1 -Apply -IncludeRecycleBin
#>
[CmdletBinding(SupportsShouldProcess = $true)]
param(
    [switch]$Apply,
    [switch]$IncludeCrashDumps,
    [switch]$IncludeRecycleBin
)

$ErrorActionPreference = 'Continue'

function Get-PathSize([string]$path, [string]$filter = '*') {
    if (-not (Test-Path -LiteralPath $path)) { return [int64]0 }
    try {
        $sum = (Get-ChildItem -LiteralPath $path -Filter $filter -Recurse -Force -File -ErrorAction SilentlyContinue |
            Measure-Object -Property Length -Sum).Sum
        if ($null -eq $sum) { return [int64]0 }
        return [int64]$sum
    } catch { return [int64]0 }
}

$targets = @(
    [pscustomobject]@{ Name = 'User temp'; Kind = 'children'; Path = $env:TEMP; Filter = '*' }
    [pscustomobject]@{ Name = 'Windows temp'; Kind = 'children'; Path = "$env:WINDIR\Temp"; Filter = '*' }
    [pscustomobject]@{ Name = 'WER reports'; Kind = 'children'; Path = "$env:ProgramData\Microsoft\Windows\WER"; Filter = '*' }
    [pscustomobject]@{ Name = 'Thumbnail cache'; Kind = 'pattern'; Path = "$env:LOCALAPPDATA\Microsoft\Windows\Explorer"; Filter = 'thumbcache_*.db' }
    [pscustomobject]@{ Name = 'DirectX shader cache'; Kind = 'children'; Path = "$env:LOCALAPPDATA\D3DSCache"; Filter = '*' }
)

if ($IncludeCrashDumps) {
    $targets += [pscustomobject]@{ Name = 'Minidumps'; Kind = 'pattern'; Path = "$env:WINDIR\Minidump"; Filter = '*.dmp' }
    $targets += [pscustomobject]@{ Name = 'MEMORY.DMP'; Kind = 'pattern'; Path = $env:WINDIR; Filter = 'MEMORY.DMP' }
}

$mode = if ($Apply) { 'APPLY' } else { 'DRY RUN (use -Apply to delete)' }
Write-Host "Windows safe cleanup - $mode"
Write-Host ''

$rows = @()
$totalBefore = [int64]0
foreach ($target in $targets) {
    $size = Get-PathSize $target.Path $target.Filter
    $totalBefore += $size
    $rows += [pscustomobject]@{ Target = $target.Name; SizeMB = [math]::Round($size / 1MB, 1) }
}

$deliverySize = [int64]0
if (Get-Command Delete-DeliveryOptimizationCache -ErrorAction SilentlyContinue) {
    try {
        $deliverySize = [int64](Get-DeliveryOptimizationStatus -ErrorAction SilentlyContinue |
            Measure-Object -Property FileSize -Sum).Sum
    } catch { $deliverySize = 0 }
    $rows += [pscustomobject]@{ Target = 'Delivery Optimization cache'; SizeMB = [math]::Round($deliverySize / 1MB, 1) }
    $totalBefore += $deliverySize
}

if ($IncludeRecycleBin) {
    $binSize = Get-PathSize 'C:\$Recycle.Bin'
    $rows += [pscustomobject]@{ Target = 'Recycle bin'; SizeMB = [math]::Round($binSize / 1MB, 1) }
    $totalBefore += $binSize
}

$rows | Format-Table -AutoSize | Out-String | Write-Host
Write-Host ("Total candidate: {0:N0} MB" -f ($totalBefore / 1MB))

if (-not $Apply) {
    Write-Host ''
    Write-Host 'Nothing was deleted. Review the list, then re-run with -Apply.'
    return
}

foreach ($target in $targets) {
    if (-not $PSCmdlet.ShouldProcess($target.Path, "Remove $($target.Name)")) { continue }
    try {
        if ($target.Kind -eq 'children') {
            Get-ChildItem -LiteralPath $target.Path -Force -ErrorAction SilentlyContinue |
                Remove-Item -Recurse -Force -ErrorAction SilentlyContinue
        } else {
            Get-ChildItem -LiteralPath $target.Path -Filter $target.Filter -Force -ErrorAction SilentlyContinue |
                Remove-Item -Force -ErrorAction SilentlyContinue
        }
        Write-Host "Cleaned: $($target.Name)"
    } catch {
        Write-Host "Skipped $($target.Name): $($_.Exception.Message)"
    }
}

if (Get-Command Delete-DeliveryOptimizationCache -ErrorAction SilentlyContinue) {
    if ($PSCmdlet.ShouldProcess('Delivery Optimization', 'Delete cache')) {
        try {
            Delete-DeliveryOptimizationCache -Force -ErrorAction Stop
            Write-Host 'Cleaned: Delivery Optimization cache'
        } catch {
            Write-Host "Skipped Delivery Optimization: $($_.Exception.Message)"
        }
    }
}

if ($IncludeRecycleBin) {
    if ($PSCmdlet.ShouldProcess('Recycle bin', 'Empty')) {
        try {
            Clear-RecycleBin -Force -ErrorAction Stop
            Write-Host 'Cleaned: Recycle bin'
        } catch {
            Write-Host "Skipped Recycle bin: $($_.Exception.Message)"
        }
    }
}

$totalAfter = [int64]0
foreach ($target in $targets) { $totalAfter += Get-PathSize $target.Path $target.Filter }
Write-Host ''
Write-Host ("Remaining in targeted locations: {0:N0} MB (approx. {1:N0} MB freed)" -f
    ($totalAfter / 1MB), (($totalBefore - $totalAfter) / 1MB))
