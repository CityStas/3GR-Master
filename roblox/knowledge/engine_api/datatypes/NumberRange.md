---
name: NumberRange
last_updated: 2026-12-14T17:57:54Z
type: datatype
summary: "Represents a range of numbers."
---

# NumberRange

Represents a range of numbers.

**Type:** datatype

## Description

The [NumberRange](/docs/reference/engine/datatypes/NumberRange.md) represents a range of numbers.

`NumberRange` stores its [NumberRange.Min](/docs/reference/engine/datatypes/NumberRange.md) and
[NumberRange.Max](/docs/reference/engine/datatypes/NumberRange.md) values as 32-bit floating-point numbers. Very large
numbers or numbers requiring high decimal precision may lose accuracy.

## Constructors

### NumberRange.new

**Signature:** `NumberRange.new(value: number)`

Returns a new [NumberRange](/docs/reference/engine/datatypes/NumberRange.md) with the minimum and maximum set to
the `value`.

**Parameters:**

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `value` | `number` |  | The number that both the minimum and maximum of the range are set to. |

**NumberRange.new(value)**

Shows how [NumberRange.new()](/docs/reference/engine/datatypes/NumberRange.md) with one number sets both ends of the
range to it.

```lua
local fixed = NumberRange.new(5)
print(fixed) --> 5 5
print(fixed.Min == fixed.Max) --> true
```

### NumberRange.new

**Signature:** `NumberRange.new(minimum: number, maximum: number)`

Returns a new [NumberRange](/docs/reference/engine/datatypes/NumberRange.md) with the provided `minimum` and
`maximum`. The `minimum` must be less than or equal to `maximum`.

**Parameters:**

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `minimum` | `number` |  | The lower bound of the range. |
| `maximum` | `number` |  | The upper bound of the range. |

**NumberRange.new(minimum, maximum)**

Shows how to create a [NumberRange](/docs/reference/engine/datatypes/NumberRange.md) from a minimum and a maximum.

```lua
local lifetime = NumberRange.new(1, 3)
print(lifetime) --> 1 3
```

## Properties

### NumberRange.Min

**Type:** `number`

The minimum value of the [NumberRange](/docs/reference/engine/datatypes/NumberRange.md), always less than or equal
to the maximum.

**NumberRange.Min**

Shows how to read the lower end of a [NumberRange](/docs/reference/engine/datatypes/NumberRange.md).

```lua
local lifetime = NumberRange.new(1, 3)
print(lifetime.Min) --> 1
```

### NumberRange.Max

**Type:** `number`

The maximum value of the [NumberRange](/docs/reference/engine/datatypes/NumberRange.md), always greater than or
equal to the minimum.

**NumberRange.Max**

Shows how to read the upper end of a [NumberRange](/docs/reference/engine/datatypes/NumberRange.md) and pick a value
inside the range.

```lua
local lifetime = NumberRange.new(1, 3)
print(lifetime.Max) --> 3

-- A range stores no randomness, so pick a value with a Random object.
local pick = Random.new(42):NextNumber(lifetime.Min, lifetime.Max)
print(pick >= lifetime.Min and pick <= lifetime.Max) --> true
```