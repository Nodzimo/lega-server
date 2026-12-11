@echo off
setlocal
set "compose=docker compose --env-file "%~dp0..\..\servers\l4d2\local.env" --file "%~dp0..\..\compose.yaml""
%compose% run --build --rm --no-deps installer
set "result=%errorlevel%"
if not "%result%"=="0" pause
exit /b %result%
