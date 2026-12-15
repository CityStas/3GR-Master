---
name: Vector3
last_updated: 2026-12-14T17:57:54Z
type: datatype
summary: "Represents a 3D value with a direction and magnitude."
---

# Vector3

Represents a 3D value with a direction and magnitude.

**Type:** datatype

## Description

The [Vector3](/docs/reference/engine/datatypes/Vector3.md) data type represents a vector in 3D space, typically
used as a point in 3D space or the dimensions of a rectangular prism.
[Vector3](/docs/reference/engine/datatypes/Vector3.md) supports basic component-based arithmetic operations (sum,
difference, product, and quotient) and these operations can be applied on the
left or right hand side to either another [Vector3](/docs/reference/engine/datatypes/Vector3.md) or a number. It
also features methods for common vector operations, such as
[Cross()](/docs/reference/engine/datatypes/Vector3.md) and [Dot()](/docs/reference/engine/datatypes/Vector3.md).

Alternatively to [Vector3](/docs/reference/engine/datatypes/Vector3.md), consider using the methods and properties
of the [vector](/docs/reference/engine/globals/vector.md) library.

Some example usages of [Vector3](/docs/reference/engine/datatypes/Vector3.md) are the
[Position](/docs/reference/engine/classes/BasePart.md), [Rotation](/docs/reference/engine/classes/BasePart.md), and
[Size](/docs/reference/engine/classes/BasePart.md) of parts.

[Vector3](/docs/reference/engine/datatypes/Vector3.md) is also commonly used when constructing more complex 3D
data types such as [CFrame](/docs/reference/engine/datatypes/CFrame.md). Many of these data types' methods will
use a [Vector3](/docs/reference/engine/datatypes/Vector3.md) within their parameters, such as
[CFrame:PointToObjectSpace()](/docs/reference/engine/datatypes/CFrame.md).

## Constants

| Name | Type | Description |
|------|------|-------------|
| `Vector3.zero` | `Vector3` | A [Vector3](/docs/reference/engine/datatypes/Vector3.md) with a magnitude of `0`. |
| `Vector3.one` | `Vector3` | A [Vector3](/docs/reference/engine/datatypes/Vector3.md) with a value of `1` on every axis. |
| `Vector3.xAxis` | `Vector3` | A [Vector3](/docs/reference/engine/datatypes/Vector3.md) with a value of `1` on the **X** axis. |
| `Vector3.yAxis` | `Vector3` | A [Vector3](/docs/reference/engine/datatypes/Vector3.md) with a value of `1` on the **Y** axis. |
| `Vector3.zAxis` | `Vector3` | A [Vector3](/docs/reference/engine/datatypes/Vector3.md) with a value of `1` on the **Z** axis. |

## Constructors

### Vector3.new

**Signature:** `Vector3.new(x?: number, y?: number, z?: number)`

Returns a new [Vector3](/docs/reference/engine/datatypes/Vector3.md) using the given `x`, `y`, and `z`
components.

**Parameters:**

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `x` | `number` | `0` | The x-axis component of the vector. |
| `y` | `number` | `0` | The y-axis component of the vector. |
| `z` | `number` | `0` | The z-axis component of the vector. |

**Vector3.new()**

Shows how to create a [Vector3](/docs/reference/engine/datatypes/Vector3.md) from its x, y and z components.

```lua
local position = Vector3.new(1, 2, 3)
print(position) --> 1, 2, 3

-- Omitted components default to 0.
print(Vector3.new()) --> 0, 0, 0
print(Vector3.new(5)) --> 5, 0, 0
```

### Vector3.FromNormalId

**Signature:** `Vector3.FromNormalId(normal: NormalId)`

Returns a unit [Vector3](/docs/reference/engine/datatypes/Vector3.md) pointing in the direction of the given
[NormalId](/docs/reference/engine/enums/NormalId.md). For example, [NormalId.Top](/docs/reference/engine/enums/NormalId.md) returns `(0, 1, 0)` and
[NormalId.Front](/docs/reference/engine/enums/NormalId.md) returns `(0, 0, -1)`.

