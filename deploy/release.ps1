param([string]$Rollback, [switch]$SkipBuild)
$ErrorActionPreference = 'Stop'
$root = Split-Path $PSScriptRoot -Parent
$runtime = Join-Path $root '.runtime'
$releases = Join-Path $runtime 'releases'
$active = Join-Path $runtime 'active.txt'
$stop = Join-Path $runtime 'stop.flag'
New-Item -ItemType Directory -Force $releases | Out-Null
Set-Location $root
$previous = if (Test-Path $active) { (Get-Content $active -Raw).Trim() }
if ($Rollback) {
    if ($Rollback -notmatch '^\d{8}-\d{6}-[a-f0-9]+$' -or !(Test-Path (Join-Path $releases "$Rollback/server.js"))) { throw 'Unknown release.' }
    $release = $Rollback
} else {
    if (!$SkipBuild) {
        npm.cmd ci; if ($LASTEXITCODE) { throw 'npm ci failed' }
        npm.cmd test; if ($LASTEXITCODE) { throw 'Tests failed' }
        npm.cmd run build; if ($LASTEXITCODE) { throw 'Build failed' }
        npm.cmd run typecheck; if ($LASTEXITCODE) { throw 'Type check failed' }
    }
    $release = "$(Get-Date -Format 'yyyyMMdd-HHmmss')-$(git rev-parse --short HEAD)"
    $destination = Join-Path $releases $release
    robocopy (Join-Path $root '.next/standalone') $destination /E /R:2 /W:1 /NFL /NDL /NJH /NJS /NP | Out-Null
    if ($LASTEXITCODE -ge 8 -or !(Test-Path (Join-Path $destination 'server.js'))) { throw 'Release copy failed' }
}
if (!(Get-ScheduledTask -TaskName ShyamaUtsavHall -ErrorAction SilentlyContinue)) { & (Join-Path $PSScriptRoot 'install-task.ps1') }
function Stop-Host {
    if ((Get-ScheduledTask -TaskName ShyamaUtsavHall).State -eq 'Running') {
        New-Item -ItemType File -Force $stop | Out-Null
        $deadline = (Get-Date).AddSeconds(30)
        while ((Get-ScheduledTask -TaskName ShyamaUtsavHall).State -eq 'Running') {
            if ((Get-Date) -gt $deadline) { throw 'Host did not stop cleanly.' }
            Start-Sleep -Seconds 1
        }
    }
    Remove-Item -LiteralPath $stop -ErrorAction SilentlyContinue
}
function Start-Host([string]$id) {
    Set-Content -LiteralPath $active -Value $id -Encoding ascii
    Start-ScheduledTask -TaskName ShyamaUtsavHall
    $deadline = (Get-Date).AddSeconds(60)
    do {
        try { if ((Invoke-WebRequest -Uri 'http://127.0.0.1:3003/' -UseBasicParsing -TimeoutSec 3).StatusCode -eq 200) { return } } catch {}
        Start-Sleep -Seconds 2
    } while ((Get-Date) -lt $deadline)
    throw 'New release did not respond on port 3003.'
}
Stop-Host
try { Start-Host $release } catch {
    if ($previous) { Stop-Host; Start-Host $previous }
    throw
}
Write-Output "Active release: $release"
