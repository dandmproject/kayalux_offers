# Dreame X60 Master - локално търсене (Claude Code CLI). Стартира се от Task Scheduler.
$ErrorActionPreference = 'Continue'
[Console]::OutputEncoding = [Text.Encoding]::UTF8
$OutputEncoding = [Text.Encoding]::UTF8
$dir  = Split-Path -Parent $MyInvocation.MyCommand.Path
$logs = Join-Path $dir 'logs'
New-Item -ItemType Directory -Force $logs | Out-Null
$ts   = Get-Date -Format 'yyyy-MM-dd_HH-mm'
$log  = Join-Path $logs "$ts.txt"

$prompt = Get-Content (Join-Path $dir 'PROMPT.md') -Raw -Encoding UTF8
$out = $prompt | claude -p --allowedTools "WebSearch,WebFetch" --output-format text 2>&1 | Out-String
Set-Content -Path $log -Value $out -Encoding UTF8

if ($out -match 'OFFER-FOUND') {
    Add-Content -Path (Join-Path $dir 'NAMERENI-OFERTI.txt') -Value "===== $ts =====`r`n$out`r`n" -Encoding UTF8
    Start-Process notepad.exe $log
    (New-Object -ComObject WScript.Shell).Popup("Dreame X60 Master: намерена оферта! Виж отворения файл.", 0, "Dreame X60", 64) | Out-Null
}
# пазим само последните 60 лога
Get-ChildItem $logs -Filter *.txt | Sort-Object Name -Descending | Select-Object -Skip 60 | Remove-Item -Force
