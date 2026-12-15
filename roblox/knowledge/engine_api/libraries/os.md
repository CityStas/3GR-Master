---
name: os
last_updated: 2026-12-14T17:57:55Z
type: library
summary: "This library provides functions related to time and date."
---

# os

This library provides functions related to time and date.

**Type:** library

## Description

This library currently serves the purpose of providing information about the
system time under the UTC format. It has been heavily sandboxed from the
standard Lua [os](/docs/reference/engine/globals/os.md) library and does not allow you to perform any
system-altering operations.

## Functions

### os.clock

**Signature:** `os.clock(): double`

Returns elapsed time in seconds since an arbitrary baseline with
sub-microsecond precision. This function is useful for comparing durations
between two events that occur on the same computer, and is the best option
for benchmarking.

Unlike with functions such as [os.time()](/docs/reference/engine/globals/os.md) or
[DateTime.now()](/docs/reference/engine/datatypes/DateTime.md), adjustments to the system clock (such as by the
user or [NTP](https://en.wikipedia.org/wiki/Network_Time_Protocol)) do not
cause time to jump forwards or backwards.

**Returns:** `double` — The elapsed time in seconds since an arbitrary point, with
sub-microsecond precision.

**Os Clock**

Demonstrates the `os.clock` function, which measures elapsed time for
benchmarking.

```lua
local startTime = os.clock()

local a, b = 0, 1
for _ = 1, 5000000 do
	a, b = b, a
end

local deltaTime = os.clock() - startTime
print(deltaTime >= 0) --> true
print("Elapsed time: " .. deltaTime) --> Elapsed time: 0.044425600033719 (actual number may vary)
```

### os.date

**Signature:** `os.date(formatString: string, time: int): Dictionary`

Formats the given `formatString` with date/time information based on the
given time, or if not provided, the value returned by [os.time()](/docs/reference/engine/globals/os.md).

This function should be avoided in new work. Instead, use the
[DateTime](/docs/reference/engine/datatypes/DateTime.md) API, which supports localized formatting.

The following specifiers (based on the C function strftime) are supported:

| Specifier | Meaning | Example<sup>†</sup> |
| --- | --- | --- |
| `%a` | Abbreviated weekday name * | Mon |
| `%A` | Full weekday name * | Monday |
| `%b` | Abbreviated month name * | Feb |
| `%B` | Full month name * | February |
| `%c` | Date and time * | Mon Feb 12 14:14:35 2024 |
| `%d` | Day of the month | 12 |
| `%H` | Hour, using 24-hour clock | 14 |
| `%I` | Hour, using 12-hour clock | 02 |
| `%j` | Day of year | 043 |
| `%m` | Month | 02 |
| `%M` | Minute | 14 |
| `%p` | Either "AM" or "PM" | PM |
| `%S` | Second | 35 |
| `%U` | Week number (first Sunday as the first day of week one) | 06 |
| `%w` | Weekday | 1 |
| `%W` | Week number (first Monday as the first day of week one) | 07 |
| `%x` | Date * | 02/12/24 |
| `%X` | Time * | 14:14:35 |
| `%y` | Two-digit year | 24 |
| `%Y` | Full year | 2024 |
| `%z` | ISO 8601 offset from UTC in timezone (1 minute = 1, 1 hour = 100) | -0800 |
| `%Z` | Timezone name or abbreviation * | PST |
| `%%` | The % character | % |

\* This value can vary depending on the current locale.

&dagger; The example provided is for February 12th, 2024 (Monday) at
2:14:35 PM (14:14:35), run using locale "en-us" in Pacific Standard Time
(PST).

If the provided `formatString` is exactly `"*t"` (local time) or `"!*t"`
(UTC time), this function instead returns a dictionary containing the
following components, which are normally available in the specifiers
above.

| Field | Type | Description |
| --- | --- | --- |
| year | int | An integer that describes the current year of the Current Era (ex. 2017) |
| month | int | An integer between 1 and 12 (starting from January) that describes the current month. |
| wday | int | An integer between 1 and 7 (starting from Sunday) that describes the current week day. |
| yday | int | An integer between 1 and 366 describing how many days we are into the year.
There can be 366 days if it is a leap year. |
| day | int | An integer between 1 and 31 describing the current day of the month. |
| hour | int | An integer between 0 and 23 describing the current hour of the day. |
| min | int | An integer between 0 and 59 describing the current minute of the hour. |
| sec | int | An integer between 0 and 60 describing the current second of the minute.
(60 because the function is described to indicate leap seconds, but in practice it probably doesn't). |
| isdst | bool | A boolean describing if daylight savings time is currently active. |

**Parameters:**

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `formatString` | `string` |  | A format string using the specifiers below, or `"*t"` or `"!*t"` to get a dictionary of date and time components. |
| `time` | `int` |  | The time value to format. Defaults to the current time. |

**Returns:** `Dictionary` — A dictionary containing date and time components when the format
string is `"*t"` or `"!*t"`.

**Os Date**

Demonstrates the `os.date` function, formatting a timestamp with specifiers
and as a table.

```lua
-- 1707747275 is Monday, February 12th, 2024 at 14:14:35 UTC.
local timestamp = 1707747275

print(os.date("!%Y-%m-%d %H:%M:%S", timestamp)) --> 2024-02-12 14:14:35
print(os.date("!%A, %B %d", timestamp)) --> Monday, February 12

-- "!*t" returns the UTC components as a dictionary.
local parts = os.date("!*t", timestamp)
print(parts.year, parts.month, parts.day) --> 2024	2	12
print(parts.hour, parts.min, parts.sec) --> 14	14	35
print(parts.wday, parts.yday) --> 2	43

-- The hour runs from 0 to 23 and the second is the second of the minute
local midnight = os.date("!*t", 0)
print(midnight.hour, midnight.min, midnight.sec) --> 0	0	0
local lastSecond = os.date("!*t", 86399)
print(lastSecond.hour, lastSecond.min, lastSecond.sec) --> 23	59	59

-- Without a time, os.date formats the current time
print(type(os.date("!%Y"))) --> string
```

### os.difftime

**Signature:** `os.difftime(t2: int, t1: int): int`

Returns the number of seconds from `t1` to `t2`. The difference is
computed assuming that `t1` and `t2` are correctly casted to the
[time_t](http://en.cppreference.com/w/cpp/chrono/c/time_t) format.

**Parameters:**

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `t2` | `int` |  | The later time value, as returned by [os.time()](/docs/reference/engine/globals/os.md). |
| `t1` | `int` |  | The earlier time value, as returned by [os.time()](/docs/reference/engine/globals/os.md). |

**Returns:** `int` — The number of seconds from `t1` to `t2` (computed as `t2 - t1`).

**Os Difftime**

Demonstrates the `os.difftime` function, which returns the seconds between two
times.

```lua
local start = os.time({year = 2024, month = 2, day = 12, hour = 14, min = 0, sec = 0})
local finish = os.time({year = 2024, month = 2, day = 12, hour = 14, min = 1, sec = 30})

print(os.difftime(finish, start)) --> 90
print(os.difftime(start, finish)) --> -90
```

### os.time

**Signature:** `os.time(time?: table): int`

Returns how many seconds have passed since the Unix epoch (1 January 1970,
00:00:00), under current UTC time. If provided a table formatted similarly
to that returned by [os.date()](/docs/reference/engine/globals/os.md), it returns the number of seconds
from the Unix epoch to that time instead.

Note that the returned time uses the device's local clock. Most operating
systems automatically sync their local time against online time servers,
so this should be within a few hundred milliseconds. However, users can
easily disable sync behavior and set the system time to anything they
want; for synchronized time between client and server, use
[Workspace:GetServerTimeNow()](/docs/reference/engine/classes/Workspace.md) instead.

This function should be avoided in new work. Instead, use the
[DateTime](/docs/reference/engine/datatypes/DateTime.md) API, which supports localized formatting.

When you need to precisely measure the time elapsed between two points in
time, like when testing performance, use [os.clock()](/docs/reference/engine/globals/os.md) instead.

**Parameters:**

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `time` | `table` | `UTC time` | A dictionary table describing a specific time, similar to that returned by [os.date()](/docs/reference/engine/globals/os.md). If not provided, uses the current UTC time. |

**Returns:** `int` — The number of seconds since the Unix epoch (1 January 1970, 00:00:00
UTC).

**Os Time**

Demonstrates the `os.time` function, which returns Unix time for now or for a
given date table.

```lua
-- Current time in seconds since the Unix epoch.
local now = os.time()
print(now > 1700000000) --> true

-- A table in the shape returned by os.date gives the time for that date (UTC).
local stamp = os.time({year = 2024, month = 2, day = 12, hour = 14, min = 14, sec = 35})
print(stamp) --> 1707747275

-- Round trip through os.date.
print(os.date("!*t", stamp).day) --> 12
```