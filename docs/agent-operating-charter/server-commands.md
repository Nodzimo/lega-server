# Dedicated Server Commands

Run these commands in the dedicated server console.

| Command  | What it reports                                                                            | When to use it                                                                                |
|----------|--------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------|
| `status` | Server build, current map, player count and connection details, and hibernation state.     | Confirm the target server and its load before taking measurements.                            |
| `stats`  | Server FPS, engine-reported CPU, incoming and outgoing traffic, uptime, and player counts. | Take a quick performance sample or collect several samples at fixed intervals for comparison. |

Use the host process counters when comparing CPU usage or memory.

## Native L4D2 Client Commands

Enter these commands in the connected player's developer console. They use the game's own controls and voting
system. The active mode and server settings determine which actions or votes are allowed.

| Console command                    | Action                                                                     |
|------------------------------------|----------------------------------------------------------------------------|
| `status`                           | List connection and player details, including the session user ID.         |
| `listissues`                       | List the vote types available on the current server.                       |
| `callvote Kick <userid>`           | Start a kick vote. Get the target's numeric `userid` from `status`.        |
| `callvote ChangeDifficulty Normal` | Vote to set the difficulty. Other values are `Easy`, `Hard`, `Impossible`. |
| `callvote RestartGame`             | Vote to restart the current game.                                          |
| `callvote ChangeMission <mission>` | Vote to change campaign. Use the vote menu for the campaign picker.        |
| `callvote ChangeChapter <map>`     | Vote to change chapter. Use the map's internal name.                       |
| `callvote ReturnToLobby`           | Vote to return the group to the lobby when that option is available.       |
| `callvote ChangeAllTalk`           | Start an all-talk vote when supported by the current mode and server.      |
| `vote Yes` or `vote No`            | Cast a vote in the built-in vote. The default binds are F1 and F2.         |
| `chooseteam`                       | Open the team selection menu in modes that allow team selection.           |
| `jointeam 2 [survivor]`            | Join the survivor team or request an available survivor by name.           |
| `go_away_from_keyboard`            | Use the in-game Take a Break action and let AI control the survivor.       |

