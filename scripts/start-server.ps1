$ErrorActionPreference = 'Stop'

$serverDirectory = Join-Path (Split-Path -Parent $PSScriptRoot) 'local/servers/windows'
Push-Location -LiteralPath $serverDirectory
try {
    .\srcds.exe -console -condebug -game left4dead2 +map c1m2_streets
    exit $LASTEXITCODE
} finally {
    Pop-Location
}
