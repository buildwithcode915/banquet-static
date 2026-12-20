$ErrorActionPreference = 'Stop'
$root = Split-Path $PSScriptRoot -Parent
$user = [Security.Principal.WindowsIdentity]::GetCurrent().Name
$powershell = Join-Path $env:SystemRoot 'System32\WindowsPowerShell\v1.0\powershell.exe'
$action = New-ScheduledTaskAction -Execute "$env:SystemRoot\System32\wscript.exe" `
    -Argument ('//B //Nologo "{0}" "{1}" "{2}"' -f (Join-Path $PSScriptRoot 'run-hidden.vbs'), $powershell, (Join-Path $PSScriptRoot 'run-host.ps1')) `
    -WorkingDirectory $root
$trigger = New-ScheduledTaskTrigger -AtLogOn -User $user
$settings = New-ScheduledTaskSettingsSet -RestartCount 999 -RestartInterval (New-TimeSpan -Minutes 1) `
    -ExecutionTimeLimit ([TimeSpan]::Zero) -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -MultipleInstances IgnoreNew
Register-ScheduledTask -TaskName 'ShyamaUtsavHall' -Action $action -Trigger $trigger -Settings $settings `
    -User $user -RunLevel Limited -Description 'Shyama Utsav Hall production Next.js server on loopback port 3003' -Force | Out-Null
