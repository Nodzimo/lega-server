# Server Layout

`servers/l4d2/` holds the versioned inputs for Left 4 Dead 2 builds.

| Path                           | Contents                                                                                                         |
|--------------------------------|------------------------------------------------------------------------------------------------------------------|
| `packages/<package>/<target>/` | Runtime files for a dependency selected by the assembler.                                                        |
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

Record the installed build, upstream source and dependency requirements in the appropriate inventory.

- [Server mods](server-mods.md) covers MetaMod:Source and SourceMod.
- [Server extensions](server-extensions.md) covers separately versioned SourceMod extensions.

Add a plugin or Workshop add-on inventory when the first independently versioned item of that kind is adopted.

## Profile And Instance Layout

The current assembler reads `packages/` and `base/`. The planned order for a profile-based build is `base`, the
selected profile, then the instance. Within each layer, apply `common` before the platform target. Public and
private inputs follow the same layout. For an intentional replacement in a profile or instance, identify the
destination and the selected provider explicitly.

Compile maintained plugins from `source/plugins/` before
including their runtime files in the build. Keep launch settings, writable data, and logs specific to each instance.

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

Keep original server package archives and their extracted contents in `local/upstream/`, grouped by package type.
Keep each local tool archive beside its extracted
directory under `local/tools/`. Keep local server installations in
`local/servers/`.
