---
name: AnimationNodeBlendMode
last_updated: 2026-12-14T17:57:54Z
type: enum
summary: "Specifies the blend operation a node uses to layer one pose over another."
---

# AnimationNodeBlendMode

Specifies the blend operation a node uses to layer one pose over another.

**Type:** enum

## Description

Used by the [AnimationNodeType.OneShotNode](/docs/reference/engine/enums/AnimationNodeType.md) to choose the blend operation
applied to its one-shot input as it layers over the base input, and by each
layer input of a [AnimationNodeType.CompositeNode](/docs/reference/engine/enums/AnimationNodeType.md) to choose how that
layer combines with the pose accumulated so far. Mirrors the behavior of the
[AnimationNodeType.OverNode](/docs/reference/engine/enums/AnimationNodeType.md), [AnimationNodeType.AddNode](/docs/reference/engine/enums/AnimationNodeType.md), and
[AnimationNodeType.SubtractNode](/docs/reference/engine/enums/AnimationNodeType.md) nodes.

## Items

| Name | Value | Description |
|------|-------|-------------|
| `Over` | 0 | Composites the layer pose on top of the accumulated pose, replacing it by the current blend weight. |
| `Add` | 1 | Adds the layer pose to the accumulated pose as an additive layer scaled by the current blend weight. |
| `Subtract` | 2 | Subtracts the layer pose from the accumulated pose scaled by the current blend weight. |