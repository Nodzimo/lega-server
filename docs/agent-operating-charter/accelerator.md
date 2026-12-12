# Accelerator Crash Reporting

Lega includes Accelerator on Windows and Linux and sends reports to [Throttle](https://crash.limetech.org/), its
upstream reporting service. L4D2node offers a compatible receiver for the same extension. Lega uses Throttle because
it is the upstream default and has a verified upload path on both platforms. A switch would need evidence that its
reports are more useful for L4D2. [Accelerator guide](https://forums.alliedmods.net/showthread.php?t=277703) ·
[Throttle source](https://github.com/asherkin/throttle) · [L4D2node](https://l4d2node.org/)

## Package And Configuration

The [extension inventory](server-extensions.md) owns the build pin and download links. Each platform ships the x86
extension, `accelerator.autoload` and `gamedata/accelerator.games.txt`. Keep gamedata intact because it supplies the
engine lookups used to include console history and command-line context in reports. The x64 binaries and SourcePawn
example and include files stay outside the deployed
package. [Accelerator source](https://github.com/asherkin/accelerator/blob/64931dd/extension/extension.cpp)

Set `MinidumpAccount` inside `Core` in the [shared private `core.cfg`](sourcemod-packages.md#configuration) to the
SteamID64 that owns the reports. Sign in to Throttle through Steam using that account. The same setting gives one
account access across Lega instances. Keep the SteamID64 in the private checkout. Leave `MinidumpPresubmit`,
`MinidumpSymbolUpload` and `MinidumpBinaryUpload` at their defaults.
[Upstream configuration and report access](https://forums.alliedmods.net/printthread.php?t=277703)

## Linux C++ Runtime

L4D2 ships old x86 copies of `libstdc++.so.6` and `libgcc_s.so.1` in its `bin/` directory. They supply the C++ standard
library and GCC runtime support. When SRCDS picks up the bundled C++ library, Accelerator can fail to load with
`GLIBCXX_3.4.21 not found`. The bundled library in Lega's Linux installation exported up to `GLIBCXX_3.4.16`.
The bundled `libgcc_s` can also be too old for the system `libstdc++`, so preparation removes the two game copies
together. This affects the Linux loader and the Linux extension build. Windows uses a separate DLL package.
[Accelerator load failure](https://github.com/asherkin/accelerator/issues/44#issuecomment-3626084015) ·
[AlliedModders Linux runtime guide](https://wiki.alliedmods.net/User:Nosoop/Guide/Game_Server_Configuration#Linux_extension_failing_to_load_on_outdated_GLIBCXX_*_version)

SourceMod PR #2622 hides statically linked symbols so native extensions can resolve against the system runtime.
The fix first shipped in SourceMod `1.12.0.7263` and is included in [Lega's pinned build](server-mods.md). The
upstream follow-up confirms that the L4D2-bundled `libstdc++` still needs to be removed and that `LD_PRELOAD`
should be unnecessary with this fix. [SourceMod PR #2622](https://github.com/alliedmodders/sourcemod/pull/2622) ·
[SourceMod build history](https://www.sourcemod.net/downloads.php?branch=stable) · [Upstream follow-up](https://github.com/asherkin/accelerator/issues/44#issuecomment-7123208522)

The [Linux preparation step](linux-server.md#start-and-apply-changes) removes the two files from the installed
Steam game volume before SRCDS starts. The image provides the system x86 libraries. Both extension loading and dump
upload were verified locally with those libraries and the stock `srcds_run` path.

- **Preload system libraries.** A process-specific `LD_PRELOAD` wrapper loaded Accelerator, but added a custom
  launch path. The current SourceMod build and game-volume preparation make that wrapper unnecessary.
  [Earlier Linux upload troubleshooting](https://github.com/asherkin/accelerator/issues/31)
- **Use an older Accelerator build.** Older CentOS-compatible binaries could load on the bundled runtime, but could
  trigger an outdated-client response in Throttle. The upstream recommendation is a current compatible build
  with the runtime corrected. [Upstream discussion](https://github.com/asherkin/accelerator/issues/44)

## Verify Capture And Upload

1. On a local test server, run `sm exts list` and confirm Accelerator is loaded.
2. On Linux, send `kill -ABRT <pid>` to `srcds_linux` using its PID inside the test container. On Windows, start a
   test run with `+sv_cheats 1` before `+map` and execute `sv_crash` in the server console. Return Windows to its
   normal launch
   afterward. [Breakpad signal handling](https://github.com/google/breakpad/blob/main/src/client/linux/handler/exception_handler.cc) ·
   [L4D2 console variables](https://convars.l4d2node.org/#sv_crash)
3. Restart the same numbered instance. Accelerator stores pending dumps in its
   [persistent SourceMod data](server-layout.md#prepare-instance-files) and uploads them at startup.
   For a stopped local Docker container, run this from the repository root, replacing `server-3` with the
   [Compose service](../../compose.yaml) you tested.

   ```sh
   docker compose --env-file servers/l4d2/local.env start server-3
   ```

4. Under the instance's `left4dead2/` directory, check `addons/sourcemod/data/dumps/` for pending dumps.
   Look for `Uploaded crash dump: Crash ID:` in
   `addons/sourcemod/logs/accelerator.log` and open the matching report in Throttle. A symbol-upload error can occur
   independently of a successful minidump
   upload. [Accelerator usage](https://forums.alliedmods.net/printthread.php?t=277703) ·
   [Dump and symbol upload behavior](https://github.com/asherkin/accelerator/issues/31)

Windows engine frames can appear as a module and offset when debugging symbols are unavailable.
[Upstream platform notes](https://forums.alliedmods.net/showthread.php?t=277703)
