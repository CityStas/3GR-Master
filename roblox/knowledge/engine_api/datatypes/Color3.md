---
name: Color3
last_updated: 2026-12-14T17:57:54Z
type: datatype
summary: "A color value comprised of red, green, and blue components."
---

# Color3

A color value comprised of red, green, and blue components.

**Type:** datatype

## Description

The [Color3](/docs/reference/engine/datatypes/Color3.md) data type describes a color using red, green, and blue
components in the range of 0 to 1. Unlike the [BrickColor](/docs/reference/engine/datatypes/BrickColor.md) data type
which describes named colors, [Color3](/docs/reference/engine/datatypes/Color3.md) is used for precise coloring
of objects on screen through properties like [BasePart.Color](/docs/reference/engine/classes/BasePart.md) and
[GuiObject.BackgroundColor3](/docs/reference/engine/classes/GuiObject.md).

## Constructors

### Color3.new

**Signature:** `Color3.new(red?: number, green?: number, blue?: number)`

Returns a [Color3](/docs/reference/engine/datatypes/Color3.md) with the given red, green, and blue values.
The parameters should be within the range of 0 to 1.

**Parameters:**

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `red` | `number` | `0` | The red component of the color, from 0 to 1. |
| `green` | `number` | `0` | The green component of the color, from 0 to 1. |
| `blue` | `number` | `0` | The blue component of the color, from 0 to 1. |

**Color3.new()**

Shows how to create a [Color3](/docs/reference/engine/datatypes/Color3.md) from red, green and blue components
between 0 and 1.

```lua
local orange = Color3.new(1, 0.5, 0)
print(orange) --> 1, 0.5, 0

-- Omitted components default to 0.
print(Color3.new(1)) --> 1, 0, 0
```

### Color3.fromRGB

**Signature:** `Color3.fromRGB(red?: number, green?: number, blue?: number)`

Creates a [Color3](/docs/reference/engine/datatypes/Color3.md) with the given red, green, and blue
components. Unlike most other [Color3](/docs/reference/engine/datatypes/Color3.md) functions, the parameters
for this function should be within the range of 0 to 255.

**Parameters:**

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `red` | `number` | `0` | The red component of the color, from 0 to 255. |
| `green` | `number` | `0` | The green component of the color, from 0 to 255. |
| `blue` | `number` | `0` | The blue component of the color, from 0 to 255. |

**Color3.fromRGB()**

Shows how to create a [Color3](/docs/reference/engine/datatypes/Color3.md) from red, green and blue components
between 0 and 255.

```lua
print(Color3.fromRGB(255, 128, 0)) --> 1, 0.501961, 0
print(Color3.fromRGB(0, 0, 255)) --> 0, 0, 1
```

### Color3.fromHSV

**Signature:** `Color3.fromHSV(hue: number, saturation: number, value: number)`

Creates a [Color3](/docs/reference/engine/datatypes/Color3.md) with the given hue, saturation, and value. The
parameters should be within the range of 0 to 1.

**Parameters:**

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `hue` | `number` |  | The hue of the color, from 0 to 1. |
| `saturation` | `number` |  | The saturation of the color, from 0 to 1. |
| `value` | `number` |  | The value (brightness) of the color, from 0 to 1. |

**Color3.fromHSV()**

Shows how to create a [Color3](/docs/reference/engine/datatypes/Color3.md) from a hue, a saturation and a value,
each between 0 and 1.

```lua
-- A hue of 0 is red, a third of the way around is green and two thirds is blue.
print(Color3.fromHSV(0, 1, 1)) --> 1, 0, 0
print(Color3.fromHSV(1 / 3, 1, 1)) --> 0, 1, 0

-- Lower the saturation to wash the color out, or the value to darken it.
print(Color3.fromHSV(0, 0, 1)) --> 1, 1, 1
print(Color3.fromHSV(0, 1, 0.5)) --> 0.5, 0, 0

-- A hue of 1 wraps around to red again.
print(Color3.fromHSV(1, 1, 1)) --> 1, 0, 0
```

### Color3.fromHex

