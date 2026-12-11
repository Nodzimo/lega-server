---
status: ready
---

# Keep instance numbers in sync when scaling across repositories

## Context

The [layout](../servers/l4d2/layout.toml) assigns profiles to numbered servers. Adding or removing a
server also affects [local ports](../servers/l4d2/local.env), [local Compose](../compose.yaml) and
the production Compose definition in the deployment repository. Adding server 7 to the layout alone
can leave a group launch running only six services. Either repository can trigger a deployment while
the other still describes the previous set.

## Outcome

Adding and removing an instance preserves each remaining server's ports and state. A group launch
starts exactly the requested set or fails before starting any game server and identifies missing or
extra numbers. Verify both release orders and define a rollout that keeps mismatched revisions out
of production without requiring the public build to read the deployment repository.

## Next step

In an isolated checkout, add server 7 to the layout only. Compare the numbers offered by the launcher
with the services selected by local Compose. Repeat with an extra Compose service, then use both
cases to assess how the deployment can pair compatible revisions.
