# Lega Server Agent Guide

Lega Server builds and runs Left 4 Dead 2 dedicated servers on Windows and Linux.

- Resolve paths relative to the script or repository. Keep versioned configuration independent of machine-specific
  paths.
- Set arguments and configuration values explicitly when they select a required input or change behavior for a concrete
  reason. Verify defaults before relying on them.
- Use long option names in scripts and documented commands when the tool provides a long form.

## Project checks

Exclude local installations and scratch directories from indexing. Keep versioned files indexed and limit
proofreading exclusions to third-party packages. Scope other exceptions to the affected inspection and files.
After formatting Python, verify that importing each script leaves the command line untouched and that the
assembly plans for both platforms are unchanged.

## References

- [Windows dedicated server](docs/agent-operating-charter/windows-dedicated-server.md) for SteamCMD, ports, and host
  resources.
- [Linux development server](docs/agent-operating-charter/linux-dev-server.md) for Docker, authenticated installation,
  and live console output.
- [Launch arguments](docs/agent-operating-charter/server-launch-arguments.md) for the Windows launcher.
- [Server commands](docs/agent-operating-charter/server-commands.md) for status and performance queries.
- [Server layout](docs/agent-operating-charter/server-layout.md) for build inputs and assembly order.
- [Server file consistency](docs/agent-operating-charter/server-file-consistency.md) for the server profile and
  whitelist behavior.
- [Server content trimming](docs/agent-operating-charter/server-content-trimming.md) for the procedure and measured
  results.
- [Backlog](backlog/README.md) for deferred work.
