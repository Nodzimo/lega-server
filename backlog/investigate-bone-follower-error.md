---
status: ready
---

# Investigate the invalid bone follower on Streets

## Context

The dedicated server logs `ERROR: Tried to create bone follower on invalid bone joint27` while initializing
`c1m2_streets`. A client can still join the map. The affected entity and gameplay impact are unknown.

## Outcome

Identify the entity and model that reference `joint27`, establish when the error occurs and what it affects, and document
the available fixes and their trade-offs.

## Next step

Check for upstream reports of the exact error and compare startup logs from stock and trimmed installations of the
same L4D2 build on `c1m2_streets`.
