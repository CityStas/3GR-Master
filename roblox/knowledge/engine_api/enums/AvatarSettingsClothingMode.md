---
name: AvatarSettingsClothingMode
last_updated: 2026-12-14T17:57:54Z
type: enum
summary: "Whether layered clothing is limited to AvatarClothingRules.LimitBounds."
---

# AvatarSettingsClothingMode

Whether layered clothing is limited to
[AvatarClothingRules.LimitBounds](/docs/reference/engine/classes/AvatarClothingRules.md).

**Type:** enum

## Description

Used by [AvatarClothingRules.ClothingMode](/docs/reference/engine/classes/AvatarClothingRules.md) to determine whether layered
clothing is limited to [AvatarClothingRules.LimitBounds](/docs/reference/engine/classes/AvatarClothingRules.md).

## Items

| Name | Value | Description |
|------|-------|-------------|
| `PlayerChoice` | 0 | Layered clothing isn't limited. This is the default value for [AvatarClothingRules.ClothingMode](/docs/reference/engine/classes/AvatarClothingRules.md). |
| `CustomLimit` | 1 | A layered clothing item that extends outside [AvatarClothingRules.LimitBounds](/docs/reference/engine/classes/AvatarClothingRules.md) isn't shown. |