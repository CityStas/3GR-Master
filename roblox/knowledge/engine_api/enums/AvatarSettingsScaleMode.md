---
name: AvatarSettingsScaleMode
last_updated: 2026-12-14T17:57:54Z
type: enum
summary: "Whether a character is scaled to fit AvatarBodyRules.CustomWorldHeight."
---

# AvatarSettingsScaleMode

Whether a character is scaled to fit
[AvatarBodyRules.CustomWorldHeight](/docs/reference/engine/classes/AvatarBodyRules.md).

**Type:** enum

## Description

Used by [AvatarBodyRules.ScaleMode](/docs/reference/engine/classes/AvatarBodyRules.md) to determine whether a character is
scaled so its height, in studs, falls within
[AvatarBodyRules.CustomWorldHeight](/docs/reference/engine/classes/AvatarBodyRules.md).

## Items

| Name | Value | Description |
|------|-------|-------------|
| `PlayerChoice` | 0 | The character keeps the height the player chose. This is the default value for [AvatarBodyRules.ScaleMode](/docs/reference/engine/classes/AvatarBodyRules.md). |
| `CustomScale` | 1 | The character is scaled uniformly to the nearest height within [AvatarBodyRules.CustomWorldHeight](/docs/reference/engine/classes/AvatarBodyRules.md). |