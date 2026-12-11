---
status: ready
---

# Keep instance numbers in sync when scaling across repositories

## Context

The [layout](../servers/l4d2/layout.toml) assigns profiles to numbered servers. Adding or removing a
server also affects [local ports](../servers/l4d2/local.env), [local Compose](../compose.yaml) and
the production Compose definition in the deployment repository. Adding server 7 to the layout alone
can leave a group launch running only six services. The six-instance deployment and both automatic
triggers were verified with matching revisions. A coordinated release can pause both triggers while
publishing matching revisions. The group launcher and deployment still need a check that detects a
mismatched instance set before launch.

## Outcome

Adding and removing an instance preserves each remaining server's ports and state. A group launch
starts exactly the requested set or fails before starting any game server and identifies missing or
extra numbers. Verify both release orders and define a rollout that keeps mismatched revisions out
of production without requiring the public build to read the deployment repository.

## Next step

In an isolated checkout, add server 7 to the layout only. Compare the numbers offered by the launcher
with the services selected by local Compose. Repeat with an extra Compose service, then use both
cases to assess how the deployment can pair compatible revisions.
