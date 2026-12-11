@echo off
setlocal EnableDelayedExpansion
set "numbers="
for /f "usebackq tokens=2,3 delims=_=" %%A in ("%~dp0..\..\servers\l4d2\local.env") do (
    if "%%A"=="PORT" set "numbers=!numbers! %%B"
)
if not defined numbers exit /b 1

echo Lega - %~1
echo Servers:!numbers!    [A] All    [Q] Quit
:prompt
set "answer=1"
set /p "answer=Start server [1]: "
if /i "!answer!"=="Q" exit /b 0
if /i "!answer!"=="A" set "answer=all"
for %%N in (%numbers% all) do if /i "!answer!"=="%%N" (
    endlocal
    set "instance=%%N"
    exit /b 0
)
goto prompt
