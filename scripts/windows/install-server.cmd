@echo off
pwsh -File "%~dp0..\lib\install-server.ps1"
set "result=%errorlevel%"
pause
exit /b %result%