**Parameters:**

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `normal` | `NormalId` |  | The [NormalId](/docs/reference/engine/enums/NormalId.md) specifying the face direction to convert into a unit vector. |

**Vector3.FromNormalId()**

Shows how to turn a face of a part, an [NormalId](/docs/reference/engine/enums/NormalId.md), into the unit
[Vector3](/docs/reference/engine/datatypes/Vector3.md) that points out of it.

```lua
print(Vector3.FromNormalId(Enum.NormalId.Top)) --> 0, 1, 0
print(Vector3.FromNormalId(Enum.NormalId.Bottom)) --> 0, -1, 0
print(Vector3.FromNormalId(Enum.NormalId.Right)) --> 1, 0, 0
print(Vector3.FromNormalId(Enum.NormalId.Left)) --> -1, 0, 0
print(Vector3.FromNormalId(Enum.NormalId.Front)) --> 0, 0, -1
```

### Vector3.FromAxis

**Signature:** `Vector3.FromAxis(axis: Axis)`

Returns a unit [Vector3](/docs/reference/engine/datatypes/Vector3.md) for the given [Axis](/docs/reference/engine/enums/Axis.md). The mapping
is [Axis.X](/docs/reference/engine/enums/Axis.md) to `(1, 0, 0)`, [Axis.Y](/docs/reference/engine/enums/Axis.md) to `(0, 1, 0)`, and
[Axis.Z](/docs/reference/engine/enums/Axis.md) to `(0, 0, 1)`.

**Parameters:**

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `axis` | `Axis` |  | The [Axis](/docs/reference/engine/enums/Axis.md) specifying which coordinate axis to convert into a unit vector. |

**Vector3.FromAxis()**

Shows how to turn an [Axis](/docs/reference/engine/enums/Axis.md) into a unit [Vector3](/docs/reference/engine/datatypes/Vector3.md). An axis has
no direction, so the result always points the positive way.

```lua
print(Vector3.FromAxis(Enum.Axis.X)) --> 1, 0, 0
print(Vector3.FromAxis(Enum.Axis.Y)) --> 0, 1, 0
print(Vector3.FromAxis(Enum.Axis.Z)) --> 0, 0, 1
```

### Vector3.fromNormalId

**Signature:** `Vector3.fromNormalId(normal: NormalId)`

Returns a unit [Vector3](/docs/reference/engine/datatypes/Vector3.md) pointing in the direction of the given
[NormalId](/docs/reference/engine/enums/NormalId.md).

**Parameters:**

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `normal` | `NormalId` |  | The [NormalId](/docs/reference/engine/enums/NormalId.md) specifying the face direction to convert into a unit vector. |

### Vector3.fromAxis

**Signature:** `Vector3.fromAxis(axis: Axis)`

Returns a unit [Vector3](/docs/reference/engine/datatypes/Vector3.md) for the given [Axis](/docs/reference/engine/enums/Axis.md).

**Parameters:**

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `axis` | `Axis` |  | The [Axis](/docs/reference/engine/enums/Axis.md) specifying which coordinate axis to convert into a unit vector. |

## Properties

### Vector3.X

**Type:** `number`

The **X** coordinate of the [Vector3](/docs/reference/engine/datatypes/Vector3.md). In world space, this axis
corresponds to the left-right (east-west) direction.

**Vector3.X**

Shows how to read the X component of a [Vector3](/docs/reference/engine/datatypes/Vector3.md), which cannot be
changed in place.

```lua
local position = Vector3.new(3, 4, 5)
print(position.X) --> 3

-- A vector cannot be changed in place, so build a new one to change X.
print(Vector3.new(position.X + 1, position.Y, position.Z)) --> 4, 4, 5
```

### Vector3.Y

**Type:** `number`

The **Y** coordinate of the [Vector3](/docs/reference/engine/datatypes/Vector3.md). In world space, this axis
corresponds to the up-down (vertical) direction.

**Vector3.Y**

Shows how to read the Y component of a [Vector3](/docs/reference/engine/datatypes/Vector3.md), which cannot be
changed in place.

