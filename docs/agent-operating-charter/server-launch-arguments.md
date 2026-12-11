# Dedicated Server Launch Arguments

The Windows launcher passes these arguments to `srcds.exe`.

| Argument                    | Behavior and purpose                                                                                                                                                                       |
|-----------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `-console`                  | Selects the Windows console interface. The launcher hides the window. Use RCON for commands.                                                                                               |
| `-condebug`                 | Writes console output to `left4dead2/console.log`. Local runs use the file to compare startup, map changes, and warnings across builds. Rebuilding the instance replaces its console file. |
| `-game left4dead2`          | Selects the Left 4 Dead 2 game directory and its content search paths.                                                                                                                     |
| `-port <port>`              | Selects the local Windows server port. SRCDS defaults to `27015`.                                                                                                                          |
| `+hostname "Lega <number>"` | Sets the name shown for the local server in the game menu.                                                                                                                                 |
| `+map c1m2_streets`         | Executes `map c1m2_streets` at startup. The launcher selects Streets, the second chapter of Dead Center, as its repeatable local entry point.                                              |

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

Assign numbered local dev instances consecutive host ports. Instance 1 uses `27015`, instance 2 uses `27016`, and
instance 6 uses `27020`. This gives six distinct ports per host IP within the default LAN scan. Select the
LAN adapter's IPv4 address to make the server reachable on that network. The local launchers default to
loopback for direct connections from the host. For a server absent from the menu, use
`connect <address>:<port>` in the game console.

Windows and Docker Compose read [local.env](../../servers/l4d2/local.env). It sets the host IPv4 address
(`LEGA_BIND_ADDRESS`), initial map (`LEGA_MAP`), and one host port per number (`LEGA_PORT_<number>`).
Set a matching environment variable before launching to override a value without editing the file.
Use distinct host ports when running both platforms on the same address.

## Public matchmaking

Public Lega servers use the stock lobby setting. Leave `sv_allow_lobby_connect_only` unset so the engine
keeps its default of `1`. This preserves the standard lobby and Quick Match flow for players joining
through matchmaking. [L4D2 command inventory](https://convars.l4d2node.org/).

Setting `sv_allow_lobby_connect_only 0` permits direct joins. A match started only by direct connection at
`0` stays outside Quick Match until a public matchmaking session exists. Players can reach the server
directly by address in that
state. [L4D2 matchmaking report](https://github.com/ValveSoftware/Source-1-Games/issues/4164).
