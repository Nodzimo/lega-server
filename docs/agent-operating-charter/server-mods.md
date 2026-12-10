# Server Mods

Lega pins one upstream build of each mod for both Windows and Linux. Each platform uses its own x86 archive.

| Mod                                                    | Pinned build                                                                                                                                | Dependencies          |
|--------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------|-----------------------|
| [MetaMod:Source](../../servers/l4d2/packages/metamod/) | `1.12.0.1231`, stable `1.12`, revision [`a78d029`](https://github.com/alliedmodders/metamod-source/commit/a78d0292e9682f2821ae6fea95760f83) | L4D2 dedicated server |
| [SourceMod](../../servers/l4d2/packages/sourcemod/)    | [`1.12.0.7264`](https://github.com/alliedmodders/sourcemod/releases/tag/1.12.0.7264), stable `1.12`, revision `f1a653c`                     | MetaMod:Source        |

- MetaMod:Source upstream. [Stable builds](https://www.metamodsource.net/downloads.php?branch=stable) ·
  [Source](https://github.com/alliedmodders/metamod-source) · [Installation](https://wiki.alliedmods.net/Installing_Metamod:Source)
- SourceMod upstream. [Stable builds](https://www.sourcemod.net/downloads.php?branch=stable) ·
  [Source](https://github.com/alliedmodders/sourcemod) · [Required versions](https://wiki.alliedmods.net/Required_Versions_(SourceMod))

The MetaMod:Source package retains the L4D2 module and the platform loader selected by `addons/metamod.vdf`.
Check the loaded build with `meta version`. For SourceMod's runtime files, stock plugin selection and upgrade
checks, see [SourceMod packages](sourcemod-packages.md).