```lua
local position = Vector3.new(3, 4, 5)
print(position.Y) --> 4

-- A vector cannot be changed in place, so build a new one to change Y.
print(Vector3.new(position.X, position.Y + 1, position.Z)) --> 3, 5, 5
```

### Vector3.Z

**Type:** `number`

The **Z** coordinate of the [Vector3](/docs/reference/engine/datatypes/Vector3.md). In world space, this axis
corresponds to the north-south (forward-back) direction.

**Vector3.Z**

Shows how to read the Z component of a [Vector3](/docs/reference/engine/datatypes/Vector3.md), which cannot be
changed in place.

```lua
local position = Vector3.new(3, 4, 5)
print(position.Z) --> 5

-- A vector cannot be changed in place, so build a new one to change Z.
print(Vector3.new(position.X, position.Y, position.Z + 1)) --> 3, 4, 6
```

### Vector3.Magnitude

**Type:** `number`

The length (magnitude) of the [Vector3](/docs/reference/engine/datatypes/Vector3.md), computed as
`math.sqrt(X^2 + Y^2 + Z^2)`. This is useful for comparing distances or
determining how far a point is from the origin.

**Vector3.Magnitude**

Shows how to measure the length of a [Vector3](/docs/reference/engine/datatypes/Vector3.md) and the distance
between two points.

```lua
print(Vector3.new(2, 3, 6).Magnitude) --> 7
print(Vector3.zero.Magnitude) --> 0

-- The magnitude of the difference between two points is the distance between them.
local from = Vector3.new(1, 2, 3)
local to = Vector3.new(1, 2, 13)
print((to - from).Magnitude) --> 10
```

### Vector3.Unit

**Type:** `Vector3`

A normalized copy of the [Vector3](/docs/reference/engine/datatypes/Vector3.md) — one that has the same
direction as the original but a magnitude of `1`. This is useful when you
need only the direction of a vector without its length, for example to get
a movement direction regardless of speed.

If the vector has a magnitude of `0` (i.e. all components are zero), the
resulting `Unit` vector will have `NaN` components. Check
[Magnitude](/docs/reference/engine/datatypes/Vector3.md) before using `Unit` when the vector
may be zero-length.

**Vector3.Unit**

Shows how to get a direction of length 1 from a [Vector3](/docs/reference/engine/datatypes/Vector3.md) and use it
to walk a set distance.

```lua
local offset = Vector3.new(0, 0, 10)
print(offset.Unit) --> 0, 0, 1
print(offset.Unit.Magnitude) --> 1

-- Walk 2.5 studs from the start toward the goal.
local start = Vector3.new(1, 2, 3)
print(start + offset.Unit * 2.5) --> 1, 2, 5.5
```

### Vector3.x

**Type:** `number`

The x-coordinate of the [Vector3](/docs/reference/engine/datatypes/Vector3.md). This property is read-only.

### Vector3.y

**Type:** `number`

The y-coordinate of the [Vector3](/docs/reference/engine/datatypes/Vector3.md). This property is read-only.

### Vector3.z

**Type:** `number`

The z-coordinate of the [Vector3](/docs/reference/engine/datatypes/Vector3.md). This property is read-only.

### Vector3.magnitude

**Type:** `number`

The length of the [Vector3](/docs/reference/engine/datatypes/Vector3.md). This property is read-only.

### Vector3.unit

**Type:** `Vector3`

A normalized copy of the [Vector3](/docs/reference/engine/datatypes/Vector3.md). This property is read-only.

## Methods

### Vector3:Abs

**Signature:** `Vector3:Abs(): Vector3`

Returns a new vector from the absolute values of the original's
components. For example, a vector of `(-2, 4, -6)` returns a vector of
`(2, 4, 6)`.

**Returns:** `Vector3` — A [Vector3](/docs/reference/engine/datatypes/Vector3.md) whose components are the absolute values of the
original's components.

**Vector3:Abs()**

Shows how to take the absolute value of each component of a
[Vector3](/docs/reference/engine/datatypes/Vector3.md).

