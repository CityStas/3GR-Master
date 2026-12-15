---
name: AvatarSettingsBuildMode
last_updated: 2026-12-14T17:57:54Z
type: enum
summary: "Whether a character's body scales are clamped into the `CustomBuild` ranges of AvatarBodyRules."
---

# AvatarSettingsBuildMode

Whether a character's body scales are clamped into the `CustomBuild` ranges of
[AvatarBodyRules](/docs/reference/engine/classes/AvatarBodyRules.md).

**Type:** enum

## Description

Used by [AvatarBodyRules.BuildMode](/docs/reference/engine/classes/AvatarBodyRules.md) to determine whether a character's
body scales are clamped into the ranges set by
[AvatarBodyRules.CustomBuildHeight](/docs/reference/engine/classes/AvatarBodyRules.md),
[AvatarBodyRules.CustomBuildWidth](/docs/reference/engine/classes/AvatarBodyRules.md),
[AvatarBodyRules.CustomBuildHead](/docs/reference/engine/classes/AvatarBodyRules.md),
[AvatarBodyRules.CustomBuildBodyType](/docs/reference/engine/classes/AvatarBodyRules.md), and
[AvatarBodyRules.CustomBuildProportions](/docs/reference/engine/classes/AvatarBodyRules.md).

## Items

| Name | Value | Description |
|------|-------|-------------|
| `PlayerChoice` | 0 | Body scales are left as the player chose them. This is the default value for [AvatarBodyRules.BuildMode](/docs/reference/engine/classes/AvatarBodyRules.md). |
| `CustomBuild` | 1 | Each body scale is clamped into its `CustomBuild` range. |