@echo off
setlocal
for %%I in ("%~dp0..") do set "repository=%%~fI"
for %%I in ("%repository%\..\lega-private") do set "private=%%~fI"

docker build --platform linux/amd64 --tag lega-linux-dev "%repository%\docker\linux-dev"
if errorlevel 1 goto failed

docker container inspect lega-linux-dev >nul 2>nul
if not errorlevel 1 (
    docker stop lega-linux-dev >nul
    if errorlevel 1 goto failed
    docker rm lega-linux-dev >nul
    if errorlevel 1 goto failed
)

docker run --init --name lega-linux-dev ^
    --publish 27019:27019/udp --publish 27019:27019/tcp ^
    --mount "type=volume,source=lega-linux-dev,target=/workspace/lega-server/local/servers/linux" ^
    --mount "type=bind,source=%repository%\scripts,target=/workspace/lega-server/scripts,readonly" ^
    --mount "type=bind,source=%repository%\servers,target=/workspace/lega-server/servers,readonly" ^
    --mount "type=bind,source=%private%\servers,target=/workspace/lega-private/servers,readonly" ^
    lega-linux-dev
if errorlevel 1 goto failed
exit /b 0

:failed
pause
exit /b 1
