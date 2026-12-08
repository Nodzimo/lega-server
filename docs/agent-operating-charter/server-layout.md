# Server Layout

`servers/l4d2/` holds the versioned inputs for Left 4 Dead 2 builds.

| Path                           | Contents                                                                                                         |
|--------------------------------|------------------------------------------------------------------------------------------------------------------|
| `packages/<package>/<target>/` | Runtime files for a dependency selected by a profile.                                                            |
| `base/<target>/`               | Files shared by every Lega L4D2 build.                                                                           |
| `profiles/<profile>/<target>/` | Files for a selected package and configuration set.                                                              |
| `instances/<id>/<target>/`     | Files specific to one server process. Use a stable instance ID independent of its hostname, port, and game mode. |
| `source/plugins/`              | Source code and build inputs for maintained plugins.                                                             |

Each file under a target is addressed relative to the installed server root. For example,
[`base/common/left4dead2/cfg/server.cfg`](../../servers/l4d2/base/common/left4dead2/cfg/server.cfg) becomes
`left4dead2/cfg/server.cfg` in the installation. Targets are `common`, `windows`, and `linux`.

## Third-Party Packages

Pin the upstream release and select runtime files for the game, operating system, and dedicated server architecture.
Place the selected files under the platform directory, preserving their paths relative to the installed server root.

The [L4D2 MetaMod package](../../servers/l4d2/packages/metamod/) targets x86 on Windows and Linux. The package
includes the game-specific MetaMod module and the platform loader referenced by `addons/metamod.vdf`.
Use the same selection rule for each game and identify the loaded package with `meta version`.
[MetaMod installation guide](https://wiki.alliedmods.net/Installing_Metamod:Source).

[SourceMod packages](sourcemod-packages.md) defines the runtime files selected for L4D2 on Windows and Linux.

## Assembly Order

1. Prepare the game installation for the target platform and apply [content trimming](server-content-trimming.md).
2. Install the profile's pinned dependencies for that platform. Compile maintained plugins from their source inputs.
3. Apply `base`, the selected profile, and the instance in that order. Within each layer apply `common` first and
   the target platform second. Additional input trees use the same layout and order. Multiple providers for the same
   destination require an explicit replacement that identifies the destination and the selected provider.
4. Apply launch-time settings to the selected instance. Each instance owns its writable data and logs.

## Apply Packages And Configuration

Apply the repository files to a stopped server after installation and trimming. On Windows, run
[`scripts/assemble-server.cmd`](../../scripts/assemble-server.cmd). For a Linux installation, run
`python3 scripts/assemble-server.py linux` from the repository root. The assembler uses
`local/servers/<platform>/` and reads the private inputs from the sibling `lega-private` checkout.

The assembler applies the platform packages, then the common and platform base files from both repositories.
Two inputs in the same layer cannot supply the same destination. A later layer can replace a file from an earlier
layer.

Each run copies new and changed files and leaves matching files in place. It removes obsolete files from MetaMod's
`bin/` and SourceMod's `bin/`, `extensions/`, `gamedata/`, `plugins/`, `translations/`, and
`configs/sql-init-scripts/`. Manage the contents of those directories through the repository. Shared configuration
directories receive individual files. Install from a clean game base when retiring an override of a stock game file.

Keep downloaded archives in `local/downloads/`, unpacked tools in `local/tools/`, and local installations in
`local/servers/`. Use the source tree to build plugins and the layers to copy deployment files.
