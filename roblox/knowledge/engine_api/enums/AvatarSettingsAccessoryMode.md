---
name: AvatarSettingsAccessoryMode
last_updated: 2026-12-14T17:57:54Z
type: enum
summary: "Whether rigid accessories are limited to AvatarAccessoryRules.LimitBounds."
---

# AvatarSettingsAccessoryMode

Whether rigid accessories are limited to
[AvatarAccessoryRules.LimitBounds](/docs/reference/engine/classes/AvatarAccessoryRules.md).

**Type:** enum

## Description

Used by [AvatarAccessoryRules.AccessoryMode](/docs/reference/engine/classes/AvatarAccessoryRules.md) to determine whether rigid
accessories are limited to [AvatarAccessoryRules.LimitBounds](/docs/reference/engine/classes/AvatarAccessoryRules.md). Layered
clothing isn't affected; see [AvatarSettingsClothingMode](/docs/reference/engine/enums/AvatarSettingsClothingMode.md).

## Items

| Name | Value | Description |
|------|-------|-------------|
| `PlayerChoice` | 0 | Accessory size isn't limited. This is the default value for [AvatarAccessoryRules.AccessoryMode](/docs/reference/engine/classes/AvatarAccessoryRules.md). |
| `CustomLimit` | 1 | Each rigid accessory that extends outside [AvatarAccessoryRules.LimitBounds](/docs/reference/engine/classes/AvatarAccessoryRules.md) is handled as [AvatarAccessoryRules.LimitMethod](/docs/reference/engine/classes/AvatarAccessoryRules.md) specifies. |