# Server Layout

`servers/l4d2/` holds the versioned inputs for Left 4 Dead 2 builds.

| Path                           | Contents                                                            |
|--------------------------------|---------------------------------------------------------------------|
| `packages/<package>/<target>/` | Runtime files for a dependency selected by the assembler.           |
| `base/<target>/`               | Files shared by every Lega L4D2 build.                              |
| `profiles/<profile>/<target>/` | Files for a selected package and configuration set.                 |
| `source/plugins/`              | Source code and build inputs for Lega plugins and maintained forks. |

Runtime paths are relative to each instance's `run/` directory. For example,
[`base/common/left4dead2/cfg/server.cfg`](../../servers/l4d2/base/common/left4dead2/cfg/server.cfg) becomes
`run/left4dead2/cfg/server.cfg`. The shared game installation supplies the stock files.

## Third-Party Packages

Use a stable, recognizable package name in lowercase kebab case. Pin the upstream release in the inventory.
The assembler reads each required package from its `windows/` or `linux/` directory. The base and profiles
also support `common/` for files shared by both platforms. When Lega manages a
plugin configuration, ship the full file in the package or profile that owns it. Compile Lega plugins and maintained
forks from `source/plugins/` before including their runtime files.

Record the pinned build, upstream links, and package-specific requirements in the appropriate inventory.

- [Server mods](server-mods.md) covers MetaMod:Source and SourceMod.
- [Server extensions](server-extensions.md) covers separately versioned SourceMod extensions.
- [Server plugins](server-plugins.md) covers separately versioned SourceMod plugins.

Review recorded configuration changes in [Plugin config overrides](plugin-config-overrides.md).

## Profile And Instance Layout

The [layout](../../servers/l4d2/layout.toml) assigns profiles to stable server numbers. An empty list selects
the base build. For example, `3 = ["dev"]` adds [AutoReload](server-plugins.md) to Lega 3. To move it, change
both assignments and rebuild both stopped instances. Each keeps its number, port assignment and state.

The files under `profiles/<profile>/<target>/` define the complete contents of that profile. Add files to the
target directory at their destination-relative paths. Keep profile membership in the directory tree and
instance assignments in the layout. Within a profile, a platform file can replace the corresponding
`common/` file. Conflicts between a profile and the base or another selected profile stop assembly.

Both platforms accept a profile containing only `common/`. If a profile has a `windows/` or `linux/` directory,
the directory for the target platform must contain at least one file. For example, assigning a profile with
only `common/` and `windows/` to any instance stops the Linux build. This check covers file presence.
Verify that the required extensions load on each target at startup.

The local menus list the layout numbers in ascending order. Windows starts all listed numbers for `all`.
Docker starts the server services declared in [Compose](../../compose.yaml). When changing the set of numbers,
check both the Compose services and the [local port assignments](../../servers/l4d2/local.env).
Changing profile assignments alone requires no changes to either file.

## Apply Packages And Configuration

Install and prepare the shared game before assembling instances. The assembler selects the required
platform packages, then applies common and platform base inputs from both checkouts. It adds the profiles
assigned to the instance from the shared layout. Keep the two checkouts side by side for local assembly.

The [Linux image build](../../docker/linux/Dockerfile) runs the assembler with `linux --list-public-inputs`
to validate every profile assigned in the layout. [`.dockerignore`](../../.dockerignore)
preserves each profile's `windows/` directory without its contents. Removing the directory would make a profile
with missing Linux files look like a portable `common/` profile.

The [image check](../../.github/workflows/linux-server-image.yml) compares the public input paths in the checkout
and the image. The inventory includes Linux and common files from unassigned profiles too. Add files to their
layer without registering individual paths in Docker or CI.

Keep shared installations in `local/servers/<platform>/`. Use the platform launchers to prepare and start
the selected instances. See [Windows startup](windows-dedicated-server.md#install-assemble-and-start)
and [Linux startup](linux-server.md#start-and-apply-changes).

## Prepare Instance Files

The [assembler](../../scripts/lib/assemble-server.py) uses Python 3.11 or newer for the standard library TOML
reader. Run these commands from the repository root. Substitute `linux` for `windows` to select Linux inputs.

```text
python scripts/lib/assemble-server.py windows --list-instances servers/l4d2/layout.toml
python scripts/lib/assemble-server.py windows --plan servers/l4d2/layout.toml --instance 3
```

The first command lists numbers without loading packages. The second checks the full layout and prints the
files for Lega 3. Replace `--plan` with `--prepare` on the target platform to rebuild that stopped instance.
Omitting `--instance` selects every number.

The assembler validates the layout before replacing any generated files and links shared game assets
into each instance. On Windows, keep the installation and instance trees on the same NTFS volume.

Each preparation replaces `local/instances/<platform>/lega-<number>/run/` for the selected numbers.
The instance keeps its game logs, downloads, EMS files, and SourceMod data and logs under `state/` alongside
`run/`. Prepare these directories while their instances are stopped.
