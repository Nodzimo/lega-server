$ErrorActionPreference = 'Stop'

$localDirectory = Join-Path (Split-Path -Parent (Split-Path -Parent $PSScriptRoot)) 'local'
$steamCmdDirectory = Join-Path $localDirectory 'tools/steamcmd/steamcmd'
$serverDirectory = Join-Path $localDirectory 'servers/windows'

[void](New-Item -ItemType Directory -Path $serverDirectory -Force)

Push-Location -LiteralPath $steamCmdDirectory
try
{
    # Anonymous installation returned "Missing configuration" without the platform override.
    .\steamcmd.exe '+@sSteamCmdForcePlatformType' windows +force_install_dir $serverDirectory +login anonymous +app_update 222860 +quit
    exit $LASTEXITCODE
}
finally
{
    Pop-Location
}
