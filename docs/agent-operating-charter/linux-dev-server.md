# Linux Development Server

Run the Linux L4D2 server from Docker Desktop on Windows in Linux container mode. Keep the `lega-server` and
`lega-private` checkouts side by side. The launcher resolves both paths from its own location.

## Install Or Update

1. Stop `lega-linux-dev` in Docker Desktop if it is running. SteamCMD updates the same installation the server uses.
2. Run [`scripts/install-linux-dev.cmd`](../../scripts/install-linux-dev.cmd). At the `Steam>` prompt, enter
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

Enter account credentials only at the SteamCMD prompts. The temporary installer keeps the Steam session outside
the game volume, so future installs or updates may prompt again. Ordinary server restarts reuse the installed game.

## Start And Apply Changes

Run [`scripts/start-linux-dev.cmd`](../../scripts/start-linux-dev.cmd) after installing the game or changing the
repository inputs. The launcher runs [Docker Compose](../../compose.yaml), which builds the image with Docker's
build cache and recreates the container so the entrypoint applies the current repository files. Compose uses the
existing external volume `lega-linux-dev` created by the installer. The volume keeps the installed game and its
writable data across container replacements.
[Docker Compose volumes](https://docs.docker.com/reference/compose-file/volumes/#external).

The [container entrypoint](../../docker/linux-dev/start.sh) checks for `srcds_linux` and prepares the game when
`.lega-prepared` is absent or empty. Preparation trims the game base and removes the bundled `bin/libstdc++.so.6`
and `bin/libgcc_s.so.1` so the server and its extensions use the system x86 libraries. Existing volumes with an empty
marker run this step once. The installer clears the marker on entry so preparation runs again after an update or
validation.
The entrypoint applies the Linux packages and both repositories' configuration at every start.
The image includes the assembly and trimming scripts, Linux packages, and public base files. The launcher mounts
the private server input tree read-only. The game installation lives in the external volume.
[Assembly order and file ownership](server-layout.md#apply-packages-and-configuration).

The [Dockerfile](../../docker/linux-dev/Dockerfile) uses Canonical's Ubuntu 26.04 LTS container image to keep Linux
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

Compose reads `LEGA_SERVER_NAME` for the name shown in the game browser and `LEGA_PUBLISHED_PORT` for the
host port published for both gameplay (UDP) and RCON (TCP). The defaults are `Lega Dev Loc Lin` and `27019`.
The port inside the container stays `27019`. To override the defaults, set the variables in PowerShell before
running the launcher from the repository root.

```powershell
$env:LEGA_SERVER_NAME = 'Lega Linux Test'
$env:LEGA_PUBLISHED_PORT = '27018'
.\scripts\start-linux-dev.cmd
```

The entrypoint passes the name to `+hostname` with literal double quotes. `srcds_run` expands its command
string without shell quotes, so SRCDS needs those literal double quotes to parse a multiword name.
[Compose interpolation](https://docs.docker.com/reference/compose-file/interpolation/),
[shell field splitting](https://man7.org/linux/man-pages/man1/dash.1.html).

## Connect And Watch The Console

See [local development ports and LAN discovery](server-launch-arguments.md#local-development-ports-and-lan-discovery)
for in-game menu discovery and port assignments for numbered instances.

With no host address in the port mapping, Docker Desktop listens on all host interfaces. From the same Windows
machine, use `connect 127.0.0.1:27019` in the game console or substitute the configured host port. `127.0.0.1` is
the Windows host's loopback address. Docker forwards the connection to the server in the container.
Run `rcon status` after authenticating to confirm the server name and current map.
[Docker Desktop port publishing](https://docs.docker.com/desktop/features/networking/#how-exposed-ports-work),
[Server commands](server-commands.md).

Docker Desktop **Logs** shows the container process's standard output and error streams. For the live SRCDS
console, open **Containers → lega-linux-dev → Exec** and follow the file written by `-condebug`. It includes game
events and chat lines that can be absent from **Logs**.

```sh
tail --lines=30 --follow /workspace/lega-server/local/servers/linux/left4dead2/console.log
```

`--lines=30` shows the last 30 lines when the command starts. `--follow` streams new lines as the file grows. Use
`--lines=0` to see only new output. Use RCON to send console commands to the running server.
[Docker container logs](https://docs.docker.com/engine/logging/),
[Docker Desktop container view](https://docs.docker.com/desktop/use-desktop/container/).