**Signature:** `Color3.fromHex(hex: string)`

Returns a new [Color3](/docs/reference/engine/datatypes/Color3.md) from a six- or three-character hexadecimal
format, case insensitive. A preceding hashtag (`#`) is ignored, if
present. This function interprets the given string as a typical web hex
color in the format `RRGGBB` or `RGB` (shorthand for `RRGGBB`). For
example, `#FFAA00` produces an orange color and is the same as `#FA0`.

**Parameters:**

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `hex` | `string` |  | A three- or six-character hexadecimal color string, optionally prefixed with `#`. |

**Color3.fromHex()**

Shows how to create a [Color3](/docs/reference/engine/datatypes/Color3.md) from a hex string, with or without a
leading # and with three or six characters.

```lua
print(Color3.fromHex("#FF8000")) --> 1, 0.501961, 0
print(Color3.fromHex("FF8000")) --> 1, 0.501961, 0
print(Color3.fromHex("0f0")) --> 0, 1, 0
print(Color3.fromHex("#FFF")) --> 1, 1, 1
print(Color3.fromHex("ec008c") == Color3.fromRGB(236, 0, 140)) --> true
```

## Properties

### Color3.R

**Type:** `number`

The red value of the color.

**Color3.R**

Shows how to read the red component of a [Color3](/docs/reference/engine/datatypes/Color3.md), which is between 0
and 1.

```lua
local orange = Color3.new(1, 0.5, 0)
print(orange.R) --> 1

-- Multiply by 255 to get the usual 0 to 255 value.
print(math.round(orange.R * 255)) --> 255
```

### Color3.G

**Type:** `number`

The green value of the color.

**Color3.G**

Shows how to read the green component of a [Color3](/docs/reference/engine/datatypes/Color3.md), which is between
0 and 1.

```lua
local orange = Color3.new(1, 0.5, 0)
print(orange.G) --> 0.5

-- Multiply by 255 to get the usual 0 to 255 value.
print(math.round(orange.G * 255)) --> 128
```

### Color3.B

**Type:** `number`

The blue value of the color.

**Color3.B**

Shows how to read the blue component of a [Color3](/docs/reference/engine/datatypes/Color3.md), which is between
0 and 1.

```lua
local orange = Color3.new(1, 0.5, 0)
print(orange.B) --> 0

-- Multiply by 255 to get the usual 0 to 255 value.
print(math.round(orange.B * 255)) --> 0
```

### Color3.r

**Type:** `number`

The red value of the color.

### Color3.g

**Type:** `number`

The green value of the color.

### Color3.b

**Type:** `number`

The blue value of the color.

## Methods

### Color3:Lerp

**Signature:** `Color3:Lerp(color: Color3, alpha: number): Color3`

Returns a [Color3](/docs/reference/engine/datatypes/Color3.md) interpolated between two colors. The `alpha`
value should be within the range of 0 to 1.

**Parameters:**

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `color` | `Color3` |  | The color to interpolate toward. |
| `alpha` | `number` |  | An interpolation value between 0 and 1, where 0 returns this color and 1 returns the target color. |

**Returns:** `Color3` — A Color3 interpolated between this color and the target color at the
given alpha.

**Color3:Lerp()**

Shows how to use [Color3:Lerp()](/docs/reference/engine/datatypes/Color3.md) to get the colors between two
colors, and to fade a part's color from red to blue over two seconds.

```lua
-- Lerp returns the color a fraction of the way from one color to the other.
local white = Color3.new(1, 1, 1)
local black = Color3.new(0, 0, 0)
print(white:Lerp(black, 0.1)) --> 0.9, 0.9, 0.9
print(white:Lerp(black, 0.5)) --> 0.5, 0.5, 0.5
print(white:Lerp(black, 0.85)) --> 0.15, 0.15, 0.15

-- Calling it over time fades a part from one color to another.
local Workspace = game:GetService("Workspace")

local part = Instance.new("Part")
part.Anchored = true
part.Parent = Workspace

local startColor = Color3.new(1, 0, 0)
local endColor = Color3.new(0, 0, 1)
local steps = 20

for step = 0, steps do
	part.Color = startColor:Lerp(endColor, step / steps)
	task.wait(0.1)
end

print(part.Color) --> 0, 0, 1
```

