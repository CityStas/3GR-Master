---
name: task
last_updated: 2026-12-14T17:57:55Z
type: library
summary: "Allows for functions and threads to be coordinated with the engine's scheduler."
---

# task

Allows for functions and threads to be coordinated with the engine's
scheduler.

**Type:** library

## Description

The **task** library allows for functions and threads to be scheduled with the
engine's scheduler.

The functions available in this library generally support functions and
threads. In most cases using a function is sufficient, but for more advanced
cases it's recommended you familiarize yourself with the [coroutine](/docs/reference/engine/globals/coroutine.md)
library.

## Functions

### task.spawn

**Signature:** `task.spawn(functionOrThread: function | thread, ...: Variant): thread`

Accepts a function or a thread (as returned by
[coroutine.create()](/docs/reference/engine/globals/coroutine.md)) and calls/resumes it immediately through the
engine's scheduler. Arguments after the first are sent to the
function/thread.

If the calling script is currently running in a serial execution phase,
then the spawned function or thread is resumed in the current serial
execution phase. If the calling script is currently running in a parallel
execution phase, then the spawned function or thread is resumed in the
current parallel execution phase. For more information, see
[Parallel Luau](/docs/en-us/scripting/multithreading.md).

**Parameters:**

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `functionOrThread` | `function | thread` |  | A function or a thread returned by [coroutine.create()](/docs/reference/engine/globals/coroutine.md). |
| `...` | `Variant` |  | Arguments to send to the function or thread. |

**Returns:** `thread` — The scheduled thread.

**Task Spawn**

Demonstrates the `task.spawn` function, which runs a function or thread
immediately.

```lua
local function greet(name, punctuation)
	print("Hello, " .. name .. punctuation)
end

print("before") --> before
task.spawn(greet, "Roblox", "!") --> Hello, Roblox!
print("after") --> after

-- A suspended coroutine can be resumed with arguments too.
local worker = coroutine.create(function(label)
	print("worker started with", label)
end)
task.spawn(worker, "job 1") --> worker started with job 1
print(coroutine.status(worker)) --> dead
```

### task.defer

**Signature:** `task.defer(functionOrThread: function | thread, ...: Variant): thread`

Accepts a function or a thread (as returned by
[coroutine.create()](/docs/reference/engine/globals/coroutine.md)) and defers it until the end of the current
resume point within the current frame.

This function should be used when a similar behavior to
[task.spawn()](/docs/reference/engine/globals/task.md) is desirable, but the thread does not need to run
immediately.

If the calling script is currently running in a serial execution phase,
then the deferred function or thread is resumed in a serial execution
phase. If the calling script is currently running in a parallel execution
phase, then the deferred function or thread is resumed in a parallel
execution phase. For more information, see
[Parallel Luau](/docs/en-us/scripting/multithreading.md).

**Parameters:**

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `functionOrThread` | `function | thread` |  | A function or a thread returned by coroutine.create. |
| `...` | `Variant` |  | Arguments to send to the function or thread. |

**Returns:** `thread` — The scheduled thread.

**Task Defer**

Demonstrates the `task.defer` function, which runs a function at the end of
the current resumption cycle.

```lua
print("one") --> one

task.defer(function(message)
	print(message) --> deferred
end, "deferred")

task.spawn(function()
	print("two") --> two
end)

print("three") --> three
-- The deferred function runs after the current code has finished, so it prints last.
```

### task.delay

**Signature:** `task.delay(duration: number, functionOrThread: function | thread, ...: Variant): thread`

Accepts a function or a thread (as returned by
[coroutine.create()](/docs/reference/engine/globals/coroutine.md)) and schedules it to be called/resumed on the
next [Heartbeat](/docs/reference/engine/classes/RunService.md) after the given amount of time
in seconds has elapsed. Arguments after the second are sent to the
function/thread.

This function differs from the deprecated global `delay()` function in
that **no throttling occurs**: on the very same
[Heartbeat](/docs/reference/engine/classes/RunService.md) step in which enough time has
passed, the function is guaranteed to be called/resumed. Providing a
duration of zero (`0`) will guarantee that the function is called on the
very next [Heartbeat](/docs/reference/engine/classes/RunService.md).

You can calculate the actual time passed by calling [os.clock()](/docs/reference/engine/globals/os.md)
upon scheduling and in the scheduled function.

If the calling script is currently running in a serial execution phase,
then the delayed function or thread is resumed in a serial execution
phase. If the calling script is currently running in a parallel execution
phase, then the delayed function or thread is resumed in a parallel
execution phase. For more information, see
[Parallel Luau](/docs/en-us/scripting/multithreading.md).

**Parameters:**

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `duration` | `number` |  | The minimum number of seconds that must pass before the function/thread is called/resumed. |
| `functionOrThread` | `function | thread` |  | A function or a thread returned by [coroutine.create()](/docs/reference/engine/globals/coroutine.md) to be called/resumed after the duration elapses. |
| `...` | `Variant` |  | Arguments to be passed to the function/thread when it is due to be called/resumed. |

**Returns:** `thread` — The scheduled thread.

**Task Delay**

Demonstrates the `task.delay` function, which runs a function after a duration
has passed.

```lua
local scheduledAt = os.clock()

task.delay(1, function(message)
	local elapsed = os.clock() - scheduledAt
	print(message, elapsed >= 1) --> Delayed hello	true
end, "Delayed hello")

print("scheduled") --> scheduled

-- The returned thread can be cancelled before it runs.
local cancelled = task.delay(2, function()
	print("never printed")
end)
task.cancel(cancelled)
```

### task.desynchronize

