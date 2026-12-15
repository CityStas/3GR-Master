---
name: ImageCombineType
last_updated: 2026-12-14T17:57:55Z
type: enum
summary: "Enum for determining how two images are combined together."
---

# ImageCombineType

Enum for determining how two images are combined together.

**Type:** enum

## Description

Enum for determining how two images are combined together.

In all combine operations, **source** refers to the new pixels being drawn and
**destination** refers to the existing pixels in the image being drawn onto.

The following graphic shows the resulting image of each combine operation on a
sample pair of source and destination images.

![A checkerboard destination image and a rainbow gradient source image, followed by the result of drawing the source onto the destination with each ImageCombineType.](../../../assets/engine-api/enums/ImageCombineType/Combine-Types-All.png)

## Items

| Name | Value | Description |
|------|-------|-------------|
| `BlendSourceOver` | 1 | Blends pixels from the source with pixels from the destination using source over alpha blending. |
| `Overwrite` | 2 | Overwrites all pixels in the destination image with pixels from the source image. |
| `Add` | 3 | Adds pixels from the source and pixels from the destination together. Source RGB values are scaled by the source alpha, while source alpha is added directly to destination alpha. |
| `Multiply` | 4 | Multiplies pixels from the source and pixels from the destination together. RGBA values are multiplied as values between `0` and `1`. Values lower than `1` have a darkening effect on the image. |
| `AlphaBlend` | 5 | Blends pixels from the source with pixels from the destination based on the alpha of the source pixels. Unlike `BlendSourceOver`, the destination color in `AlphaBlend` affects the resulting color of the image, regardless of the destination color's alpha. |
| `NormalMapBlend` | 6 | Blends pixels from the source with the destination using alpha blending, then renormalizes the resulting RGB values as a tangent-space normal vector. |
| `Subtract` | 7 | Subtracts pixels of the source from pixels of the destination. Source RGB values are scaled by the source alpha, while source alpha is subtracted directly from destination alpha. |
| `Darken` | 8 | Keeps the darker of the source and destination values for each channel, including alpha. The source alpha controls how strongly the result replaces the destination color. |
| `Lighten` | 9 | Keeps the lighter of the source and destination values for each channel, including alpha. The source alpha controls how strongly the result replaces the destination color. |
| `Screen` | 10 | Inverts the source and destination, multiplies them together, and inverts the result. This applies for each channel, including alpha. The source alpha controls how strongly the result replaces the destination color. |
| `Overlay` | 11 | Multiplies or screens each channel, including alpha, depending on the destination. Where the destination is darker than 50% gray, it is darkened as with `Multiply`. Where it is lighter, it is lightened as with `Screen`. The source alpha controls how strongly the result replaces the destination color. |
| `SoftLight` | 12 | Darkens or lightens each channel, including alpha, depending on the source. Where the source is darker than 50% gray, the destination is darkened. Where it is lighter, the destination is lightened. The source alpha controls how strongly the result replaces the destination color. |
| `HardLight` | 13 | Multiplies or screens each channel, including alpha, depending on the source. Where the source is darker than 50% gray, the destination is darkened as with `Multiply`. Where it is lighter, the destination is lightened as with `Screen`. The source alpha controls how strongly the result replaces the destination color. |
| `Difference` | 14 | Subtracts the darker of the source and destination values from the lighter one for each channel, including alpha. The source alpha controls how strongly the result replaces the destination color. |