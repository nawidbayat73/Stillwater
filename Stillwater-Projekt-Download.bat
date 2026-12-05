@echo off
setlocal
set "STILLWATER_INSTALLER=%~f0"
set "STILLWATER_PACKAGE=Ordnerstruktur"
if /I "%~1"=="projekt" set "STILLWATER_PACKAGE=Ordnerstruktur"
powershell.exe -NoProfile -Command "$lines=[IO.File]::ReadAllLines($env:STILLWATER_INSTALLER); $start=[Array]::IndexOf($lines,'# Download')+1; try { & ([scriptblock]::Create([string]::Join([Environment]::NewLine,$lines,$start,$lines.Length-$start))) } catch { Write-Host $_.Exception.Message; exit 1 }"
set "STILLWATER_EXIT=%ERRORLEVEL%"
pause
exit /b %STILLWATER_EXIT%
# Download
$ErrorActionPreference='Stop'
$root=Split-Path -Parent $env:STILLWATER_INSTALLER
$kind=$env:STILLWATER_PACKAGE
$full=$kind -eq 'Ordnerstruktur'
$prefix='Stillwater-Wetterzeichen'
$exe='Stillwater-The-Last-Tide.exe'
$wanted='4338d9a5a5666d84e6db652fee1a263fcbc06e5f9feb1f9dd98e85462b237d7d'
$target=Join-Path $root $(if ($full) { $prefix } else { "$prefix-Spiel" })
function CurrentGame($file) {
    (Test-Path -LiteralPath $file -PathType Leaf) -and (Get-FileHash -LiteralPath $file -Algorithm SHA256).Hash -eq $wanted
}
if (!$full) {
    foreach ($folder in @($root,$target)) {
        if (CurrentGame (Join-Path $folder $exe)) { Write-Host "Das aktuelle Spiel liegt in $folder"; return }
    }
} elseif ((Test-Path -LiteralPath (Join-Path $target 'Projekt/pack.py')) -and (CurrentGame (Join-Path $target "Spiel/$exe"))) {
    Write-Host "Die Ordnerstruktur liegt in $target"; return
}
$name="$prefix-$kind.zip"
$branch='nawidbayat73/Stillwater/downloads-wetterzeichen'
$url="https://media.githubusercontent.com/media/$branch/$name"
$manifest=Invoke-RestMethod -Uri "https://raw.githubusercontent.com/$branch/SHA256SUMS.txt"
$match=[regex]::Match([string]$manifest,'(?m)^([a-fA-F0-9]{64}) +'+[regex]::Escape($name)+'\r?$')
if (!$match.Success) { throw 'Die Pruefsumme ist zurzeit nicht erreichbar.' }
$expected=$match.Groups[1].Value
$archive=Join-Path $root $name
$partial="$archive.download"
if ((Test-Path -LiteralPath $archive) -and (Get-FileHash -LiteralPath $archive).Hash -ne $expected) {
    Move-Item -LiteralPath $archive -Destination "$archive.alt-$([Guid]::NewGuid().ToString('N').Substring(0,8))"
}
if (!(Test-Path -LiteralPath $archive)) {
    for ($attempt=0;$attempt -lt 2;$attempt++) {
        Write-Host "Lade $name"
        & curl.exe --fail --location --retry 3 --connect-timeout 25 --continue-at - --output $partial $url
        if ($LASTEXITCODE -eq 33) { & curl.exe --fail --location --retry 3 --output $partial $url }
        if ($LASTEXITCODE -ne 0) { throw 'Verbindung unterbrochen. Starte die BAT erneut, um weiterzuladen.' }
        if ((Get-FileHash -LiteralPath $partial).Hash -eq $expected) {
            Move-Item -LiteralPath $partial -Destination $archive
            break
        }
        Move-Item -LiteralPath $partial -Destination "$partial.defekt-$([Guid]::NewGuid().ToString('N').Substring(0,8))"
    }
    if (!(Test-Path -LiteralPath $archive)) { throw 'Die Pruefsumme des Downloads stimmt nicht.' }
}
$staging=Join-Path $root ('.stillwater-'+[Guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory -Path $staging | Out-Null
try {
    Expand-Archive -LiteralPath $archive -DestinationPath $staging
    $payload=if ($full) { Join-Path $staging $prefix } else { $staging }
    $game=if ($full) { Join-Path $payload "Spiel/$exe" } else { Join-Path $payload $exe }
    if (!(CurrentGame $game)) { throw 'Die extrahierte EXE hat eine unerwartete Pruefsumme.' }
    $base=$target
    for ($n=2;Test-Path -LiteralPath $target;$n++) { $target="$base-$n" }
    [IO.Directory]::Move($payload,$target)
    Write-Host "Fertig. Oeffne $target"
} finally {
    if (Test-Path -LiteralPath $staging) { Remove-Item -LiteralPath $staging -Recurse -Force }
}