```lua
local v = Vector3.new(-1.5, 2.25, 0)
print(v:Abs()) --> 1.5, 2.25, 0
```

### Vector3:Ceil

**Signature:** `Vector3:Ceil(): Vector3`

Returns a new vector from the ceiling of the original's components. For
example, a vector of `(-2.6, 5.1, 8.8)` returns a vector of `(-2, 6, 9)`.

**Returns:** `Vector3` — A [Vector3](/docs/reference/engine/datatypes/Vector3.md) whose components are the ceiling (rounded up) of
the original's components.

**Vector3:Ceil()**

Shows how to round each component of a [Vector3](/docs/reference/engine/datatypes/Vector3.md) up to the next whole
number.

```lua
local v = Vector3.new(-1.5, 2.25, 0)
print(v:Ceil()) --> -1, 3, 0
```

### Vector3:Floor

**Signature:** `Vector3:Floor(): Vector3`

Returns a new vector from the floor of the original's components. For
example, a vector of `(-2.6, 5.1, 8.8)` returns a vector of `(-3, 5, 8)`.

**Returns:** `Vector3` — A [Vector3](/docs/reference/engine/datatypes/Vector3.md) whose components are the floor (rounded down) of
the original's components.

**Vector3:Floor()**

Shows how to round each component of a [Vector3](/docs/reference/engine/datatypes/Vector3.md) down to the previous
whole number.

```lua
local v = Vector3.new(-1.5, 2.25, 0)
print(v:Floor()) --> -2, 2, 0
```

### Vector3:Sign

**Signature:** `Vector3:Sign(): Vector3`

Returns a new vector from the sign (-1, 0, or 1) of the original's
components. For example, a vector of `(-2.6, 5.1, 0)` returns a vector of
`(-1, 1, 0)`.

**Returns:** `Vector3` — A [Vector3](/docs/reference/engine/datatypes/Vector3.md) whose components are the sign (-1, 0, or 1) of
the original's components.

**Vector3:Sign()**

Shows how to get the sign of each component of a [Vector3](/docs/reference/engine/datatypes/Vector3.md) as -1, 0
or 1.

```lua
print(Vector3.new(-1.5, 2.25, 0):Sign()) --> -1, 1, 0
print(Vector3.new(0, -3, 8):Sign()) --> 0, -1, 1
```

### Vector3:Cross

**Signature:** `Vector3:Cross(other: Vector3): Vector3`

Returns the cross product of this vector and `other`. The resulting vector
is perpendicular to both input vectors and has a magnitude equal to the
area of the parallelogram they span. The direction follows the right-hand
rule: if you curl the fingers of your right hand from `self` toward
`other`, your thumb points in the direction of the result.

The cross product is commonly used to find normals to surfaces, determine
the axis of rotation between two directions, and test whether two vectors
are parallel (cross product of parallel vectors is the zero vector).

**Parameters:**

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `other` | `Vector3` |  | The other [Vector3](/docs/reference/engine/datatypes/Vector3.md) to compute the cross product with. |

**Returns:** `Vector3` — A [Vector3](/docs/reference/engine/datatypes/Vector3.md) perpendicular to both input vectors with
magnitude equal to the area of the parallelogram they span.

**Vector3:Cross()**

Shows how the cross product of two [Vector3](/docs/reference/engine/datatypes/Vector3.md) values is perpendicular
to both, following the right-hand rule.

```lua
local x = Vector3.xAxis
local y = Vector3.yAxis

print(x:Cross(y)) --> 0, 0, 1
print(y:Cross(x)) --> 0, 0, -1

-- The cross product is the zero vector when the vectors are parallel.
print(x:Cross(Vector3.new(2, 0, 0))) --> 0, 0, 0
```

### Vector3:Angle

**Signature:** `Vector3:Angle(other: Vector3, axis?: Vector3): number`

Returns the angle in radians between this vector and `other`. The input
vectors do not need to be unit vectors. Without an `axis` argument, the
returned angle is always in the range `[0, math.pi]` (unsigned).

