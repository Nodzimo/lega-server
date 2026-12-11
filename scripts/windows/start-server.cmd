@echo off
setlocal
set "instance=%~1"
if not defined instance call "%~dp0..\lib\select-instance.cmd" windows
if not defined instance exit /b
echo Preparing Windows server files...
pwsh -File "%~dp0..\lib\start-server.ps1" "%instance%"
set "result=%errorlevel%"
if not "%result%"=="0" pause
exit /b %result%
