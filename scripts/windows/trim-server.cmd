@echo off
setlocal
python "%~dp0..\lib\trim-server.py" "%~dp0..\..\local\servers\windows"
set "result=%errorlevel%"
pause
exit /b %result%
