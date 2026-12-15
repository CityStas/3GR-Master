---
name: ParticleEmitter2DEmissionMode
last_updated: 2026-12-14T17:57:55Z
type: enum
summary: "Determines the region of a ParticleEmitter2D object's parent GuiObject that particles emit from."
---

# ParticleEmitter2DEmissionMode

Determines the region of a [ParticleEmitter2D](/docs/reference/engine/classes/ParticleEmitter2D.md) object's parent
[GuiObject](/docs/reference/engine/classes/GuiObject.md) that particles emit from.

**Type:** enum

## Description

The `ParticleEmitter2DEmissionMode` enum determines the region of a
[ParticleEmitter2D](/docs/reference/engine/classes/ParticleEmitter2D.md) object's parent [GuiObject](/docs/reference/engine/classes/GuiObject.md) that particles
emit from, set through [EmissionMode](/docs/reference/engine/classes/ParticleEmitter2D.md).

## Items

| Name | Value | Description |
|------|-------|-------------|
| `Point` | 0 | Particles emit from a single point at the center of the parent [GuiObject](/docs/reference/engine/classes/GuiObject.md), or from an ellipse around it if [EmissionSpread](/docs/reference/engine/classes/ParticleEmitter2D.md) is increased. |
| `BoundingBox` | 1 | Particles emit from anywhere within the bounds of the parent [GuiObject](/docs/reference/engine/classes/GuiObject.md). |
