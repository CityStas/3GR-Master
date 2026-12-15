---
name: AvatarSettingsTouchAndQueryDetectionMode
last_updated: 2026-12-14T17:57:54Z
type: enum
summary: "Whether a character's parts or its single collider detect touches and spatial queries."
---

# AvatarSettingsTouchAndQueryDetectionMode

Whether a character's parts or its single collider detect touches and spatial
queries.

**Type:** enum

## Description

Used by [AvatarCollisionRules.TouchAndQueryDetectionMode](/docs/reference/engine/classes/AvatarCollisionRules.md) to determine
which parts of a character have [BasePart.CanTouch](/docs/reference/engine/classes/BasePart.md) and
[BasePart.CanQuery](/docs/reference/engine/classes/BasePart.md) enabled. Only takes effect when
[AvatarCollisionRules.CollisionMode](/docs/reference/engine/classes/AvatarCollisionRules.md) is
[AvatarSettingsCollisionMode.SingleCollider](/docs/reference/engine/enums/AvatarSettingsCollisionMode.md).

## Items

| Name | Value | Description |
|------|-------|-------------|
| `UseParts` | 0 | The character's parts detect touches and spatial queries, and the single collider doesn't. This is the default value for [AvatarCollisionRules.TouchAndQueryDetectionMode](/docs/reference/engine/classes/AvatarCollisionRules.md). |
| `UseCollider` | 1 | Only the single collider detects touches and spatial queries. |
| `UseHitbox` | 2 | Has no effect yet. Behaves the same as [AvatarSettingsTouchAndQueryDetectionMode.UseParts](/docs/reference/engine/enums/AvatarSettingsTouchAndQueryDetectionMode.md). |
