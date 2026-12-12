#Requires -Version 5.1
<#
.SYNOPSIS
Export one folder from a git clone without checking out the work tree.

.DESCRIPTION
`git checkout` refuses to run when any path in the checked-out tree is
invalid on Windows (for example a file name containing a double quote), even
when sparse-checkout only asks for a different folder. This helper reads the
requested folder straight from the object database instead:

  * `git ls-tree -r <Ref> -- <Path>` lists the blobs under the folder,
  * `git cat-file blob <sha>` writes each one byte-for-byte,
  * paths that are invalid on Windows are skipped and reported, never written.

A blobless clone works: git fetches a missing blob from origin on demand.
The work tree and the index are not touched.

.PARAMETER CloneDir
Path of the git clone to read from.

.PARAMETER Ref
Branch, tag or commit to export. Defaults to HEAD.

.PARAMETER Path
Folder inside the repository, relative to its root, for example
`skills/spreadsheet`.

.PARAMETER Destination
Folder to write the exported files into. Created when missing.

.EXAMPLE
.\scripts\git-export-path.ps1 -CloneDir $cache\owner__repo -Ref main `
    -Path skills/spreadsheet -Destination $HOME\.agents\skills\spreadsheet
#>
[CmdletBinding()]
param(
    [Parameter(Mandatory)][string]$CloneDir,
    [string]$Ref = 'HEAD',
    [Parameter(Mandatory)][string]$Path,
    [Parameter(Mandatory)][string]$Destination
)

$ErrorActionPreference = 'Stop'

function Test-WindowsPathSegment([string]$segment) {
    if ($segment -match '[<>:"|?*]') { return $false }
    if ($segment -match '[. ]$') { return $false }
    $reserved = 'CON|PRN|AUX|NUL|COM[1-9]|LPT[1-9]'
    if ($segment -match "^($reserved)(\..*)?$") { return $false }
    return $true
}

function Write-GitBlob([string]$sha, [string]$outFile) {
    # .NET streams keep binary content intact; PowerShell redirection does not.
    $start = New-Object System.Diagnostics.ProcessStartInfo
    $start.FileName = 'git'
    $start.Arguments = "-C `"$CloneDir`" cat-file blob $sha"
    $start.UseShellExecute = $false
    $start.RedirectStandardOutput = $true
    $process = [System.Diagnostics.Process]::Start($start)
    $file = [IO.File]::Create($outFile)
    try {
        $process.StandardOutput.BaseStream.CopyTo($file)
    }
    finally {
        $file.Dispose()
    }
    $process.WaitForExit()
    if ($process.ExitCode -ne 0) {
        throw "git cat-file blob failed for $sha (exit $($process.ExitCode))"
    }
}

$normalized = $Path.Trim('/').Replace('\', '/')
if (-not $normalized) { throw "Path must be a folder inside the repository" }

$entries = & git -C $CloneDir ls-tree -r $Ref -- $normalized
if ($LASTEXITCODE -ne 0) { throw "git ls-tree failed for $Ref $normalized in $CloneDir" }
if (-not $entries) { throw "no files at $Ref under $normalized in $CloneDir" }

New-Item -ItemType Directory -Force -Path $Destination | Out-Null
$exported = 0
$skipped = @()
foreach ($entry in $entries) {
    if ($entry -notmatch '^\d+ \w+ ([0-9a-f]+)\t(.+)$') { continue }
    $sha = $Matches[1]
    $name = $Matches[2]
    $relative = $name.Substring($normalized.Length).TrimStart('/')
    if (-not $relative) { continue }
    $invalid = @($relative.Split('/') | Where-Object { -not (Test-WindowsPathSegment $_) })
    if ($invalid.Count -gt 0) {
        $skipped += $name
        continue
    }
    $outFile = Join-Path $Destination ($relative -replace '/', '\')
    New-Item -ItemType Directory -Force -Path (Split-Path -Parent $outFile) | Out-Null
    Write-GitBlob $sha $outFile
    $exported++
}

foreach ($name in $skipped) {
    Write-Warning "skipped Windows-incompatible path: $name"
}
Write-Host "exported $exported file(s) from $normalized at $Ref"
if ($exported -eq 0) { throw "nothing exported for $normalized at $Ref" }