If you provide an `axis` [Vector3](/docs/reference/engine/datatypes/Vector3.md), the returned angle is signed:
positive when the rotation from `self` to `other` follows the right-hand
rule around `axis`, and negative otherwise. The signed result is in the
range `[-math.pi, math.pi]`. The `axis` is used only to determine the
sign; the plane of rotation is still defined by `self` and `other`.

**Parameters:**

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `other` | `Vector3` |  | The [Vector3](/docs/reference/engine/datatypes/Vector3.md) to measure the angle to. |
| `axis` | `Vector3` | `nil` | An optional [Vector3](/docs/reference/engine/datatypes/Vector3.md) used to determine the sign of the angle via the right-hand rule. |

**Returns:** `number` — The angle in radians between the two vectors; unsigned `[0, pi]`
without an axis, or signed `[-pi, pi]` when an axis is provided.

**Vector3:Angle()**

Shows how to get the angle in radians between two [Vector3](/docs/reference/engine/datatypes/Vector3.md) values,
and how to give an axis to get a signed angle.

```lua
local x = Vector3.xAxis
local y = Vector3.yAxis

print(math.round(math.deg(x:Angle(y)))) --> 90

-- With an axis, the angle is signed by the right-hand rule around that axis.
print(math.round(math.deg(x:Angle(y, Vector3.zAxis)))) --> 90
print(math.round(math.deg(y:Angle(x, Vector3.zAxis)))) --> -90
```

### Vector3:Dot

**Signature:** `Vector3:Dot(other: Vector3): number`

Returns the scalar dot product of this vector and `other`, computed as
`self.X * other.X + self.Y * other.Y + self.Z * other.Z`.

The dot product is useful for determining the relationship between two
directions: it equals the product of their magnitudes multiplied by the
cosine of the angle between them. For unit vectors, a result of `1` means
they point in the same direction, `0` means they are perpendicular, and
`-1` means they point in opposite directions.

**Parameters:**

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `other` | `Vector3` |  | The [Vector3](/docs/reference/engine/datatypes/Vector3.md) to compute the dot product with. |

**Returns:** `number` — The scalar dot product of the two vectors.

**Vector3:Dot()**

Shows how the dot product of two [Vector3](/docs/reference/engine/datatypes/Vector3.md) values is positive, zero
or negative depending on how much they point the same way.

```lua
local x = Vector3.xAxis

print(x:Dot(Vector3.new(2, 0, 0))) --> 2
print(x:Dot(Vector3.yAxis)) --> 0
print(x:Dot(Vector3.new(-3, 0, 0))) --> -3

-- Dotted with a unit vector, it gives how far a vector reaches along that direction.
print(Vector3.new(3, 4, 5):Dot(Vector3.xAxis)) --> 3

print(Vector3.new(1, 2, 3):Dot(Vector3.new(4, 5, 6))) --> 32
```

### Vector3:FuzzyEq

**Signature:** `Vector3:FuzzyEq(other: Vector3, epsilon?: number): bool`

Returns `true` if the two vectors are approximately equal within the
tolerance defined by `epsilon`. The comparison is performed per-component
using a hybrid epsilon that scales relative to the magnitude of each
component, making it suitable for both small and large values. The default
`epsilon` of `0.00001` (1e-5) works well for most cases.

**Parameters:**

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `other` | `Vector3` |  | The [Vector3](/docs/reference/engine/datatypes/Vector3.md) to compare against. |
| `epsilon` | `number` | `0.00001 aka 1e-5` | The tolerance threshold for the comparison, scaled relative to the component magnitudes. |

**Returns:** `bool` — `true` if the two vectors are approximately equal within the given
tolerance, `false` otherwise.

**Vector3:FuzzyEq()**

Shows how to compare two [Vector3](/docs/reference/engine/datatypes/Vector3.md) values with a tolerance instead of
an exact match.

