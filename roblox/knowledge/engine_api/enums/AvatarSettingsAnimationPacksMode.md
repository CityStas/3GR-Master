---
name: AvatarSettingsAnimationPacksMode
last_updated: 2026-12-14T17:57:54Z
type: enum
summary: "Whether characters play the player's own animation packs, the standard R15 animations, or R6-style animations."
---

# AvatarSettingsAnimationPacksMode

Whether characters play the player's own animation packs, the standard R15
animations, or R6-style animations.

**Type:** enum

## Description

Used by [AvatarAnimationRules.AnimationPacksMode](/docs/reference/engine/classes/AvatarAnimationRules.md) to determine which
animations a character's default `Animate` script plays. See that property for
how each mode is applied.

## Items

| Name | Value | Description |
|------|-------|-------------|
| `PlayerChoice` | 0 | Characters play the player's equipped animation packs. This is the default value for [AvatarAnimationRules.AnimationPacksMode](/docs/reference/engine/classes/AvatarAnimationRules.md). |
| `StandardR15` | 1 | Characters play the standard R15 animations. See [AvatarAnimationRules.AnimationPacksMode](/docs/reference/engine/classes/AvatarAnimationRules.md) for how this affects other characters in the experience. |
| `StandardR6` | 2 | The character plays classic R6-style animations, including emote and tool animations, on its R15 rig. |