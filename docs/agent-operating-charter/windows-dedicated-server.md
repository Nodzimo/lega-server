# Windows Dedicated Server

Install and update Left 4 Dead 2 Dedicated Server with SteamCMD using app ID `222860`. When choosing a target directory,
set `force_install_dir` before signing in. Use `validate` for deliberate integrity checks or repairs because it can
replace modified files shipped by
Steam. [SteamCMD command reference](https://developer.valvesoftware.com/wiki/SteamCMD#Running_SteamCMD), [Steam Support installation FAQ](https://help.steampowered.com/en/faqs/view/5E9C-65C2-C968-98DC), [Steam application metadata](https://steamdb.info/app/222860/).

[`scripts/windows/install-server.cmd`](../../scripts/windows/install-server.cmd) uses anonymous login and explicitly
selects the
Windows depot with `+@sSteamCmdForcePlatformType windows`. The explicit platform avoids the `Missing configuration`
error seen with automatic selection. Use the [Linux installation procedure](linux-server.md#install-or-update)
for the Linux depot.

## Install, assemble, and start

1. Keep the SteamCMD archive in `local/tools/steamcmd/` and extract it to `local/tools/steamcmd/steamcmd/`.
   Put PowerShell 7 (`pwsh`) and Python 3.11 or newer (`python`) on the PATH.
   Set up the sibling checkout described in [Server layout and assembly](server-layout.md).
2. Run [`scripts/windows/install-server.cmd`](../../scripts/windows/install-server.cmd) and wait for SteamCMD to report
   success.
   It installs or updates `local/servers/windows/`. Stop the server before updating the game files.
3. Run [`scripts/windows/trim-server.cmd`](../../scripts/windows/trim-server.cmd) if you want to remove stock videos and
   textures.
4. Double-click [`scripts/windows/start-server.cmd`](../../scripts/windows/start-server.cmd) and enter a server number.
   Press Enter for the lowest number, `A` for all servers or `Q` to quit. To skip the menu, run
   `scripts/windows/start-server.cmd 3` or `scripts/windows/start-server.cmd all`.
   Stop the selected instances before starting them again with changed files.
5. Join `Lega 3` from the game menu or use `connect <host-LAN-IPv4>:27017`.
   See [local ports and LAN discovery](server-launch-arguments.md#local-development-ports-and-lan-discovery).

Use [`scripts/windows/assemble-server.cmd`](../../scripts/windows/assemble-server.cmd) to prepare the files without
starting SRCDS.
Pass `--instance 3` to prepare a single stopped server.

SRCDS uses `27015/UDP` for gameplay by
default. [Steam Support port reference](https://help.steampowered.com/en/faqs/view/2EA8-4D75-DA21-31EB).

SteamDB lists approximately 4.38 GiB to download and 9.04 GiB installed for the public Windows
depots. [SteamDB depot sizes](https://steamdb.info/app/222860/depots/).

The general SRCDS memory guidance cites 512 MB as a generic floor and 4 GB or more for a host with a newer OS. These
figures apply to SRCDS
broadly. [Source Dedicated Server reference](https://developer.valvesoftware.com/wiki/Source_Dedicated_Server), [Secondary source reporting the figures](https://primcast.com/workloads/left-4-dead-2-dedicated-server#will-a-modest-machine-keep-up).