### Color3:ToHSV

**Signature:** `Color3:ToHSV(): number, number, number`

Returns the hue, saturation, and value of a [Color3](/docs/reference/engine/datatypes/Color3.md). This
function is the inverse operation of the [Color3.fromHSV()](/docs/reference/engine/datatypes/Color3.md)
constructor.

**Returns:** `number`, `number`, `number` — The hue of the color, in the range of 0 to 1. The saturation of the color, in the range of 0 to 1. The value (brightness) of the color, in the range of 0 to 1.

**Color3:ToHSV()**

Shows how to use [Color3:ToHSV()](/docs/reference/engine/datatypes/Color3.md) to make a darker shade of a color
while keeping its hue and saturation, and what hue it returns for pure green
and pure red.

```lua
local orange = Color3.fromRGB(255, 128, 0)

local hue, saturation, value = orange:ToHSV()
local darkOrange = Color3.fromHSV(hue, saturation, value * 0.5)

print(darkOrange:ToHex()) --> 804000

-- Hue runs from 0 to 1 around the color wheel. Pure green is a third of the way round.
local greenH, greenS, greenV = Color3.fromRGB(0, 255, 0):ToHSV()
print(string.format("%.2f %.2f %.2f", greenH, greenS, greenV)) --> 0.33 1.00 1.00

-- Pure red comes back with a hue of 1, the same place on the wheel as 0.
local redH, redS, redV = Color3.fromRGB(255, 0, 0):ToHSV()
print(redH, redS, redV) --> 1 1 1
```

### Color3:ToHex

**Signature:** `Color3:ToHex(): string`

Converts the color to a six-character hexadecimal string representing the
color in the format `RRGGBB`. It is not prefixed with an octothorpe (`#`).

The returned string can be provided to [Color3.fromHex()](/docs/reference/engine/datatypes/Color3.md) to
produce the original color.

**Returns:** `string` — A six-character hexadecimal string representing the color in RRGGBB
format, without a `#` prefix.

**Color3:ToHex()**

Shows how to use [Color3:ToHex()](/docs/reference/engine/datatypes/Color3.md) to store a color as a string and
restore it with [Color3.fromHex()](/docs/reference/engine/datatypes/Color3.md).

```lua
local teal = Color3.fromRGB(0, 128, 128)

-- Hex strings are compact and easy to save, for example in a data store.
local saved = teal:ToHex()
print(saved) --> 008080

local restored = Color3.fromHex(saved)
print(restored == teal) --> true

-- The string has six lowercase characters and no leading #.
print(Color3.fromRGB(255, 0, 0):ToHex()) --> ff0000
print(Color3.fromRGB(236, 0, 140):ToHex()) --> ec008c
```

### Color3:GetLuminance

**Signature:** `Color3:GetLuminance(): number`

