# Windows Dedicated Server

Install and update Left 4 Dead 2 Dedicated Server with SteamCMD using app ID `222860`. When choosing a target directory,
set `force_install_dir` before signing in. Use `validate` for deliberate integrity checks or repairs because it can
replace modified files shipped by
Steam. [SteamCMD command reference](https://developer.valvesoftware.com/wiki/SteamCMD#Running_SteamCMD), [Steam Support installation FAQ](https://help.steampowered.com/en/faqs/view/5E9C-65C2-C968-98DC), [Steam application metadata](https://steamdb.info/app/222860/).

[`scripts/install-server.cmd`](../../scripts/install-server.cmd) uses anonymous login and explicitly selects the
Windows depot with `+@sSteamCmdForcePlatformType windows`. The explicit platform avoids the `Missing configuration`
error seen with automatic selection. Use the [Linux installation procedure](linux-dev-server.md#install-or-update)
for the Linux depot.

SRCDS uses `27015/UDP` for gameplay by
default. [Steam Support port reference](https://help.steampowered.com/en/faqs/view/2EA8-4D75-DA21-31EB).

SteamDB lists approximately 4.38 GiB to download and 9.04 GiB installed for the public Windows
depots. [SteamDB depot sizes](https://steamdb.info/app/222860/depots/).

The general SRCDS memory guidance cites 512 MB as a generic floor and 4 GB or more for a host with a newer OS. These
figures apply to SRCDS
broadly. [Source Dedicated Server reference](https://developer.valvesoftware.com/wiki/Source_Dedicated_Server), [Secondary source reporting the figures](https://primcast.com/workloads/left-4-dead-2-dedicated-server#will-a-modest-machine-keep-up).
