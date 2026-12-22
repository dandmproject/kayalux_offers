@chcp 65001 >nul
@echo off
REM Създава задача в Windows Task Scheduler: на всеки 6 часа от 00:41
schtasks /Create /TN "KayaLux\Dreame X60 Master" /TR "powershell -NoProfile -ExecutionPolicy Bypass -WindowStyle Hidden -File \"%~dp0run.ps1\"" /SC HOURLY /MO 6 /ST 00:41 /F
echo.
echo Готово. Тест сега:  schtasks /Run /TN "KayaLux\Dreame X60 Master"
pause
