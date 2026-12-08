@echo off
setlocal
python "%~dp0trim-server.py" "%~dp0..\local\servers\windows"
set "result=%errorlevel%"
pause
exit /b %result%
