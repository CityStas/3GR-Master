---
name: TextChannelDisplayMode
last_updated: 2026-12-14T17:57:55Z
type: enum
summary: "Determines which text channels the default chat window displays."
---

# TextChannelDisplayMode

Determines which text channels the default chat window displays.

**Type:** enum

## Description

Used by [ChatWindowConfiguration.TextChannelDisplayMode](/docs/reference/engine/classes/ChatWindowConfiguration.md) to choose which
[TextChannels](/docs/reference/engine/classes/TextChannel.md) appear in the default chat window.

## Items

| Name | Value | Description |
|------|-------|-------------|
| `AllTextChannels` | 0 | Displays messages from every text channel in the default chat window. |
| `DefaultTextChannels` | 1 | Displays only default channels (general, system, team, and whisper) in the default chat window. |
