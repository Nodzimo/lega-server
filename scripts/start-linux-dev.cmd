@echo off
setlocal
set "compose=docker compose --env-file "%~dp0..\servers\l4d2\local.env" --file "%~dp0..\compose.yaml""
set "instance=%~1"
if not defined instance set "instance=1"
set "service=server-%instance%"
if /I "%instance%"=="all" set "service="

%compose% config --quiet %service%
if errorlevel 1 goto failed
%compose% build server-1
if errorlevel 1 goto failed
%compose% run --rm --no-deps prepare
if errorlevel 1 goto failed
%compose% up --detach --no-build --force-recreate %service%
if errorlevel 1 goto failed
exit /b 0

:failed
pause
exit /b 1
