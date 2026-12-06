<#
.SYNOPSIS
    Restore files replaced by the DesertStalker 0.22.4 body repair.

.EXAMPLE
    powershell -NoProfile -ExecutionPolicy Bypass -File tools\uninstall.ps1 "D:\Games\DesertStalker-0.22.4-pc"
#>
param(
    [Parameter(Mandatory = $true, Position = 0)]
    [string]$GameDir
)

$ErrorActionPreference = "Stop"

$gameDir = $GameDir.TrimEnd("\")
if (Test-Path -LiteralPath (Join-Path $gameDir "game")) {
    $game = Join-Path $gameDir "game"
} elseif ((Split-Path -Leaf $gameDir) -eq "game") {
    $game = $gameDir
} else {
    throw "not a Ren'Py game directory (no game/ inside): $gameDir"
}

$backup = Join-Path $game ".desertstalker_zh_body_backup"
$manifest = Join-Path $backup "manifest.tsv"
if (-not (Test-Path -LiteralPath $manifest)) {
    throw "no install record at $manifest"
}

$gamePrefix = [System.IO.Path]::GetFullPath($game).TrimEnd("\") + "\"
foreach ($line in Get-Content -LiteralPath $manifest -Encoding UTF8) {
    if (-not $line.Trim()) { continue }
    $kind, $relative = $line -split "`t", 2
    if (-not $relative) { continue }
    $destination = [System.IO.Path]::GetFullPath((Join-Path $game $relative))
    if (-not $destination.StartsWith($gamePrefix, [System.StringComparison]::OrdinalIgnoreCase)) {
        throw "install record escapes the game directory: $relative"
    }

    if ($kind -eq "existed") {
        $backupFile = Join-Path $backup $relative
        if (-not (Test-Path -LiteralPath $backupFile)) {
            throw "backup missing: $backupFile"
        }
        Copy-Item -LiteralPath $backupFile -Destination $destination -Force
    } elseif (Test-Path -LiteralPath $destination) {
        Remove-Item -LiteralPath $destination -Force
    }

    $compiled = [System.IO.Path]::ChangeExtension($destination, ".rpyc")
    if (Test-Path -LiteralPath $compiled) {
        Remove-Item -LiteralPath $compiled -Force
    }
}

$backupFull = [System.IO.Path]::GetFullPath($backup)
if (-not $backupFull.StartsWith($gamePrefix, [System.StringComparison]::OrdinalIgnoreCase)) {
    throw "refusing to remove backup outside the game directory: $backupFull"
}
Remove-Item -LiteralPath $backup -Recurse -Force
Write-Host "Uninstall complete."