```lua
local measured = Vector3.new(1.001, 2, 3)
print(measured == Vector3.new(1, 2, 3)) --> false

print(measured:FuzzyEq(Vector3.new(1, 2, 3), 0.01)) --> true
print(measured:FuzzyEq(Vector3.new(1, 2, 3), 0.0001)) --> false

-- Without a tolerance it uses 1e-5.
print(Vector3.new(1.000001, 2, 3):FuzzyEq(Vector3.new(1, 2, 3))) --> true
print(Vector3.new(1.000001, 2, 3):FuzzyEq(Vector3.new(1, 2, 3), 1e-8)) --> false
```

### Vector3:Lerp

**Signature:** `Vector3:Lerp(goal: Vector3, alpha: number): Vector3`

Returns a [Vector3](/docs/reference/engine/datatypes/Vector3.md) linearly interpolated between this
[Vector3](/docs/reference/engine/datatypes/Vector3.md) and the given `goal` [Vector3](/docs/reference/engine/datatypes/Vector3.md) by the fraction
`alpha`. Note that `alpha` is **not** limited to the range `[0, 1]`.

**Parameters:**

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `goal` | `Vector3` |  | The target [Vector3](/docs/reference/engine/datatypes/Vector3.md) to interpolate toward. |
| `alpha` | `number` |  | The interpolation fraction, typically between 0 (returns self) and 1 (returns goal), but not clamped. |

**Returns:** `Vector3` — A [Vector3](/docs/reference/engine/datatypes/Vector3.md) at the interpolated position between self and
goal.

**Vector3:Lerp()**

Shows how to blend between two [Vector3](/docs/reference/engine/datatypes/Vector3.md) values, and that an alpha
outside 0 to 1 extrapolates.

```lua
local start = Vector3.new(0, 0, 0)
local goal = Vector3.new(10, 20, 30)

print(start:Lerp(goal, 0)) --> 0, 0, 0
print(start:Lerp(goal, 0.5)) --> 5, 10, 15
print(start:Lerp(goal, 1)) --> 10, 20, 30

-- Alpha is not clamped.
print(start:Lerp(goal, 2)) --> 20, 40, 60
```

### Vector3:Max

**Signature:** `Vector3:Max(others...: Tuple<Vector3>): Vector3`

Returns a [Vector3](/docs/reference/engine/datatypes/Vector3.md) with each component as the highest among the
respective components of the provided [Vector3](/docs/reference/engine/datatypes/Vector3.md) objects.

**Parameters:**

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `others...` | `Tuple<Vector3>` |  | One or more [Vector3](/docs/reference/engine/datatypes/Vector3.md) objects to compare against. |

**Returns:** `Vector3` — A vector whose each component is the highest value found among this
vector and all provided vectors.

**Vector3:Max()**

Shows how to take the larger value of each component from two or more
[Vector3](/docs/reference/engine/datatypes/Vector3.md) values.

```lua
local a = Vector3.new(-1.5, 2.25, 0)
local b = Vector3.new(0, 5, -1)
print(a:Max(b)) --> 0, 5, 0
print(a:Max(b, Vector3.new(3, 0, 0))) --> 3, 5, 0
```

### Vector3:Min

**Signature:** `Vector3:Min(others...: Tuple<Vector3>): Vector3`

Returns a [Vector3](/docs/reference/engine/datatypes/Vector3.md) with each component as the lowest among the
respective components of the provided [Vector3](/docs/reference/engine/datatypes/Vector3.md) objects.

**Parameters:**

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `others...` | `Tuple<Vector3>` |  | One or more [Vector3](/docs/reference/engine/datatypes/Vector3.md) objects to compare against. |

**Returns:** `Vector3` — A vector whose each component is the lowest value found among this
vector and all provided vectors.

**Vector3:Min()**

Shows how to take the smaller value of each component from two or more
[Vector3](/docs/reference/engine/datatypes/Vector3.md) values.

```lua
local a = Vector3.new(-1.5, 2.25, 0)
local b = Vector3.new(0, 5, -1)
print(a:Min(b)) --> -1.5, 2.25, -1
print(a:Min(b, Vector3.new(-3, 0, 0))) --> -3, 0, -1
```

### Vector3:lerp

**Signature:** `Vector3:lerp(goal: Vector3, alpha: number): Vector3`

