# Starts the agents' Chrome: real Chrome, fixed profile, muted, with a local
# debugging port that Playwright MCP connects to. Yariv logs in ONCE in this
# window (Google + "remember me"); the profile keeps the sessions.
#
# The profile is NOT the regular Chrome profile and NOT inside OneDrive.

$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $PSScriptRoot
$cfg = Get-Content (Join-Path $root "config.json") -Raw -Encoding UTF8 | ConvertFrom-Json
$chrome = $cfg.browser.chrome_path
$profileDir = $cfg.browser.profile_dir
$port = $cfg.browser.cdp_port

# Already running? Then do nothing (never two Chromes on one profile).
try {
    Invoke-WebRequest -UseBasicParsing -TimeoutSec 3 "http://127.0.0.1:$port/json/version" | Out-Null
    Write-Host "Agents Chrome already running on port $port"
    exit 0
} catch {}

$python = Join-Path $root ".venv\Scripts\python.exe"
& $python (Join-Path $PSScriptRoot "prepare_profile.py")

$chromeArgs = @(
    "--user-data-dir=`"$profileDir`"",
    "--remote-debugging-port=$port",
    "--remote-debugging-address=127.0.0.1",
    "--mute-audio",
    "--no-first-run",
    "--no-default-browser-check",
    "--disable-features=ChromeWhatsNewUI"
)
Start-Process -FilePath $chrome -ArgumentList $chromeArgs
Write-Host "Agents Chrome started (profile: $profileDir, port: $port)"
