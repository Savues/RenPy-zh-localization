<#
.SYNOPSIS
    Remove the Chinese overlay and restore files replaced by install.ps1.

.EXAMPLE
    powershell -NoProfile -ExecutionPolicy Bypass -File uninstall.ps1 "D:\Games\DesertStalker-0.22.4-pc"
#>
param(
    [Parameter(Mandatory = $true, Position = 0)]
    [string]$GameDir
)

$ErrorActionPreference = "Stop"

$gameDir = $GameDir.TrimEnd('\')
if (Test-Path -LiteralPath (Join-Path $gameDir "game")) {
    $game = Join-Path $gameDir "game"
} elseif ((Split-Path -Leaf $gameDir) -eq "game") {
    $game = $gameDir
} else {
    Write-Error "not a Ren'Py game directory (no game/ inside): $gameDir"
}

$backup = Join-Path $game ".adangc_zh_backup"
$manifest = Join-Path $backup "manifest.tsv"
if (-not (Test-Path -LiteralPath $manifest)) {
    Write-Error "no install record at $manifest"
}

foreach ($line in Get-Content -LiteralPath $manifest -Encoding UTF8) {
    if (-not $line.Trim()) { continue }
    $kind, $rel = $line -split "`t", 2
    if (-not $rel) { continue }
    $dst = Join-Path $game $rel
    if ($kind -eq "existed") {
        $bak = Join-Path $backup $rel
        if (-not (Test-Path -LiteralPath $bak)) {
            Write-Error "backup missing: $bak"
        }
        Copy-Item -LiteralPath $bak -Destination $dst -Force
        Write-Host "restored $rel"
    } else {
        if (Test-Path -LiteralPath $dst) {
            Remove-Item -LiteralPath $dst -Force
            Write-Host "removed $rel"
        }
    }
    $rpyc = [System.IO.Path]::ChangeExtension($dst, ".rpyc")
    if (Test-Path -LiteralPath $rpyc) {
        Remove-Item -LiteralPath $rpyc -Force
    }
}

Remove-Item -LiteralPath $backup -Recurse -Force
Write-Host "Uninstall complete."
