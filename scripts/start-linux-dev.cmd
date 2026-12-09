@echo off
setlocal
docker compose --file "%~dp0..\compose.yaml" up --build --force-recreate --exit-code-from server
set "result=%errorlevel%"
if not "%result%"=="0" pause
exit /b %result%
