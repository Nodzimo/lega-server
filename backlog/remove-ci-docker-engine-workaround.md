---
status: waiting
review_after: 2027-01-09
---

# Remove the Docker Engine setup workaround from CI

## Context

The GitHub-hosted Ubuntu 26.04 runner image `20261129.15.1` shipped Docker Engine 29.4.2.
During the image build, the 32-bit SteamCMD bootstrap failed at `steamcmd +quit` with
`Steamcmd needs to be online to update` and exit code 254. Docker 29.4.3 fixed the
`socketcall` restriction that broke 32-bit workloads.

The [Linux server image workflow](../.github/workflows/linux-server-image.yml) uses Docker's official
setup action to install a current stable engine before building. The build, image checks, and GHCR
publication passed with that setup.

## Outcome

The hosted runner's built-in Docker Engine completes a fresh SteamCMD bootstrap, passes the image
checks, and publishes the image to GHCR. Remove the `Set up Docker Engine` step and its comment.

## Resume when

The [Ubuntu 26.04 runner software list](https://github.com/actions/runner-images/blob/main/images/ubuntu/Ubuntu2604-Readme.md)
shows Docker Engine 29.4.3 or later.

## Next step

Check the Docker Server version for the exact runner image in `Set up job`. Run the Linux image
workflow using its built-in Docker Engine and verify that the SteamCMD layer runs without a cache hit,
the image checks pass, and the published digest resolves in GHCR.

## References

- [Failed Lega build](https://github.com/Nodzimo/lega-server/actions/runs/48254389598/job/148132390622)
- [Software on the affected runner image](https://github.com/actions/runner-images/blob/ubuntu26/20261129.15/images/ubuntu/Ubuntu2604-Readme.md)
- [SteamCMD compatibility report on GitHub runners](https://github.com/steamcmd/docker/issues/93)
- [Docker Engine 29.4.3 release notes](https://docs.docker.com/engine/release-notes/29/#2943)
- [Successful Lega build and publication](https://github.com/Nodzimo/lega-server/actions/runs/48257147841/job/148146782216)
