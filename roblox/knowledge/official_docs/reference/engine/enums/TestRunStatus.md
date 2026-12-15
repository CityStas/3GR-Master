---
name: TestRunStatus
last_updated: 2026-12-14T17:57:55Z
type: enum
summary: "The outcome of a run started by TestService:RunTestsAsync()."
---

# TestRunStatus

The outcome of a run started by [TestService:RunTestsAsync()](/docs/reference/engine/classes/TestService.md).

**Type:** enum

## Description

The outcome of a whole test run, as reported by [TestRunResult.Status](/docs/reference/engine/classes/TestRunResult.md).
To decide whether a run passed, compare against [TestRunStatus.Pass](/docs/reference/engine/enums/TestRunStatus.md).
More items may be added later.

## Items

| Name | Value | Description |
|------|-------|-------------|
| `Pass` | 0 | At least one test passed, and no test failed or timed out. |
| `Fail` | 1 | At least one test failed or timed out. |
| `NoTests` | 2 | No registered test matched the run's filter, so nothing ran. |
| `Skipped` | 3 | Tests were selected, but every one was skipped. |
