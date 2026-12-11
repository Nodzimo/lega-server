# Dedicated Server Launch Arguments

Both launchers set `+hostname "Lega <number>"` and `+map <map>`. Local runs start on `c1m2_streets`,
the second chapter of Dead Center. `-condebug` writes console output to `left4dead2/console.log` in
each instance's run directory. Rebuilding the instance replaces this log.

[Windows](../../scripts/lib/start-server.ps1) uses `-console` for unattended startup and `-game left4dead2`
to select the game. The launcher hides the console window. Use RCON for commands.
`-ip` and `-port` select the local address and requested port. If the port is busy, L4D2 can select
another even with `-strictportbind`. Check the `Network:` line in the instance log for the actual port.

[Linux](../../docker/linux/start.sh) uses the L4D2 `srcds_run` wrapper, which selects `left4dead2`
by default. `-norestart` lets a server failure stop the container so the wrapper cannot silently
restart the process inside it.

[Steam Support launch options](https://help.steampowered.com/en/faqs/view/7D01-D2DD-D75E-2955) describes the `+` syntax
and console logging.
The [Windows SRCDS guide](https://wiki.alliedmods.net/Setting_up_a_Source_Dedicated_Server_%28Windows%29) documents the
console mode, game selection, and initial map.
The [L4D2 console logging reference](https://forums.alliedmods.net/archive/index.php/t-307741.html) confirms the
game-specific log path.

SRCDS executes `left4dead2/cfg/server.cfg` as part of map startup. Put the server profile in that file.
See [server file consistency](server-file-consistency.md) for the setting required by the tested trimmed profile.

## Local development ports and LAN discovery

The L4D2 client scans UDP ports `27015–27020` inclusive by default, as listed in `mm_server_search_lan_ports`.
In the client, enable **Options → Multiplayer → Automatically Discover LAN Games**. Reachable LAN servers can appear
under **Steam Group Servers** in the main menu. Leave `sv_steamgroup` unset for this local workflow.
[L4D2 client configuration](https://steamcommunity.com/groups/Low_End_Source/discussions/0/152391920351762324/) ·
[L4D2 LAN setup guide](https://steamcommunity.com/sharedfiles/filedetails/?id=2932371608).

Windows and Docker Compose share [local.env](../../servers/l4d2/local.env). It assigns ports `27015–27020`
to instances 1–6 and sets the initial map (`LEGA_MAP`). The Linux launcher passes the configured port to SRCDS
with `-port`. Compose publishes TCP and UDP on that same number. Override `LEGA_PORT_<number>` or `LEGA_MAP` in
the environment for one launch. Test Windows and Docker in turn when using the default ports on the same host.

### Why local servers listen on all interfaces

Discovery uses UDP broadcasts. RCON uses TCP. A successful RCON command alone does not establish that
players can discover or join a server.

- **Windows.** With `-ip 127.0.0.1`, RCON worked but LAN discovery and a local game connection failed.
  Omitting `-ip` restored UDP discovery but bound RCON to a Hyper-V adapter on a multi-adapter host.
  `-ip 0.0.0.0` binds both sockets on all IPv4 interfaces without hardcoding an adapter address.
  In a local Windows check with the game closed, Steam marked Left 4 Dead 2 as running when a test
  instance omitted `-ip`. The Steam client logged the test `srcds.exe` under game App ID `550`.
  With the standard launcher and `-ip 0.0.0.0`, Windows servers ran and the player could launch the game
  afterward. Keep the explicit wildcard bind for this launcher.
  [Similar Steam client report](https://steamcommunity.com/groups/SteamClientBeta/discussions/0/1736633878450918615/).
- **Docker Desktop.** Publishing on `127.0.0.1` allowed direct queries from the host but missed LAN
  broadcasts. [Compose](../../compose.yaml) omits `host_ip` so Docker publishes on
  [all host addresses by default](https://docs.docker.com/engine/network/port-publishing/).

These bindings expose game and RCON ports beyond the host. Restrict access to trusted networks.
Use `connect <host-LAN-IPv4>:<port>` for a direct game connection, even from the host itself.
`0.0.0.0` is a bind address, not a connection destination.

Both configurations passed menu discovery, player joins, and RCON checks on L4D2. Recheck all three
after network or engine
changes. [An L4D2 loopback report](https://steamcommunity.com/app/550/discussions/0/592910270842812704/)
describes a similar failure. [AlliedModders](https://forums.alliedmods.net/showthread.php?nojs=1&t=301062)
reports wildcard binding issues with log forwarding and RCON in some Source games. Verify those features
before reusing this setting in another game.

## Public matchmaking

Public Lega servers use the stock lobby setting. Leave `sv_allow_lobby_connect_only` unset so the engine
keeps its default of `1`. This preserves the standard lobby and Quick Match flow for players joining
through matchmaking. [L4D2 command inventory](https://convars.l4d2node.org/).

Setting `sv_allow_lobby_connect_only 0` permits direct joins. A match started only by direct connection at
`0` stays outside Quick Match until a public matchmaking session exists. Players can reach the server
directly by address in that
state. [L4D2 matchmaking report](https://github.com/ValveSoftware/Source-1-Games/issues/4164).
