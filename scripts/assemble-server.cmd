@echo off
setlocal
python "%~dp0assemble-server.py" windows
set "result=%errorlevel%"
pause
exit /b %result%
