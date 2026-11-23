# מסיר את כל המשימות המתוזמנות של הסוכנים. לא מוחק קבצים, הגדרות או את פרופיל הכרום.
Get-ScheduledTask -TaskPath "\YarivAgents\" -ErrorAction SilentlyContinue |
    Unregister-ScheduledTask -Confirm:$false
Write-Host "כל משימות YarivAgents הוסרו."
