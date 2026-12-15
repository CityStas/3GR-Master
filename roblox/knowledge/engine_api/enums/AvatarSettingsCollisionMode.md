---
name: AvatarSettingsCollisionMode
last_updated: 2026-12-14T17:57:54Z
type: enum
summary: "Whether a character collides through its body parts, through inner boxes, or through a single box collider."
---

# AvatarSettingsCollisionMode

Whether a character collides through its body parts, through inner boxes, or
through a single box collider.

**Type:** enum

## Description

Used by [AvatarCollisionRules.CollisionMode](/docs/reference/engine/classes/AvatarCollisionRules.md) to determine a character's
collision geometry. Which body parts collide in each [HumanoidStateType](/docs/reference/engine/enums/HumanoidStateType.md)
is still decided by the [Humanoid](/docs/reference/engine/classes/Humanoid.md).

## Items

| Name | Value | Description |
|------|-------|-------------|
| `Default` | 0 | Each body part collides with its own geometry. This is the default value for [AvatarCollisionRules.CollisionMode](/docs/reference/engine/classes/AvatarCollisionRules.md). |
| `SingleCollider` | 1 | One invisible box, sized by [AvatarCollisionRules.SingleColliderSize](/docs/reference/engine/classes/AvatarCollisionRules.md) and welded to the `HumanoidRootPart`, collides for the whole character. Every other part in the character stops colliding. |
| `Legacy` | 2 | Each body part's collision geometry is replaced with a box inside the part. |