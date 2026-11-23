# מפעיל עכשיו את כל מה שרץ ברקע (בלי לחכות להתחברות הבאה) ופותח את הדשבורד.
$ErrorActionPreference = "Continue"
foreach ($t in @("Chrome", "Dashboard", "TelegramBot", "Orchestrator", "Watchdog")) {
    $task = Get-ScheduledTask -TaskPath "\YarivAgents\" -TaskName $t -ErrorAction SilentlyContinue
    if ($task) { Start-ScheduledTask -InputObject $task; Write-Host "הופעל: $t" }
    else { Write-Host "לא רשום: $t (להריץ setup\install.ps1)" -ForegroundColor Yellow }
}
Start-Sleep -Seconds 3
$root = Split-Path -Parent $PSScriptRoot
$port = (Get-Content (Join-Path $root "config.json") -Raw -Encoding UTF8 | ConvertFrom-Json).dashboard_port
Start-Process "http://localhost:$port"
