# Server Extensions

This inventory tracks separately versioned SourceMod extensions. Extensions shipped with SourceMod use the
[SourceMod build pin](server-mods.md) and its [runtime selection](sourcemod-packages.md).

## Accelerator

[Accelerator](accelerator.md) uses `2.6.0-git167-64931dd`, an official LimeTech snapshot for Windows and Linux x86.
It requires the pinned SourceMod build and its bundled `webternet` extension.

[Build index](https://builds.limetech.io/?p=accelerator) ·
[Windows ZIP](https://builds.limetech.io/files/accelerator-2.6.0-git167-64931dd-windows.zip) ·
[Linux ZIP](https://builds.limetech.io/files/accelerator-2.6.0-git167-64931dd-linux.zip) ·
[Source revision](https://github.com/asherkin/accelerator/commit/64931dd) ·
[AlliedModders discussion](https://forums.alliedmods.net/showthread.php?t=277703)

The startup banner can show `2.6.0-manual`. Identify the package by its pinned archive and source revision.
Select a build compatible with the pinned SourceMod branch when upgrading. The separate SourceMod 1.13 pre-release
addresses an extension API mismatch on that
branch. [Compatibility issue](https://github.com/asherkin/accelerator/issues/51) ·
[Upstream releases](https://github.com/asherkin/accelerator/releases)
