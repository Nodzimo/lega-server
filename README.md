# lega-server

- [Windows dedicated server](docs/agent-operating-charter/windows-dedicated-server.md)
- [Linux development server in Docker](docs/agent-operating-charter/linux-dev-server.md)
- [Server layout, dependencies and assembly](docs/agent-operating-charter/server-layout.md)

## Linux base image

The [Linux server image workflow](.github/workflows/linux-server-image.yml) builds and checks the public
`linux/amd64` base image on pushes to `main` and publishes it
to [GHCR](https://github.com/Nodzimo/lega-server/pkgs/container/lega-server).
The workflow uses the same [Dockerfile](docker/linux-dev/Dockerfile) as local Linux development. It compares the
image with
the [assembler's public input list](docs/agent-operating-charter/server-layout.md#apply-packages-and-configuration)
and checks the trim script, Steam client library, and exclusion of the installed game and private inputs. The job
publishes to `latest` with the workflow's GitHub token and can request a downstream deployment after the push
succeeds. The [temporary Docker Engine setup](backlog/remove-ci-docker-engine-workaround.md) documents the
hosted-runner workaround and its removal criteria.
