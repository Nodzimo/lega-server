# Dedicated Server Launch Arguments

The Windows launcher passes these arguments to `srcds.exe`.

| Argument                       | Behavior and purpose                                                                                                                                                        |
|--------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `-console`                     | Selects the Windows console interface. Local runs use it to inspect startup and issue server commands.                                                                      |
| `-condebug`                    | Writes console output to `left4dead2/console.log`. Local runs use the file to compare startup, map changes, and warnings across builds. The file can include multiple runs. |
| `-game left4dead2`             | Selects the Left 4 Dead 2 game directory and its content search paths.                                                                                                      |
| `-port 27020`                  | Selects the local Windows server port. SRCDS defaults to `27015`.                                                                                                           |
| `+hostname "Lega Dev Loc Win"` | Sets the name shown for the local server in the game menu.                                                                                                                  |
| `+map c1m2_streets`            | Executes `map c1m2_streets` at startup. The launcher selects Streets, the second chapter of Dead Center, as its repeatable local entry point.                               |

[Steam Support launch options](https://help.steampowered.com/en/faqs/view/7D01-D2DD-D75E-2955) describes the `+` syntax
and console logging.
The [Windows SRCDS guide](https://wiki.alliedmods.net/Setting_up_a_Source_Dedicated_Server_%28Windows%29) documents the
console mode, game selection, and initial map.
The [L4D2 console logging reference](https://forums.alliedmods.net/archive/index.php/t-307741.html) confirms the
game-specific log path.

With LAN discovery enabled, the development server appears in the L4D2 menu on UDP port `27020`, within the
[documented LAN scan range of `27015–27020`](https://gameteam.io/blog/left-4-dead-2-dedicated-server-guide/). For a
local instance outside this range, use `connect <address>:<port>` in the game console.

SRCDS executes `left4dead2/cfg/server.cfg` as part of map startup. Put the server profile in that file.
See [server file consistency](server-file-consistency.md) for the setting required by the tested trimmed profile.
