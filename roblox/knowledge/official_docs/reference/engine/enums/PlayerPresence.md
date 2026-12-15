---
name: PlayerPresence
last_updated: 2026-12-14T17:57:55Z
type: enum
summary: "Indicates whether a player's device has finished loading the experience."
---

# PlayerPresence

Indicates whether a player's device has finished loading the experience.

**Type:** enum

## Description

Used by [Player.Presence](/docs/reference/engine/classes/Player.md). A player starts as
[PlayerPresence.Loading](/docs/reference/engine/enums/PlayerPresence.md) when they join and becomes
[PlayerPresence.Connected](/docs/reference/engine/enums/PlayerPresence.md) once their device has finished loading the
experience.

## Items

| Name | Value | Description |
|------|-------|-------------|
| `Loading` | 0 | The player has joined the server, but their device is still loading the experience or is showing something in front of it, such as a pre-roll ad. |
| `Connected` | 1 | The player's device has finished loading the experience and is showing it. |
