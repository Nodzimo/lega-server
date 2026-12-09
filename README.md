# lega-server

- [Windows dedicated server](docs/agent-operating-charter/windows-dedicated-server.md)
- [Linux development server in Docker](docs/agent-operating-charter/linux-dev-server.md)
- [Server layout and assembly](docs/agent-operating-charter/server-layout.md)

## Linux base image

The [Linux server image workflow](.github/workflows/linux-server-image.yml) builds and checks the public
`linux/amd64` base image on pushes to `main` and publishes it
to [GHCR](https://github.com/Nodzimo/lega-server/pkgs/container/lega-server).
The workflow uses the same [Dockerfile](docker/linux-dev/Dockerfile) as local Linux development. It checks the
assembly and trim scripts, the Steam client library, and the packaged MetaMod and SourceMod files. It also checks
that the image excludes the installed game and private inputs. The job publishes to `latest` with the workflow's
GitHub token and can request a downstream deployment after the push succeeds. See the [temporary Docker Engine
setup on the hosted runner](backlog/remove-ci-docker-engine-workaround.md) for the workaround and its removal criteria.
