<#
.SYNOPSIS
    Install the Chinese overlay for the AdanGC WT + Gallery Mod.

.EXAMPLE
    powershell -NoProfile -ExecutionPolicy Bypass -File install.ps1 "D:\Games\DesertStalker-0.22.4-pc"
#>
param(
    [Parameter(Mandatory = $true, Position = 0)]
    [string]$GameDir
)

$ErrorActionPreference = "Stop"

$here = Split-Path -Parent $MyInvocation.MyCommand.Path
$root = Split-Path -Parent $here
$gameDir = $GameDir.TrimEnd('\')

if (Test-Path -LiteralPath (Join-Path $gameDir "game")) {
    $game = Join-Path $gameDir "game"
} elseif ((Split-Path -Leaf $gameDir) -eq "game") {
    $game = $gameDir
} else {
    Write-Error "not a Ren'Py game directory (no game/ inside): $gameDir"
}

$modOptions = Join-Path $game "ModOptions.rpy"
if (-not (Test-Path -LiteralPath $modOptions)) {
    Write-Error "AdanGC ModOptions.rpy not found. Install the WT + Gallery Mod first."
}
if (-not (Select-String -LiteralPath $modOptions -Pattern "adanrec" -Quiet)) {
    Write-Error "ModOptions.rpy does not look like the AdanGC WT + Gallery Mod."
}

$packagedGame = Join-Path $root "game"
if (Test-Path -LiteralPath (Join-Path $packagedGame "zz_adangc_zh_hints.rpy")) {
    # Release zip: files are already laid out relative to the game's game/.
    $files = @(
        @{ Src = Join-Path $packagedGame "zz_adangc_zh_hints.rpy"; Rel = "zz_adangc_zh_hints.rpy" },
        @{ Src = Join-Path $packagedGame "tl\schinese\zz_adangc_mod.rpy"; Rel = "tl\schinese\zz_adangc_mod.rpy" }
    )
} else {
    # Repository checkout: keep the same source paths used by the build.
    $files = @(
        @{ Src = Join-Path $root "patch\zz_adangc_zh_hints.rpy"; Rel = "zz_adangc_zh_hints.rpy" },
        @{ Src = Join-Path $root "patch\game\tl\schinese\zz_adangc_mod.rpy"; Rel = "tl\schinese\zz_adangc_mod.rpy" }
    )
}

$backup = Join-Path $game ".adangc_zh_backup"
$manifest = Join-Path $backup "manifest.tsv"
if (-not (Test-Path -LiteralPath $manifest)) {
    New-Item -ItemType Directory -Force -Path $backup | Out-Null
}

foreach ($item in $files) {
    if (-not (Test-Path -LiteralPath $item.Src)) {
        Write-Error "missing package file: $($item.Src)"
    }
    $dst = Join-Path $game $item.Rel
    if (-not (Test-Path -LiteralPath $manifest) -or -not (Select-String -LiteralPath $manifest -SimpleMatch ("`t" + $item.Rel) -Quiet)) {
        if (Test-Path -LiteralPath $dst) {
            $bak = Join-Path $backup $item.Rel
            New-Item -ItemType Directory -Force -Path (Split-Path -Parent $bak) | Out-Null
            Copy-Item -LiteralPath $dst -Destination $bak -Force
            Add-Content -LiteralPath $manifest -Value ("existed`t" + $item.Rel) -Encoding UTF8
        } else {
            Add-Content -LiteralPath $manifest -Value ("new`t" + $item.Rel) -Encoding UTF8
        }
    }
    New-Item -ItemType Directory -Force -Path (Split-Path -Parent $dst) | Out-Null
    Copy-Item -LiteralPath $item.Src -Destination $dst -Force
    $rpyc = [System.IO.Path]::ChangeExtension($dst, ".rpyc")
    if (Test-Path -LiteralPath $rpyc) {
        Remove-Item -LiteralPath $rpyc -Force
    }
    Write-Host "installed $($item.Rel)"
}

Write-Host "Installation complete. Start the game with Simplified Chinese selected."
