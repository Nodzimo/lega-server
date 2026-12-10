# SourceMod Packages

The [L4D2 SourceMod packages](../../servers/l4d2/packages/sourcemod/) use the [pinned upstream build](server-mods.md)
for Windows and Linux. Each package contains the files selected for deployment on its platform.

Selecting files by game, architecture, and feature reduces the number of files copied during assembly and makes
package upgrades easier to review. Apply the same selection to both platforms.

Keep upstream configuration when its unused entries have no effect on server behavior or logs. This keeps the
configuration diff small across SourceMod upgrades.

## Package Footprint

Measurements use the unpacked upstream releases and the selected files in the server packages. Sizes are sums of file
lengths in MiB.

| Package            | Upstream size | Package size | Upstream files | Package files |
|--------------------|--------------:|-------------:|---------------:|--------------:|
| MetaMod, Windows   |         10.87 |         0.48 |             36 |             4 |
| SourceMod, Windows |        144.88 |        59.16 |          1,114 |            94 |
| MetaMod, Linux     |         11.32 |         0.56 |             30 |             5 |
| SourceMod, Linux   |        168.47 |        63.39 |          1,093 |            94 |

The selected packages ship about 10% of the files in the upstream mod archives.

## Runtime Selection

- Keep `addons/metamod/sourcemod.vdf` and the x86 SourceMod runtime. In `addons/sourcemod/bin/`, keep the Metamod
  loader (`sourcemod_mm.dll` on Windows or `sourcemod_mm_i486.so` on Linux), the `sourcemod.2.l4d2` module,
  `sourcemod.logic`, and `sourcepawn.jit.x86`.
- In `extensions/`, keep the shared x86 extensions and the `sdkhooks.ext.2.l4d2` and `sdktools.ext.2.l4d2` variants.
  Omit x64 binaries and modules for other games, including the `l4d` variants for the first Left 4 Dead.
- Deploy the active stock `.smx` set for administration and player features with file-based admin configuration.
  Omit `nextmap.smx` because the plugin rejects L4D2 at load time. Keep upstream `plugins/disabled/`, the compiler,
  includes and stock plugin sources outside the deployment.
  [NextMap game check](https://github.com/alliedmodders/sourcemod/blob/f1a653c/plugins/nextmap.sp#L57-L74)
- Keep English phrase files under `translations/` and their Russian counterparts under `translations/ru/` for the
  selected plugins and SourceMod itself. When removing a plugin, check its `LoadTranslations` calls and remove a phrase
  file only when no retained component loads it.

## Configuration

The private checkout supplies `servers/l4d2/base/common/left4dead2/addons/sourcemod/configs/core.cfg` for both
platforms. The assembler places it at `left4dead2/addons/sourcemod/configs/core.cfg` in each installation.

- Keep the stock `maplists.cfg`. Its map lists are read by name, so sections for omitted plugins can remain.
- Keep the stock `languages.cfg`. SourceMod skips missing localized phrase files without logging a warning.
  The package supplies English and Russian translations.
  [SourceMod translation loader](https://github.com/alliedmodders/sourcemod/blob/master/core/logic/Translator.cpp#L2444-L2478).
- Keep War Mode and its admin menu entries. Administrators can use it to troubleshoot with a reduced plugin set.
- Omit `configs/sql-init-scripts/`. The base uses file-based admins, and Client Preferences creates its own SQLite
  tables. Keep `configs/databases.cfg` and the SQLite driver for Client Preferences.
  [Client Preferences initialization](https://github.com/alliedmodders/sourcemod/blob/master/extensions/clientprefs/extension.cpp).

## Gamedata

Keep the stock `master.games.txt` index in each directory below. SourceMod checks each entry's game and engine
selectors before opening the referenced file, so an entry for another game can stay in the index after its file is
omitted. Keep `common.games.txt` and the core plugin blocklist intact.
[SourceMod gamedata loader](https://github.com/alliedmodders/sourcemod/blob/master/core/logic/GameConfigs.cpp).

| Directory         | Files referenced by the index for L4D2                         |
|-------------------|----------------------------------------------------------------|
| `core.games/`     | `common.games.txt`, `engine.l4d2.txt`, `blocklist.plugins.txt` |
| `sdkhooks.games/` | `common.games.txt`, `game.l4d2.txt`                            |
| `sdktools.games/` | `common.games.txt`, `engine.l4d2.txt`, `game.left4dead2.txt`   |

Keep `funcommands.games.txt` for the Fun Commands plugin. Omit `sm-cstrike.games/` and `sm-tf2.games.txt`.

## Updates

The shared private `core.cfg` sets `"DisableAutoUpdate" "yes"` for both platforms. The upstream default (`"no"`)
loads the updater at startup and allows it to create or overwrite gamedata. Disabling it keeps the deployed
L4D2 gamedata tied to the package reviewed in Git.
[AlliedModders gamedata updating guide](https://wiki.alliedmods.net/Gamedata_Updating_(SourceMod)).
[SourceMod startup code](https://github.com/alliedmodders/sourcemod/blob/master/core/sourcemod.cpp#L2118-L2128).
[Updater file writes](https://github.com/alliedmodders/sourcemod/blob/master/extensions/updater/extension.cpp#L926-L977).

Update SourceMod in a dedicated repository change. Take both platform archives from the same upstream build, record
the new pin in [Server mods](server-mods.md), and apply the package selection above. Review changes to the gamedata
indices and reconcile upstream `core.cfg` changes with the shared private file.

Verify an installation assembled from each updated package before deployment. Copying the updated package over an
existing installation can leave obsolete files that SourceMod may still load. Use `sm version`, `sm exts list`,
and `sm plugins list` to check the loaded build and components. Exercise any extensions loaded on demand by the
selected profile, and check the SourceMod error log for missing gamedata, dependencies, or translations.
