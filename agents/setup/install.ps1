# התקנה חד-פעמית של מערכת הסוכנים. להריץ מתוך תיקיית agents:
#   powershell -ExecutionPolicy Bypass -File setup\install.ps1
# אפשר להריץ שוב בכל זמן (למשל אחרי git pull) – זה לא מוחק הגדרות.

$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $PSScriptRoot
Set-Location $root
Write-Host "== התקנת מערכת הסוכנים ב-$root ==" -ForegroundColor Cyan

if ($root -match "OneDrive") {
    Write-Warning "התיקייה בתוך OneDrive. קבצי סטטוס ונעילה עלולים להיהרס בסנכרון. מומלץ C:\yariv-agents"
}

# 1. תוכנות נדרשות
foreach ($tool in @("python", "node", "git", "claude")) {
    if (-not (Get-Command $tool -ErrorAction SilentlyContinue)) {
        throw "חסר: $tool. להתקין ולהריץ שוב. (claude: https://code.claude.com/docs)"
    }
}
Write-Host "[1/5] python, node, git, claude – נמצאו"

# 2. סביבת פייתון + playwright (בלי להוריד דפדפנים – מתחברים לכרום האמיתי)
if (-not (Test-Path ".venv")) { python -m venv .venv }
& .\.venv\Scripts\python.exe -m pip install --quiet --upgrade pip
& .\.venv\Scripts\python.exe -m pip install --quiet "playwright==1.49.1"
Write-Host "[2/5] סביבת פייתון מוכנה"
# הסוכנים שלנו נבדקו – מסמנים אותם כמאושרים בסורק האבטחה (שינוי עתידי בהם ייסרק מחדש)
& .\.venv\Scripts\python.exe core\scan_skills.py --approve .claude\agents | Out-Null

# 3. הגדרות
if (-not (Test-Path "config.json")) {
    Copy-Item "config.example.json" "config.json"
    Write-Host "[3/5] נוצר config.json – צריך למלא בו את פרטי הטלגרם (ראה README)" -ForegroundColor Yellow
} else {
    Write-Host "[3/5] config.json קיים – לא נגעתי"
}
$cfg = Get-Content "config.json" -Raw -Encoding UTF8 | ConvertFrom-Json
New-Item -ItemType Directory -Force -Path (Split-Path $cfg.browser.profile_dir) | Out-Null
New-Item -ItemType Directory -Force -Path $cfg.browser.downloads_dir | Out-Null

# 4. משימות מתוזמנות (רצות ברקע, בלי חלונות)
$pyw = Join-Path $root ".venv\Scripts\pythonw.exe"
$user = "$env:USERDOMAIN\$env:USERNAME"
$principal = New-ScheduledTaskPrincipal -UserId $user -LogonType Interactive -RunLevel Limited

function Register-AgentTask($name, $exe, $arguments, $trigger, $settings) {
    $action = New-ScheduledTaskAction -Execute $exe -Argument $arguments -WorkingDirectory $root
    Unregister-ScheduledTask -TaskName $name -TaskPath "\YarivAgents\" -Confirm:$false -ErrorAction SilentlyContinue
    Register-ScheduledTask -TaskName $name -TaskPath "\YarivAgents\" -Action $action -Trigger $trigger `
        -Settings $settings -Principal $principal | Out-Null
    Write-Host "   + $name"
}

$every5 = New-ScheduledTaskTrigger -Once -At (Get-Date).AddMinutes(1) -RepetitionInterval (New-TimeSpan -Minutes 5)
$every15 = New-ScheduledTaskTrigger -Once -At (Get-Date).AddMinutes(2) -RepetitionInterval (New-TimeSpan -Minutes 15)
$atLogon = New-ScheduledTaskTrigger -AtLogOn -User $user

$short = New-ScheduledTaskSettingsSet -WakeToRun -StartWhenAvailable -AllowStartIfOnBatteries `
    -DontStopIfGoingOnBatteries -MultipleInstances IgnoreNew -ExecutionTimeLimit (New-TimeSpan -Minutes 10)
$forever = New-ScheduledTaskSettingsSet -StartWhenAvailable -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries `
    -MultipleInstances IgnoreNew -ExecutionTimeLimit ([TimeSpan]::Zero) `
    -RestartCount 999 -RestartInterval (New-TimeSpan -Minutes 1)

Write-Host "[4/5] רושם משימות ב-Task Scheduler (תיקייה YarivAgents):"
Register-AgentTask "Orchestrator" $pyw "core\orchestrator.py" $every5 $short
Register-AgentTask "Watchdog" $pyw "core\watchdog.py" $every15 $short
Register-AgentTask "Dashboard" $pyw "dashboard\server.py" $atLogon $forever
Register-AgentTask "Chrome" "powershell.exe" "-NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File browser\start_chrome.ps1" $atLogon $short
if ($cfg.telegram.bot_token -and $cfg.telegram.chat_id) {
    Register-AgentTask "TelegramBot" $pyw "core\telegram_bot.py" $atLogon $forever
} else {
    Write-Host "   - TelegramBot: דילגתי (אין עדיין טוקן). אחרי שממלאים – להריץ את ההתקנה שוב." -ForegroundColor Yellow
}

# 5. סיום
Write-Host "[5/5] בדיקה קצרה:"
& .\.venv\Scripts\python.exe core\orchestrator.py --dry-run
Write-Host ""
Write-Host "הותקן. השלבים הבאים ב-README: טלגרם, התחברות חד-פעמית בכרום, אישור MCP." -ForegroundColor Green
Write-Host "חשוב: בהגדרות צריכת חשמל – לבטל שינה כשמחובר לחשמל, ולאפשר 'wake timers'."
