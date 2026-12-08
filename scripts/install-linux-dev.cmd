@echo off
setlocal
for %%I in ("%~dp0..") do set "repository=%%~fI"
set "server=/workspace/lega-server/local/servers/linux"

docker build --platform linux/amd64 -t lega-linux-dev "%repository%\docker\linux-dev"
if errorlevel 1 goto failed

docker run --rm -it --entrypoint /bin/sh ^
    --mount "type=volume,source=lega-linux-dev,target=%server%" ^
    lega-linux-dev -ec "rm -f %server%/.lega-prepared; exec /usr/games/steamcmd +force_install_dir %server%"
if errorlevel 1 goto failed
exit /b 0

:failed
pause
exit /b 1
