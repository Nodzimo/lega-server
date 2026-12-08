# Server File Consistency

`sv_consistency` controls whether L4D2 enforces consistency for critical files when a client joins. The default is `1`.
The [shared server configuration](../../servers/l4d2/base/common/left4dead2/cfg/server.cfg) sets `sv_consistency 0` for
the trimmed build.
[L4D2 cvar reference](https://steamcommunity.com/sharedfiles/filedetails/?id=3541480094).

## File rules

The stock `left4dead2/whitelist.cfg` marks the base, DLC, and update `pak01_dir.vpk` indexes and the base `steam.inf`
with `check_crc`. With consistency enabled, the server rejects a client whose stock VPK index differs from the rebuilt
server index.
[Valve update notes](https://store.steampowered.com/oldnews/4050).

A whitelist exception applies to a selected file. The trimmed profile keeps the stock whitelist and disables
critical-file consistency checks. This allows clients to join with stock files and permits client-side replacement
models subject to the mode's add-on policy. In competitive modes, `addonconfig.cfg` controls whether client add-ons
load.
[L4D2 add-on policy](https://steamcommunity.com/app/550/discussions/0/1744478429683808485/).
