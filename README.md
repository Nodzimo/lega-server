# lega-server

- [Windows dedicated server](docs/agent-operating-charter/windows-dedicated-server.md)
- [Linux development server in Docker](docs/agent-operating-charter/linux-dev-server.md)

## Linux base image

The [Linux server image workflow](.github/workflows/linux-server-image.yml) builds and checks the public
`linux/amd64` base image on pushes to `main` and publishes it
to [GHCR](https://github.com/Nodzimo/lega-server/pkgs/container/lega-server).
The workflow publishes to the default `latest` tag. To trigger Coolify after publication, add repository secrets
`COOLIFY_DEPLOY_WEBHOOK` and `COOLIFY_TOKEN` with the resource webhook URL and a token with deploy permission.
[Coolify deploy webhooks](https://coolify.io/docs/core/automation/deploy-webhooks).
