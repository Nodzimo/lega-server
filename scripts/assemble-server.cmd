@echo off
setlocal
python "%~dp0assemble-server.py" windows --prepare "%~dp0..\servers\l4d2\layout.toml" %*
set "result=%errorlevel%"
pause
exit /b %result%
