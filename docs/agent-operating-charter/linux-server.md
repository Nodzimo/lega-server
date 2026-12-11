# Linux Server

Run the Linux L4D2 server from Docker Desktop on Windows in Linux container mode. Keep the `lega-server` and
`lega-private` checkouts side by side. The launcher resolves both paths from its own location.

## Install Or Update

1. Stop the running Lega containers in Docker Desktop. SteamCMD updates the game files shared by the instances.
2. Run [`scripts/linux/install-server.cmd`](../../scripts/linux/install-server.cmd). At the `Steam>` prompt, enter
   `login <steam-account>` with an account that owns Left 4 Dead 2. Enter the password and complete Steam Guard when
   prompted. The launcher sets the installation directory before
   login. [Steam Guard](https://help.steampowered.com/en/faqs/view/06b0-26e6-2cf8-254c).
3. Run `app_update 222860`. Use `app_update 222860 validate` for an integrity check or repair, since validation can
   restore files changed or removed from the Steam installation. Wait for SteamCMD to report success, then enter
   `quit`. [SteamCMD command reference](https://developer.valvesoftware.com/wiki/SteamCMD#Downloading_an_App).

An anonymous installation of the Linux build can fail with `Invalid platform` even when SteamCMD accepts the anonymous
login. Lega uses interactive authentication to fetch the Linux build directly. Installing under the Windows platform
and retrying under Linux is another published workaround, including in LinuxGSM. That sequence writes Windows files
into the server installation first. Lega's installation starts with the Linux files only.
[Valve issue #11522](https://github.com/ValveSoftware/steam-for-linux/issues/11522),
[LinuxGSM workaround](https://github.com/GameServerManagers/LinuxGSM/pull/4979/files).

The `install` service and the servers use the same [Compose project](../../compose.yaml). Use the same project name for
both operations. Compose creates the `game` volume on first use and reuses it on subsequent starts. Changing
the project name selects a different set of volumes.

Enter account credentials only at the SteamCMD prompts. The temporary installer keeps the Steam session outside
the game volume, so future installs or updates may prompt again. Ordinary server restarts reuse the installed game.

## Start And Apply Changes

The interactive menu reads [the layout](../../servers/l4d2/layout.toml) with Python 3.11 or newer on Windows.
Double-click [`scripts/linux/start-server.cmd`](../../scripts/linux/start-server.cmd) and enter a server number.
Press Enter for the lowest number, `A` for all servers or `Q` to quit. To skip the menu, run
`scripts/linux/start-server.cmd 3` or `scripts/linux/start-server.cmd all`.
The launcher builds the shared image, prepares the game in the shared `game` volume,
then starts the selected Compose services.
Each running server mounts the game volume read-only and has its own instance volume.

The [container entrypoint](../../docker/linux/start.sh) checks for `srcds_linux`. When
`.lega-prepared` is absent, the maintenance step trims the game and applies the
[Linux C++ runtime cleanup](accelerator.md#linux-c-runtime). The installer clears the marker before an
update or validation. Startup then prepares the selected instance with the current layout, packages,
profiles, and both repositories' configuration. The private server inputs are mounted read-only.
[Assembly order and file ownership](server-layout.md#apply-packages-and-configuration).

The [Dockerfile](../../docker/linux/Dockerfile) uses Canonical's Ubuntu 26.04 LTS container image to keep Linux
dependencies on the Ubuntu package base. The image targets `linux/amd64` and enables `i386` for SteamCMD and the x86
L4D2 runtime. It installs `steamcmd:i386` from Multiverse and preseeds the package's license prompt with `debconf`
for unattended image builds. The image includes `python3` for trimming and assembly and `ca-certificates` for HTTPS
certificate validation. SteamCMD and SRCDS run as `steam`. The build uses the public checkout as its context
and [.dockerignore](../../.dockerignore) limits that context to the runtime inputs.
[Official Ubuntu image](https://hub.docker.com/_/ubuntu/),
[Ubuntu SteamCMD package](https://packages.ubuntu.com/resolute/i386/steamcmd),
[Docker build context](https://docs.docker.com/build/concepts/context/#dockerignore-files).

During the image build, `steamcmd +quit` initializes SteamCMD and supplies the 32-bit `steamclient.so` under
`$HOME/.local/share/Steam/steamcmd/linux32/`. Linking that directory as `$HOME/.steam/sdk32` makes the SteamCMD
library available to SRCDS at its per-user SDK path. In the link command, `--symbolic` creates a symbolic link,
`--force` permits replacing an existing link, and `--no-dereference` treats an existing directory symlink as the
destination instead of creating a link inside the directory it points to.
[Source server Steam library setup](https://docs.ttt2.neoxult.de/server-owners/manual-install/#steamclientso-fix),
[GNU Coreutils `ln` reference](https://www.gnu.org/software/coreutils/manual/coreutils.pdf#page=141).

Each container uses the default SRCDS port `27015`. Compose publishes UDP and TCP on the host port assigned to its
number.

## Connect And Watch The Console

Join `Lega 3` from the game menu or use `connect <host-LAN-IPv4>:27017`.
See [local ports and LAN discovery](server-launch-arguments.md#local-development-ports-and-lan-discovery).
Run `rcon status` after authenticating to confirm the server name and current map.
[Docker Desktop port publishing](https://docs.docker.com/desktop/features/networking/#how-exposed-ports-work),
[Server commands](server-commands.md).

Docker Desktop **Logs** shows the container process's standard output and error streams. For the live SRCDS
console, open **Exec** for the selected service and follow the file written by `-condebug`. It includes game
events and chat lines that can be absent from **Logs**.

```sh
tail --lines=30 --follow /workspace/lega-server/local/instances/linux/lega-3/run/left4dead2/console.log
```

`--lines=30` shows the last 30 lines when the command starts. `--follow` streams new lines as the file grows. Use
`--lines=0` to see only new output. Use RCON to send console commands to the running server.
[Docker container logs](https://docs.docker.com/engine/logging/),
[Docker Desktop container view](https://docs.docker.com/desktop/use-desktop/container/).
