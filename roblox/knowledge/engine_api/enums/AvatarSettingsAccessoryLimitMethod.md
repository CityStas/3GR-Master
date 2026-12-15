---
name: AvatarSettingsAccessoryLimitMethod
last_updated: 2026-12-14T17:57:54Z
type: enum
summary: "What happens to a rigid accessory that extends outside AvatarAccessoryRules.LimitBounds."
---

# AvatarSettingsAccessoryLimitMethod

What happens to a rigid accessory that extends outside
[AvatarAccessoryRules.LimitBounds](/docs/reference/engine/classes/AvatarAccessoryRules.md).

**Type:** enum

## Description

Used by [AvatarAccessoryRules.LimitMethod](/docs/reference/engine/classes/AvatarAccessoryRules.md) to determine what happens to
a rigid accessory that extends outside
[AvatarAccessoryRules.LimitBounds](/docs/reference/engine/classes/AvatarAccessoryRules.md). Only takes effect when
[AvatarAccessoryRules.AccessoryMode](/docs/reference/engine/classes/AvatarAccessoryRules.md) is
[AvatarSettingsAccessoryMode.CustomLimit](/docs/reference/engine/enums/AvatarSettingsAccessoryMode.md).

## Items

| Name | Value | Description |
|------|-------|-------------|
| `Scale` | 0 | The accessory is shrunk toward its attachment point until it fits. It's destroyed instead if its attachment point is outside the bounds, or if fitting would shrink it below 5% of its original size or below 0.01 studs on any axis. |
| `Remove` | 1 | The accessory is destroyed. This is the default value for [AvatarAccessoryRules.LimitMethod](/docs/reference/engine/classes/AvatarAccessoryRules.md). |
| `PreviewScale` | 2 | For internal use only. Not intended for creator use. |
| `PreviewRemove` | 3 | For internal use only. Not intended for creator use. |