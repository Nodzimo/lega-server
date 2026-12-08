@echo off
pwsh -File "%~dp0install-server.ps1"
set "result=%errorlevel%"
pause
exit /b %result%
