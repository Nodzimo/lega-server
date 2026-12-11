# Server Layout

`servers/l4d2/` holds the versioned inputs for Left 4 Dead 2 builds.

| Path                           | Contents                                                                                                         |
|--------------------------------|------------------------------------------------------------------------------------------------------------------|
| `packages/<package>/<target>/` | Runtime files for a dependency selected by the assembler.                                                        |
| `base/<target>/`               | Files shared by every Lega L4D2 build.                                                                           |
| `profiles/<profile>/<target>/` | Files for a selected package and configuration set.                                                              |
| `instances/<id>/<target>/`     | Files specific to one server process. Use a stable instance ID independent of its hostname, port, and game mode. |
| `source/plugins/`              | Source code and build inputs for Lega plugins and maintained forks.                                              |

Each file under a target is addressed relative to the installed server root. For example,
[`base/common/left4dead2/cfg/server.cfg`](../../servers/l4d2/base/common/left4dead2/cfg/server.cfg) becomes
`left4dead2/cfg/server.cfg` in the installation. Targets are `common`, `windows`, and `linux`.

## Third-Party Packages

Use a stable, recognizable package name in lowercase kebab case. Pin the upstream release in the inventory.
Select runtime files for the game and server architecture. Put shared files under `common/` and platform-specific
files under `windows/` or `linux/`, preserving paths relative to the installed server root. When Lega manages a
plugin configuration, ship the full file in the package or profile that owns it. Compile Lega plugins and maintained
forks from `source/plugins/` before including their runtime files.

Record the pinned build, upstream links, and package-specific requirements in the appropriate inventory.

- [Server mods](server-mods.md) covers MetaMod:Source and SourceMod.
- [Server extensions](server-extensions.md) covers separately versioned SourceMod extensions.
- [Server plugins](server-plugins.md) covers separately versioned SourceMod plugins.

Review recorded configuration changes in [Plugin config overrides](plugin-config-overrides.md).

## Profile And Instance Layout

A server keeps its instance ID across profile changes and launch environments.
The [layout](../../servers/l4d2/layout.toml) assigns a
list of profile names to each instance number. An empty list selects the common server build.

The files under `profiles/<profile>/<target>/` define the complete contents of that profile. Add files to the
target directory at their destination-relative paths. Keep profile membership in the directory tree and
instance assignments in the layout. Within a profile, a platform file can replace the corresponding
`common/` file. Conflicting destinations across selected profiles stop assembly.

Keep launch settings, writable data, and logs owned by the instance. Keep persistent state outside the
generated run directory so rebuilding the file set preserves the instance's data.

## Apply Packages And Configuration

Install and prepare the shared game before assembling instances. The assembler selects the required
platform packages, then applies common and platform base inputs from both checkouts. It adds the profiles
assigned to the instance from the shared layout. Keep the two checkouts side by side for local assembly.

Package selection and destinations belong to the assembler. Docker admits Linux package and base trees through
[`.dockerignore`](../../.dockerignore). The [image check](../../.github/workflows/linux-server-image.yml) compares
`assemble-server.py linux --list-public-inputs` in the checkout and in the built image. This compares the paths
of the layout and public package, base, and profile files for Linux and fails if a file is missing from the image. Add
files to their
layer without adding file names to Docker rules or CI.

Keep shared installations in `local/servers/<platform>/`. Use the platform launchers to prepare and start
the selected instances. See [Windows startup](windows-dedicated-server.md#install-assemble-and-start)
and [Linux startup](linux-dev-server.md#start-and-apply-changes).

## Prepare Instance Files

Use Python 3.11 or newer for TOML layouts. Pass `--instance <number>` to limit either command to one server.
Pass the target platform and run
`python scripts/assemble-server.py windows --plan <layout.toml>` to inspect the file plan. Use
`--prepare <layout.toml>` to prepare instances from the existing game installation for that platform.
The assembler validates the layout before replacing any generated files and links shared game assets
into each instance. On Windows, keep the installation and instance trees on the same NTFS volume.

Each preparation replaces `local/instances/<platform>/lega-<number>/run/` for the numbers in the layout.
The instance keeps its game logs, downloads, EMS files, and SourceMod data and logs under `state/` alongside
`run/`. Prepare these directories while their instances are stopped.