Returns a [Vector3](/docs/reference/engine/datatypes/Vector3.md) linearly interpolated between this
[Vector3](/docs/reference/engine/datatypes/Vector3.md) and the given goal by the given alpha.

**Parameters:**

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `goal` | `Vector3` |  | The target [Vector3](/docs/reference/engine/datatypes/Vector3.md) to interpolate toward. |
| `alpha` | `number` |  | The interpolation fraction, typically between 0 (returns self) and 1 (returns goal), but not clamped. |

**Returns:** `Vector3` — A [Vector3](/docs/reference/engine/datatypes/Vector3.md) at the interpolated position between self and
goal.

### Vector3:isClose

**Signature:** `Vector3:isClose(other: Vector3, epsilon?: number): bool`

Returns `true` if the two vectors are within `epsilon` of each other.

**Parameters:**

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `other` | `Vector3` |  | The [Vector3](/docs/reference/engine/datatypes/Vector3.md) to compare against. |
| `epsilon` | `number` | `0.00001 aka 1e-5` | The tolerance threshold for the comparison, scaled relative to the component magnitudes. |

**Returns:** `bool` — `true` if the two vectors are approximately equal within the given
tolerance, `false` otherwise.

## Functions

### Vector3.max

**Signature:** `Vector3.max(...: Tuple<Vector3>): Vector3`

Returns a [Vector3](/docs/reference/engine/datatypes/Vector3.md) with each component as the highest among the
respective components of the provided [Vector3](/docs/reference/engine/datatypes/Vector3.md) objects.

**Parameters:**

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `...` | `Tuple<Vector3>` |  | One or more [Vector3](/docs/reference/engine/datatypes/Vector3.md) objects to compare. |

**Returns:** `Vector3` — A vector whose each component is the highest value found among all
provided vectors.

### Vector3.min

**Signature:** `Vector3.min(...: Tuple<Vector3>): Vector3`

Returns a [Vector3](/docs/reference/engine/datatypes/Vector3.md) with each component as the lowest among the
respective components of the provided [Vector3](/docs/reference/engine/datatypes/Vector3.md) objects.

**Parameters:**

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `...` | `Tuple<Vector3>` |  | One or more [Vector3](/docs/reference/engine/datatypes/Vector3.md) objects to compare. |

**Returns:** `Vector3` — A vector whose each component is the lowest value found among all
provided vectors.

## Math Operations

| Operation | Type A | Type B | Returns | Description |
|-----------|--------|--------|---------|-------------|
| `+` | `Vector3` | `Vector3` | `Vector3` | Produces a [Vector3](/docs/reference/engine/datatypes/Vector3.md) by adding each component of the first vector to the corresponding component of the second. |
| `-` | `Vector3` | `Vector3` | `Vector3` | Produces a [Vector3](/docs/reference/engine/datatypes/Vector3.md) by subtracting each component of the second vector from the corresponding component of the first. |
| `*` | `Vector3` | `Vector3` | `Vector3` | Produces a [Vector3](/docs/reference/engine/datatypes/Vector3.md) by multiplying each component of the first vector by the corresponding component of the second. |
| `/` | `Vector3` | `Vector3` | `Vector3` | Produces a [Vector3](/docs/reference/engine/datatypes/Vector3.md) by dividing each component of the first vector by the corresponding component of the second. |
| `//` | `Vector3` | `Vector3` | `Vector3` | Produces a [Vector3](/docs/reference/engine/datatypes/Vector3.md) by **floor dividing** each component of the first vector by the corresponding component of the second. |
| `*` | `Vector3` | `number` | `Vector3` | Produces a [Vector3](/docs/reference/engine/datatypes/Vector3.md) by multiplying each component of the provided vector by the number. |
| `/` | `Vector3` | `number` | `Vector3` | Produces a [Vector3](/docs/reference/engine/datatypes/Vector3.md) by dividing each component of the provided vector by the number. |
| `//` | `Vector3` | `number` | `Vector3` | Produces a [Vector3](/docs/reference/engine/datatypes/Vector3.md) by **floor dividing** each component of the provided vector by the number. |