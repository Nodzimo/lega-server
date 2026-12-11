param([string]$Instance = '1')

$ErrorActionPreference = 'Stop'
$repository = Split-Path -Parent $PSScriptRoot
$assembler = Join-Path $PSScriptRoot 'assemble-server.py'
$layout = Join-Path $repository 'servers/l4d2/layout.toml'
$settings = Get-Content -Raw -LiteralPath (Join-Path $repository 'servers/l4d2/local.env') |
    ConvertFrom-StringData
foreach ($key in @($settings.Keys)) {
    $settings[$key] = [Environment]::GetEnvironmentVariable($key) ?? $settings[$key]
    if (!$settings[$key]) { throw "Missing local setting $key" }
}
$address = [ipaddress]$settings.LEGA_BIND_ADDRESS
if ($address.AddressFamily -ne [Net.Sockets.AddressFamily]::InterNetwork -or $address -eq [ipaddress]::Any) {
    throw 'Select a specific IPv4 address for the local server.'
}
$selection = @()
if ($Instance -ne 'all') {
    $selection = @('--instance', $Instance)
}
$plan = python $assembler windows --plan $layout @selection
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
$numbers = @($plan | ForEach-Object { ($_ -split "\t", 2)[0] } | Select-Object -Unique)

$running = @(Get-Process -Name srcds -ErrorAction SilentlyContinue)
foreach ($number in $numbers) {
    if (!$settings.ContainsKey("LEGA_PORT_$number")) { throw "No local port for Lega $number" }
    $executable = Join-Path $repository "local/instances/windows/lega-$number/run/srcds.exe"
    if ($running | Where-Object Path -EQ $executable) { throw "Stop Lega $number before restarting it." }
}

python $assembler windows --prepare $layout @selection
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

foreach ($number in $numbers) {
    $directory = Join-Path $repository "local/instances/windows/lega-$number/run"
    $port = $settings["LEGA_PORT_$number"]
    $arguments = @('-console', '-condebug', '-usercon', '-strictportbind', '-ip', $address.IPAddressToString, '-game', 'left4dead2',
        '-port', $port, '+hostname', ('"Lega {0}"' -f $number), '+map', $settings.LEGA_MAP)
    $process = Start-Process -FilePath (Join-Path $directory 'srcds.exe') -WorkingDirectory $directory -ArgumentList $arguments -WindowStyle Hidden -PassThru
    Write-Output "Started Lega $number on port $port (PID $($process.Id))."
}
