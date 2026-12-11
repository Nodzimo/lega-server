---
status: ready
---

# Run a local server from the public checkout alone

## Context

The public Linux image can build on its own. [Instance assembly](../scripts/lib/assemble-server.py) requires a
second checkout for base settings. [Local Compose](../compose.yaml) also requires that directory as a bind
mount. A fresh public checkout therefore cannot start a server after installing the game.

## Outcome

A clean public checkout can start a local server on both Windows and Linux with the installed game and
public defaults. Remote administration stays disabled without credentials. Verify that supplied private
settings take effect and that deployment fails if required inputs are missing.

## Next step

Trace the required base directories, the Compose mount and the configuration files executed at map startup.
Identify the smallest set of public defaults and test with the second checkout absent.
