@echo off
pwsh -File "%~dp0start-server.ps1" %*
set "result=%errorlevel%"
if not "%result%"=="0" pause
exit /b %result%
