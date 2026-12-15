---
name: ReplicateInstanceDestroySetting
last_updated: 2026-12-14T17:57:55Z
type: enum
summary: "Controls how `Instance:Destroy()` calls are replicated from server to clients."
---

# ReplicateInstanceDestroySetting

Controls how `Instance:Destroy()` calls are replicated from server to clients.

**Type:** enum

## Description

This enum has no effect. The `Workspace` property that used it has been
removed, and `Instance:Destroy()` calls on the server are always replicated to
clients.

## Items

| Name | Value | Description |
|------|-------|-------------|
| `Default` | 0 | Uses the engine-default instance destroy replication behavior. |
| `Disabled` | 1 | Uses legacy instance destroy replication behavior. |
| `Enabled` | 2 | Uses improved instance destroy replication behavior. |