[L4D2 vote commands](https://steamcommunity.com/app/550/discussions/0/6382186451024721549/) ·
[Vote types and `listissues`](https://forums.alliedmods.net/showthread.php?page=2&t=162164) ·
[Example chapter vote](https://forums.alliedmods.net/showthread.php?mode=hybrid&t=170445) ·
[Default L4D2 key bindings](https://steamcommunity.com/groups/Low_End_Source/discussions/0/152391920351762324/).

### Take Over A Specific Survivor Bot

In multiplayer co-op, enter idle first. After Take a Break takes effect, request an unoccupied bot by name.
For example, enter these commands separately in the client console while Ellis is controlled by a bot:

```text
go_away_from_keyboard
jointeam 2 ellis
```

Replace `ellis` with the name of a survivor in the current campaign. The documented co-op workflow uses another
human on the survivor team and an unoccupied bot. In a Lega test with one human and three bots on a local dedicated
server, **Take a Break** was disabled and the idle sequence did not work. There is no confirmed stock method
in this reference for selecting a specific bot mid-round under those solo conditions with cheats disabled.
`sb_takecontrol` has the engine's cheat flag and requires server-side `sv_cheats 1`.

[Co-op character-switch procedure](https://steamcommunity.com/sharedfiles/filedetails/?id=2681204023) ·
[Dedicated-server discussion](https://steamcommunity.com/app/550/discussions/0/1693785669851881800/) ·
[L4D2 command flags](https://convars.l4d2node.org/#sb_takecontrol).

## SourceMod Commands

This reference covers the commands registered by the stock plugins selected in the
[Lega SourceMod package](sourcemod-packages.md), build 1.12.0.7264. Windows and Linux ship the same plugin filenames.
The command list comes from the matching upstream plugin sources. The live server determines which plugins loaded,
which admin overrides apply, and whether a command's effect is supported in the current game or mode.

### Find Commands In Game

- In the L4D2 developer console, run `sm_help` or `sm_help 2`. Help shows ten commands per page. For an unpaged
  list, run `sm_searchcmd ""`. Supply a word such as `vote` to filter by command name.
- In chat, type `!help` or `/help`. Read the resulting list in the **client console**. By default, `!` displays
  the typed command in chat and `/` hides it. Both use the same permissions. Drop `sm_` for chat shortcuts, such
  as `!admin` for `sm_admin`. Help omits hidden commands and commands the current player cannot access.
- From the dedicated server console, use `sm plugins list`, then `sm cmds <plugin number>` to inspect the registered
  commands of one loaded plugin. Use the client console to check the commands available to a player or admin in game.

[SourceMod chat triggers](https://wiki.alliedmods.net/Commands_%28SourceMod_Scripting%29#Chat_Triggers) ·
[Admin Help source](https://github.com/alliedmodders/sourcemod/blob/master/plugins/adminhelp.sp) ·
[Per-plugin command lookup](https://forums.alliedmods.net/printthread.php?t=342164).

The tables show default command access. If two permissions are listed, both are required. Server overrides may change
these defaults. Brackets indicate optional arguments. A target can usually be a player name or `#userid`. Group targets
such as `@all` are accepted only by commands that support them. The number in `#userid` comes from `status`.

### Player Commands And Help

| Console                     | Chat                      | Purpose                                                                                                                | Plugin             |
|-----------------------------|---------------------------|------------------------------------------------------------------------------------------------------------------------|--------------------|
| `sm_help [page]`            | `!help [page]`            | List commands available to the current player.                                                                         | `adminhelp.smx`    |
| `sm_searchcmd [text]`       | `!searchcmd <text>`       | Find available commands by name.                                                                                       | `adminhelp.smx`    |
| `sm_revote`                 | `!revote`                 | Reopen the current SourceMod vote to cast or change a vote.                                                            | `basecommands.smx` |
| `sm_cookies [name] [value]` | `!cookies`                | List accessible preferences, read one, or change a writable preference.                                                | `clientprefs.smx`  |
| `sm_settings`               | `!settings`               | Open the client preferences menu.                                                                                      | `clientprefs.smx`  |
| `timeleft`                  | `timeleft` or `!timeleft` | Show the remaining map time or limits when applicable.                                                                 | `basetriggers.smx` |
| `nextmap`                   | `nextmap` or `!nextmap`   | Show the next map known to SourceMod. Lega omits `nextmap.smx`, so this is not a promise of the next campaign chapter. | `basetriggers.smx` |
| `motd`                      | `motd` or `!motd`         | Open the configured message-of-the-day panel.                                                                          | `basetriggers.smx` |
| `ff`                        | `ff` or `!ff`             | Report friendly fire. On L4D2 the stock plugin uses the current difficulty.                                            | `basetriggers.smx` |
| —                           | `currentmap`              | Show the current map.                                                                                                  | `basetriggers.smx` |
| —                           | `thetime`                 | Show the server's current time.                                                                                        | `basetriggers.smx` |

### Administration And Server Tuning

| Console syntax              | Default access | Purpose                                                                                 | Plugin             |
|-----------------------------|----------------|-----------------------------------------------------------------------------------------|--------------------|
| `sm_admin`                  | Generic admin  | Open the admin menu in game.                                                            | `adminmenu.smx`    |
| `sm_who [player]`           | Generic admin  | Inspect player admin access.                                                            | `basecommands.smx` |
| `sm_kick <player> [reason]` | Kick           | Disconnect a player.                                                                    | `basecommands.smx` |
| `sm_map <map>`              | Change map     | Change the server map immediately.                                                      | `basecommands.smx` |
| `sm_cvar <cvar> [value]`    | ConVars        | Read a variable or set a live value. Protected variables can require additional access. | `basecommands.smx` |
| `sm_resetcvar <cvar>`       | ConVars        | Revert a variable to its engine or plugin default.                                      | `basecommands.smx` |
| `sm_execcfg <filename>`     | Config         | Execute a server configuration file.                                                    | `basecommands.smx` |
| `sm_reloadadmins`           | Ban            | Refresh SourceMod's administrator cache.                                                | `basecommands.smx` |
| `sm_rcon <command>`         | RCON           | Run an engine server-console command through SourceMod.                                 | `basecommands.smx` |
| `sm_cancelvote`             | Vote           | Cancel the current SourceMod vote.                                                      | `basecommands.smx` |
| `sm_play <target> <file>`   | Generic admin  | Play a sound to the selected targets.                                                   | `sounds.smx`       |

For a tuning experiment, start with `sm_cvar <name>`, apply the trial value with `sm_cvar <name> <value>`, and keep
accepted changes in the corresponding repository CFG. A value changed in game can be replaced when a CFG runs again.

### Moderation And Messages

| Console syntax                               | Default access | Purpose                                                                        | Plugin               |
|----------------------------------------------|----------------|--------------------------------------------------------------------------------|----------------------|
| `sm_ban <player> <minutes> [reason]`         | Ban            | Ban a connected player. Use `0` for a permanent ban.                           | `basebans.smx`       |
| `sm_banip <ip-or-player> <minutes> [reason]` | Ban            | Ban an IP or the IP of a selected player.                                      | `basebans.smx`       |
| `sm_addban <minutes> <steamid> [reason]`     | RCON           | Add a ban by SteamID, including for a player who is offline.                   | `basebans.smx`       |
| `sm_unban <steamid-or-ip>`                   | Unban          | Remove a ban by SteamID or IP.                                                 | `basebans.smx`       |
| `sm_abortban`                                | Ban            | Cancel the pending ban-reason prompt from the menu.                            | `basebans.smx`       |
| `sm_mute <player>`                           | Chat           | Block a player's voice chat.                                                   | `basecomm.smx`       |
| `sm_unmute <player>`                         | Chat           | Restore a player's voice chat.                                                 | `basecomm.smx`       |
| `sm_gag <player>`                            | Chat           | Block a player's text chat.                                                    | `basecomm.smx`       |
| `sm_ungag <player>`                          | Chat           | Restore a player's text chat.                                                  | `basecomm.smx`       |
| `sm_silence <player>`                        | Chat           | Block voice and text chat.                                                     | `basecomm.smx`       |
| `sm_unsilence <player>`                      | Chat           | Restore voice and text chat.                                                   | `basecomm.smx`       |
| `sm_rename <player> [newname]`               | Slay           | Rename a player.                                                               | `playercommands.smx` |
| `sm_say <message>`                           | Chat           | Send an administrator message to all players in chat.                          | `basechat.smx`       |
| `sm_csay <message>`                          | Chat           | Show a centered message.                                                       | `basechat.smx`       |
| `sm_hsay <message>`                          | Chat           | Show a hint message.                                                           | `basechat.smx`       |
| `sm_dsay <message>`                          | Chat           | Request an on-screen HUD message. Verify display in L4D2 before relying on it. | `basechat.smx`       |
| `sm_tsay [color] <message>`                  | Chat           | Request a colored top-left message.                                            | `basechat.smx`       |
| `sm_msay <message>`                          | Chat           | Send a message using a menu panel.                                             | `basechat.smx`       |
| `sm_chat <message>`                          | Chat           | Send a message to admins.                                                      | `basechat.smx`       |
| `sm_psay <player> <message>`                 | Chat           | Send a private chat message.                                                   | `basechat.smx`       |

Basic Chat also handles `@message` in all chat for `sm_say`, `@@ player message` for `sm_psay`, and
`@@@message` for `sm_csay`. In team chat, `@message` goes to admins and is also available to ordinary players
while `sm_chat_mode` is enabled. These forms are handled by the chat hook and do not have their own entries
in `sm_help`.

### Votes

| Console syntax                         | Default access    | Purpose                                                                          | Plugin          |
|----------------------------------------|-------------------|----------------------------------------------------------------------------------|-----------------|
| `sm_vote <question> [answers...]`      | Vote              | Start a custom multiple-choice poll or a yes/no poll.                            | `basevotes.smx` |
| `sm_votemap <map> [maps...]`           | Vote + Change map | Start a vote to change the map.                                                  | `basevotes.smx` |
| `sm_votekick <player> [reason]`        | Vote + Kick       | Start a vote to kick a player.                                                   | `basevotes.smx` |
| `sm_voteban <player> [reason]`         | Vote + Ban        | Start a vote to ban a player.                                                    | `basevotes.smx` |
| `sm_votegravity <amount> [amounts...]` | Vote              | Start a vote on server gravity.                                                  | `funvotes.smx`  |
| `sm_votealltalk`                       | Vote              | Start a vote to toggle all-talk.                                                 | `funvotes.smx`  |
| `sm_voteff`                            | Vote              | Start a vote to toggle friendly fire where the engine exposes `mp_friendlyfire`. | `funvotes.smx`  |
| `sm_voteburn <player>`                 | Vote + Slay       | Start a vote to ignite a player.                                                 | `funvotes.smx`  |
| `sm_voteslay <player>`                 | Vote + Slay       | Start a vote to kill a player.                                                   | `funvotes.smx`  |

The Fun Votes plugin looks up `sv_gravity`, `sv_alltalk` and `mp_friendlyfire` for the corresponding votes. A
registered command does not establish that its ConVar exists or that the vote works in a given L4D2 mode.

### Player Effects

| Console syntax                 | Default access | Purpose                                                           | Plugin               |
|--------------------------------|----------------|-------------------------------------------------------------------|----------------------|
| `sm_slap <player> [damage]`    | Slay           | Knock the player and optionally apply damage.                     | `playercommands.smx` |
| `sm_slay <player>`             | Slay           | Kill the selected player.                                         | `playercommands.smx` |
| `sm_beacon <player> [0/1]`     | Slay           | Add or remove a beacon effect.                                    | `funcommands.smx`    |
| `sm_timebomb <player> [0/1]`   | Slay           | Add or remove a timed explosive effect.                           | `funcommands.smx`    |
| `sm_burn <player> [seconds]`   | Slay           | Ignite the player.                                                | `funcommands.smx`    |
| `sm_firebomb <player> [0/1]`   | Slay           | Add or remove a timed fire effect.                                | `funcommands.smx`    |
| `sm_freeze <player> [seconds]` | Slay           | Immobilize the player.                                            | `funcommands.smx`    |
| `sm_freezebomb <player> [0/1]` | Slay           | Add or remove a timed freeze effect.                              | `funcommands.smx`    |
| `sm_gravity <player> [amount]` | Slay           | Set the player's gravity multiplier. Omit the amount to reset it. | `funcommands.smx`    |
| `sm_blind <player> [amount]`   | Slay           | Apply or remove a screen fade.                                    | `funcommands.smx`    |
| `sm_noclip <player>`           | Slay + Cheats  | Toggle the player's noclip state.                                 | `funcommands.smx`    |
| `sm_drug <player> [0/1]`       | Slay           | Add or remove disorientation effects.                             | `funcommands.smx`    |

When Lega adds, removes, or overrides a plugin command, update the corresponding group with its syntax, access
and purpose. Check both the plugin's registration and its behavior on a running L4D2 instance when the game
or active mode can affect the result.
