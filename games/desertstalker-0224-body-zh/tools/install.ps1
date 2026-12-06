<#
.SYNOPSIS
    Install the DesertStalker 0.22.4 Simplified Chinese body repair.

.EXAMPLE
    powershell -NoProfile -ExecutionPolicy Bypass -File tools\install.ps1 "D:\Games\DesertStalker-0.22.4-pc"
#>
param(
    [Parameter(Mandatory = $true, Position = 0)]
    [string]$GameDir
)

$ErrorActionPreference = "Stop"

$here = Split-Path -Parent $MyInvocation.MyCommand.Path
$root = Split-Path -Parent $here
$gameDir = $GameDir.TrimEnd("\")

if (Test-Path -LiteralPath (Join-Path $gameDir "game")) {
    $game = Join-Path $gameDir "game"
} elseif ((Split-Path -Leaf $gameDir) -eq "game") {
    $game = $gameDir
} else {
    throw "not a Ren'Py game directory (no game/ inside): $gameDir"
}

$marker = Join-Path $game "scripts\01_variables.rpy"
$common = Join-Path $game "tl\schinese\common.rpy"
if (-not (Test-Path -LiteralPath $marker) -or -not (Test-Path -LiteralPath $common)) {
    throw "this does not look like DesertStalker 0.22.4 with the official Simplified Chinese files"
}

$entries = @()
if (Test-Path -LiteralPath (Join-Path $root "game\scripts\01_variables.rpy")) {
    # Release zip: package already mirrors the game's own game/ directory.
    $assets = Join-Path $root "game"
    Get-ChildItem -LiteralPath $assets -Recurse -File | ForEach-Object {
        $rel = $_.FullName.Substring($assets.Length).TrimStart("\")
        $entries += [PSCustomObject]@{ Src = $_.FullName; Rel = $rel }
    }
} else {
    # Repository checkout: patch/game mirrors game/, and the marker sits one level up.
    $assets = Join-Path $root "patch\game"
    if (-not (Test-Path -LiteralPath (Join-Path $assets "scripts\01_variables.rpy"))) {
        throw "package files are missing: $assets"
    }
    Get-ChildItem -LiteralPath $assets -Recurse -File | ForEach-Object {
        $rel = $_.FullName.Substring($assets.Length).TrimStart("\")
        $entries += [PSCustomObject]@{ Src = $_.FullName; Rel = $rel }
    }
    $shim = Join-Path $root "patch\zz_desertstalker_zh_body.rpy"
    if (-not (Test-Path -LiteralPath $shim)) {
        throw "package marker is missing: $shim"
    }
    $entries += [PSCustomObject]@{
        Src = $shim
        Rel = "zz_desertstalker_zh_body.rpy"
    }
}

if (-not $entries.Count) {
    throw "no files to install"
}

$backup = Join-Path $game ".desertstalker_zh_body_backup"
$manifest = Join-Path $backup "manifest.tsv"
New-Item -ItemType Directory -Force -Path $backup | Out-Null

foreach ($entry in $entries) {
    $relative = $entry.Rel.Replace("/", "\")
    $destination = Join-Path $game $relative
    $recorded = $false
    if (Test-Path -LiteralPath $manifest) {
        $recorded = Select-String -LiteralPath $manifest -SimpleMatch ("`t" + $relative) -Quiet
    }
    if (-not $recorded) {
        if (Test-Path -LiteralPath $destination) {
            $backupFile = Join-Path $backup $relative
            New-Item -ItemType Directory -Force -Path (Split-Path -Parent $backupFile) | Out-Null
            Copy-Item -LiteralPath $destination -Destination $backupFile -Force
            Add-Content -LiteralPath $manifest -Value ("existed`t" + $relative) -Encoding UTF8
        } else {
            Add-Content -LiteralPath $manifest -Value ("new`t" + $relative) -Encoding UTF8
        }
    }

    New-Item -ItemType Directory -Force -Path (Split-Path -Parent $destination) | Out-Null
    Copy-Item -LiteralPath $entry.Src -Destination $destination -Force
    $compiled = [System.IO.Path]::ChangeExtension($destination, ".rpyc")
    if (Test-Path -LiteralPath $compiled) {
        Remove-Item -LiteralPath $compiled -Force
    }
}

Write-Host "Installed $($entries.Count) files."
Write-Host "Start DesertStalker and select Simplified Chinese in the language settings."