Returns the
[relative luminance](https://www.w3.org/TR/WCAG21/#dfn-relative-luminance)
of the color, following the WCAG 2.1 definition. The color's components
are treated as gamma-encoded sRGB and are clamped to the range of 0 to 1
before the calculation, so out-of-range (HDR) values behave like their
clamped equivalents.

**Returns:** `number` — The relative luminance of the color, in the range of 0 to 1.

**Color3:GetLuminance()**

Shows how to use [Color3:GetLuminance()](/docs/reference/engine/datatypes/Color3.md) to compute the WCAG relative
luminance of a color.

```lua
local red = Color3.fromRGB(255, 0, 0)
print(string.format("%.4f", red:GetLuminance())) --> 0.2126

local white = Color3.new(1, 1, 1)
print(white:GetLuminance()) --> 1

local black = Color3.new(0, 0, 0)
print(black:GetLuminance()) --> 0
```

### Color3:GetContrastRatio

**Signature:** `Color3:GetContrastRatio(other: Color3): number`

Returns the
[WCAG contrast ratio](https://www.w3.org/TR/WCAG21/#dfn-contrast-ratio)
between this color and `other`, based on their
[Color3:GetLuminance()](/docs/reference/engine/datatypes/Color3.md) values. A ratio of `1` means the colors
are indistinguishable from each other, and a ratio of `21` is the maximum
possible contrast (pure black against pure white). This function is
symmetric: `colorA:GetContrastRatio(colorB)` always equals
`colorB:GetContrastRatio(colorA)`.

**Parameters:**

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `other` | `Color3` |  | The color to compare against. |

**Returns:** `number` — The contrast ratio between the two colors, in the range of 1 to 21.

**Color3:GetContrastRatio()**

Shows how to use [Color3:GetContrastRatio()](/docs/reference/engine/datatypes/Color3.md) to measure the WCAG
contrast between two colors.

```lua
local black = Color3.new(0, 0, 0)
local white = Color3.new(1, 1, 1)

-- The ratio is the same whichever color comes first. Black on white is the maximum, 21.
print(string.format("%.1f", black:GetContrastRatio(white))) --> 21.0
print(string.format("%.1f", white:GetContrastRatio(black))) --> 21.0
```

### Color3:GetContrastingColor

**Signature:** `Color3:GetContrastingColor(...: Color3): Color3`

Compares this color against each of the given candidate colors using
[Color3:GetContrastRatio()](/docs/reference/engine/datatypes/Color3.md) and returns whichever candidate has
the highest contrast. If two or more candidates tie, the earliest one is
returned.

Called with no arguments, this is equivalent to calling it with pure black
(`Color3.new(0, 0, 0)`) followed by pure white (`Color3.new(1, 1, 1)`), so
a tie between them resolves to black.

**Parameters:**

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `...` | `Color3` |  | The candidate colors to compare against this color. Defaults to pure black and pure white when no candidates are given. |

**Returns:** `Color3` — The candidate with the highest [Color3:GetContrastRatio()](/docs/reference/engine/datatypes/Color3.md)
against this color.

**Color3:GetContrastingColor()**

Shows how to use [Color3:GetContrastingColor()](/docs/reference/engine/datatypes/Color3.md) to pick a readable
foreground color for a dynamic background.

```lua
local background = Color3.fromRGB(255, 165, 0)

local label = Instance.new("TextLabel")
label.BackgroundColor3 = background
label.TextColor3 = background:GetContrastingColor() -- defaults to black or white
print(label.TextColor3) --> 0, 0, 0

-- A dark background gets white text.
print(Color3.fromRGB(0, 0, 139):GetContrastingColor()) --> 1, 1, 1

-- Custom candidates can be supplied instead of the black/white default.
local offBlack = Color3.fromRGB(20, 20, 20)
local offWhite = Color3.fromRGB(240, 240, 240)
label.TextColor3 = background:GetContrastingColor(offBlack, offWhite)
print(label.TextColor3) --> 0.0784314, 0.0784314, 0.0784314
```

### Color3:lerp

**Signature:** `Color3:lerp(color: Color3, alpha: number): Color3`

Returns a [Color3](/docs/reference/engine/datatypes/Color3.md) interpolated between two colors.

**Parameters:**

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `color` | `Color3` |  | The color to interpolate toward. |
| `alpha` | `number` |  | An interpolation value between 0 and 1, where 0 returns this color and 1 returns the target color. |

**Returns:** `Color3` — A Color3 interpolated between this color and the target color at the
given alpha.

## Functions

### Color3.toHSV

**Signature:** `Color3.toHSV(color: Color3): number, number, number`

Returns the hue, saturation, and value of a [Color3](/docs/reference/engine/datatypes/Color3.md). This
function is the inverse operation of the [Color3.fromHSV()](/docs/reference/engine/datatypes/Color3.md)
constructor.

**Parameters:**

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `color` | `Color3` |  | The Color3 to convert to HSV. |

**Returns:** `number`, `number`, `number` — The hue of the color, in the range of 0 to 1. The saturation of the color, in the range of 0 to 1. The value (brightness) of the color, in the range of 0 to 1.