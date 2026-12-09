$ErrorActionPreference = 'Stop'

$serverDirectory = Join-Path (Split-Path -Parent $PSScriptRoot) 'local/servers/windows'
Push-Location -LiteralPath $serverDirectory
try {
    .\srcds.exe -console -condebug -game left4dead2 -port 27020 +hostname 'Lega Dev Loc Win' +map c1m2_streets
    exit $LASTEXITCODE
} finally {
    Pop-Location
}
