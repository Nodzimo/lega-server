@echo off
setlocal EnableDelayedExpansion
set "numbers="
for /f %%N in ('python "%~dp0..\assemble-server.py" %~1 --list-instances "%~dp0..\..\servers\l4d2\layout.toml"') do (
    set "numbers=!numbers! %%N"
)
if not defined numbers exit /b 1

for /f %%N in ("%numbers%") do set "first=%%N"
echo Lega - %~1
echo Servers:!numbers!    [A] All    [Q] Quit
:prompt
set "answer=%first%"
set /p "answer=Start server [%first%]: "
if /i "!answer!"=="Q" exit /b 0
if /i "!answer!"=="A" set "answer=all"
for %%N in (%numbers% all) do if /i "!answer!"=="%%N" (
    endlocal
    set "instance=%%N"
    exit /b 0
)
goto prompt