**Signature:** `task.desynchronize(): ()`

If the calling script is currently running in a serial execution phase,
`desynchronize()` suspends the script and the script will be resumed in
the next parallel execution phase. If the calling script is currently
running in a parallel execution phase, `desynchronize()` returns
immediately and has no effect.

Only scripts which are descendants of an [Actor](/docs/reference/engine/classes/Actor.md) may call this
method. If a script outside of an [Actor](/docs/reference/engine/classes/Actor.md) calls this method, an
error will be raised. [ModuleScripts](/docs/reference/engine/classes/ModuleScript.md) may also call
`desynchronize()` as long as the instantiation of the module calling it
was required by a script that is a descendant of an [Actor](/docs/reference/engine/classes/Actor.md).

For more information, see
[Parallel Luau](/docs/en-us/scripting/multithreading.md).

**Returns:** `()` — This function does not return a value. It yields the thread if
currently in a serial phase, or returns immediately if already in
parallel.

**Task Desynchronize**

Demonstrates the `task.desynchronize` function, which moves the running thread
to a parallel phase.

```lua
-- Inside a Script that is a descendant of an Actor, desynchronize() resumes the
-- thread in the next parallel phase, where heavy work can run alongside other Actors.
-- Outside of an Actor it raises an error, which pcall lets us observe.
local ok = pcall(task.desynchronize)
print(ok) --> false (when this script is not a descendant of an Actor)
```

### task.synchronize

**Signature:** `task.synchronize(): ()`

If the calling script is currently running in a parallel execution phase,
`synchronize()` suspends the script and the script will be resumed in the
next serial execution phase. If the calling script is currently running in
a serial execution phase, `synchronize()` returns immediately and has no
effect.

Only scripts which are descendants of an [Actor](/docs/reference/engine/classes/Actor.md) may call this
method. If a script outside of an [Actor](/docs/reference/engine/classes/Actor.md) calls this method, an
error will be raised. [ModuleScripts](/docs/reference/engine/classes/ModuleScript.md) may also call
`synchronize()` as long as the instantiation of the module calling it was
required by a script that is a descendant of an [Actor](/docs/reference/engine/classes/Actor.md).

For more information, see
[Parallel Luau](/docs/en-us/scripting/multithreading.md).

**Returns:** `()` — This function does not return a value. It yields the thread if
currently in a parallel phase, or returns immediately if already in
serial.

**Task Synchronize**

Demonstrates the `task.synchronize` function, which moves the running thread
back to a serial phase.

```lua
-- Inside a Script that is a descendant of an Actor, synchronize() resumes the
-- thread in the next serial phase, where it is safe to modify the data model.
-- Outside of an Actor it raises an error, which pcall lets us observe.
local ok = pcall(task.synchronize)
print(ok) --> false (when this script is not a descendant of an Actor)
```

### task.wait

**Signature:** `task.wait(duration?: number): number`

Yields the current thread until the given duration (in seconds) has
elapsed, then resumes the thread on the next
[Heartbeat](/docs/reference/engine/classes/RunService.md) step. The actual amount of time
elapsed is returned.

If no duration is given, it will default to zero (`0`). This means the
thread resumes on the very next step, which is equivalent in behavior to
[RunService.Heartbeat:Wait()](/docs/reference/engine/classes/RunService.md)

Unlike the deprecated global `wait()`, this function **does not throttle**
and guarantees the resumption of the thread on the first Heartbeat that
occurs when it is due. This function also only returns the elapsed time
and nothing else.

If the calling script is currently running in a serial execution phase,
then the script is resumed in a serial execution phase. If the calling
script is currently running in a parallel execution phase, then the script
is resumed in a parallel execution phase. For more information, see
[Parallel Luau](/docs/en-us/scripting/multithreading.md).

**Parameters:**

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `duration` | `number` | `0` | The amount of time in seconds that should elapse before the current thread is resumed. |

**Returns:** `number` — The actual elapsed time (in seconds) from when [task.wait()](/docs/reference/engine/globals/task.md)
was called to when the thread was resumed.

**Task Wait**

Demonstrates the `task.wait` function, which yields the current thread for a
duration.

```lua
local elapsed = task.wait(1)
print(elapsed >= 1) --> true

-- With no argument the thread resumes on the next Heartbeat.
local frameTime = task.wait()
print(frameTime < 1) --> true
```

### task.cancel

**Signature:** `task.cancel(thread: thread): ()`

Cancels a thread and closes it, preventing it from being resumed manually
or by the engine's scheduler.

This function can be used with other members of the **task** library that
return a thread to cancel them before they are resumed, such as the thread
returned by [task.delay()](/docs/reference/engine/globals/task.md).

Note that threads may be in a state where it is impossible to cancel them.
For example, the currently executing thread and threads that have resumed
another coroutine may not be cancelled. If this is the case, an error will
be generated. However, code should not rely on specific thread states or
conditions causing [task.cancel()](/docs/reference/engine/globals/task.md) to fail. It is possible that
future updates will eliminate these constraints and allow threads in these
states to be successfully cancelled.

**Parameters:**

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `thread` | `thread` |  | The thread that will be cancelled. |

**Returns:** `()` — This function does not return a value.

**Task Cancel**

Demonstrates the `task.cancel` function, which stops a scheduled thread before
it resumes.

```lua
local thread = task.delay(5, function()
	print("Hello world!") -- never printed
end)

task.cancel(thread)
print(coroutine.status(thread)) --> dead

-- Cancelling the currently running thread is not allowed and raises an error.
local ok = pcall(task.cancel, coroutine.running())
print(ok) --> false
```