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

A server keeps its instance ID across profile changes and launch environments. A build layout assigns a
list of profile names to each instance number. An empty list selects the common server build.

The files under `profiles/<profile>/<target>/` define the complete contents of that profile. Add files to the
target directory at their destination-relative paths. Keep profile membership in the directory tree and
instance assignments in the layout. Within a profile, a platform file can replace the corresponding
`common/` file. Conflicting destinations across selected profiles stop assembly.

Keep launch settings, writable data, and logs owned by the instance. Keep persistent state outside the
generated run directory so rebuilding the file set preserves the instance's data.

## Apply Packages And Configuration

Apply packages and base inputs to a stopped server after installation and
[content trimming](server-content-trimming.md). On Windows, run
[`scripts/assemble-server.cmd`](../../scripts/assemble-server.cmd). On Linux, run
`python3 scripts/assemble-server.py linux`
from the repository root or use the [Linux development launcher](linux-dev-server.md) to run it inside Docker.
The assembler writes to `local/servers/<platform>/` under `lega-server` and reads the private inputs from the
sibling directory named `lega-private`. Locally, use sibling checkouts. In Docker, supply the inputs at
`/workspace/lega-private/servers/l4d2/base/`.

The assembler selects the required packages for the platform, applies `base/common/` from both checkouts, then
applies `base/<platform>/` from both checkouts. Two inputs in the same layer cannot supply the same destination.
A later layer can replace a file from an earlier layer.

Package selection and destinations belong to the assembler. Docker admits Linux package and base trees through
[`.dockerignore`](../../.dockerignore). The [image check](../../.github/workflows/linux-server-image.yml) compares
`assemble-server.py linux --list-public-inputs` in the checkout and in the built image. This compares the paths
of all selected public package and base files and fails if a file is missing from the image. Add files to their
layer without adding file names to Docker rules or CI.

Each run copies new and changed files and leaves matching files in place. It removes obsolete files from MetaMod's
`bin/` and SourceMod's `bin/`, `extensions/`, `gamedata/`, `plugins/`, `translations/`, and
`configs/sql-init-scripts/`. Manage the contents of those directories through the repository. The assembler also
removes `left4dead2/cfg/rcon.cfg` and SourceMod's `configs/admins_simple.ini` when their inputs are removed.
Other shared configuration directories receive individual files. Install from a clean game base when retiring an
override of a stock game file.

Keep local server installations in `local/servers/`.

## Prepare Instance Files

Use Python 3.11 or newer for TOML layouts. Pass the target platform and run
`python scripts/assemble-server.py windows --plan <layout.toml>` to inspect the file plan. Use
`--prepare <layout.toml>` to prepare instances from the existing game installation for that platform.
The assembler validates the layout before replacing any generated files and links shared game assets
into each instance. On Windows, keep the installation and instance trees on the same NTFS volume.

Each preparation replaces `local/instances/<platform>/lega-<number>/run/` for the numbers in the layout.
The instance keeps its game logs, downloads, EMS files, and SourceMod data and logs under `state/` alongside
`run/`. Prepare these directories while their instances are stopped.
