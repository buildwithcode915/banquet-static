$ErrorActionPreference = 'Stop'
$root = Split-Path $PSScriptRoot -Parent
$runtime = Join-Path $root '.runtime'
$release = (Get-Content (Join-Path $runtime 'active.txt') -Raw).Trim()
$releasePath = Join-Path (Join-Path $runtime 'releases') $release
$node = (Get-Command node.exe -ErrorAction Stop).Source
$env:HOSTNAME = '127.0.0.1'
$env:PORT = '3003'
$env:NODE_ENV = 'production'
$stamp = Get-Date -Format 'yyyyMMdd-HHmmss'
$logs = Join-Path $runtime 'logs'
New-Item -ItemType Directory -Force $logs | Out-Null
$envFile = Join-Path $runtime 'host.env'
$args = if (Test-Path -LiteralPath $envFile) { '--env-file="' + $envFile + '" server.js' } else { 'server.js' }
$worker = Start-Process -FilePath $node -ArgumentList $args -WorkingDirectory $releasePath -WindowStyle Hidden -PassThru `
    -RedirectStandardOutput (Join-Path $logs "$stamp-web.log") -RedirectStandardError (Join-Path $logs "$stamp-web-error.log")
try {
    while (!$worker.HasExited) {
        if (Test-Path (Join-Path $runtime 'stop.flag')) { return }
        Start-Sleep -Seconds 2
        $worker.Refresh()
    }
    throw "Shyama Utsav Hall worker exited with code $($worker.ExitCode)."
} finally {
    if (!$worker.HasExited) { Stop-Process -Id $worker.Id -ErrorAction SilentlyContinue }
    $worker.Dispose()
}
