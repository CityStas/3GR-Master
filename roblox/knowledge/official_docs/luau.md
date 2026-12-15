---
title: "Luau"
url: /docs/en-us/luau
last_updated: 2026-12-14T17:57:44Z
description: "Luau is the scripting language creators use in Roblox Studio."
---

# Luau

[Luau](https://luau.org) is the scripting language creators use in Roblox Studio. It is a fast, small, safe, gradually typed embeddable scripting language derived from [Lua 5.1](https://www.lua.org/manual/5.1/).

> **Success:** Contributing your Luau scripts for AI training can help enhance Luau-focused AI tools in Studio. For more information, see [Empower Luau creation](https://create.roblox.com/data-collection).
## Support in Studio

The **Script Editor** in Studio supports Luau with autocompletion, syntax highlighting, static linting, type checking, and script analysis. It also shows documentation and function signatures for members of the [Roblox Engine API](/docs/en-us/reference/engine.md).

## Types

Luau includes the following data types:

- [Nil](/docs/en-us/luau/nil.md) represents non-existence or nothingness. It's different from any other value or data type.
- [Booleans](/docs/en-us/luau/booleans.md), or `bool`, have a value of either `false` or `true`.
- [Numbers](/docs/en-us/luau/numbers.md), or `double`, represent double-precision (64-bit) floating-point numbers.
- [Strings](/docs/en-us/luau/strings.md) are sequences of characters, such as letters, numbers, and symbols.
- [Tables](/docs/en-us/luau/tables.md) are [arrays](/docs/en-us/luau/tables.md#arrays) or [dictionaries](/docs/en-us/luau/tables.md#dictionaries) of any value except `nil`.
- [Enums](/docs/en-us/luau/enums.md) are fixed lists of items.

Luau is dynamically typed by default. Variables, function parameters, and return values can be any data type. This helps you write code faster because you don't need to provide types for each piece of data. You can still declare explicit types for variables in Luau and enable [strict type checking](/docs/en-us/luau/type-checking.md) to make type issues obvious and easy to locate.

## Data structures

You can also implement the following data structures using primitive data types:

- [Stacks](/docs/en-us/luau/stacks.md) are Last-In-First-Out collections of items that you can implement using tables.
- [Queues](/docs/en-us/luau/queues.md) are First-In-First-Out collections of items that you can implement using tables.
- [Metatables](/docs/en-us/luau/metatables.md) are tables with advanced configurations that can achieve functionalities such as storing pairs of keys and values and calculating arithmetic operations.

## Features

In Luau, [variables](/docs/en-us/luau/variables.md) and [functions](/docs/en-us/luau/functions.md) can have global and local [scope](/docs/en-us/luau/scope.md) within a script. Luau has logical, relational, and compound assignment [operators](/docs/en-us/luau/operators.md). You can use [control structures](/docs/en-us/luau/control-structures.md) and [functions](/docs/en-us/luau/functions.md) to control when Luau executes code. Many operators and variable assignments perform [type coercion](/docs/en-us/luau/type-coercion.md) to change values to the types that Luau expects.
