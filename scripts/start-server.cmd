@echo off
setlocal
set "instance=%~1"
if not defined instance call "%~dp0lib\select-instance.cmd" Windows
if not defined instance exit /b
pwsh -File "%~dp0start-server.ps1" "%instance%"
set "result=%errorlevel%"
if not "%result%"=="0" pause
exit /b %result%
