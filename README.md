# lega-server

- [Windows dedicated server](docs/agent-operating-charter/windows-dedicated-server.md)
- [Linux development server in Docker](docs/agent-operating-charter/linux-dev-server.md)

## Linux base image

The [Linux server image workflow](.github/workflows/linux-server-image.yml) builds and checks the public
`linux/amd64` base image on pushes to `main` and publishes it
to [GHCR](https://github.com/Nodzimo/lega-server/pkgs/container/lega-server).
Use the digest from the workflow summary to select the exact published image for deployment.
