---
name: TestCaseStatus
last_updated: 2026-12-14T17:57:55Z
type: enum
summary: "How a test ended in a run started by TestService:RunTestsAsync()."
---

# TestCaseStatus

How a test ended in a run started by [TestService:RunTestsAsync()](/docs/reference/engine/classes/TestService.md).

**Type:** enum

## Description

How a test ended, as reported by [TestResult.Status](/docs/reference/engine/classes/TestResult.md). More items may be
added later, so treat an item you don't recognize as "didn't pass".

## Items

| Name | Value | Description |
|------|-------|-------------|
| `Pass` | 0 | The test's callback returned and none of its checks failed. |
| `Fail` | 1 | A check in the test failed, or the test's callback threw an error. |
| `TimedOut` | 2 | The test ran past its [TestCase.TimeoutSec](/docs/reference/engine/classes/TestCase.md), or the place's script timeout stopped it. Counts as a failure. |
| `Skipped` | 3 | The test didn't produce a result, for example because it called [TestExecutionContext:Skip()](/docs/reference/engine/classes/TestExecutionContext.md). Doesn't count as a failure. |
| `Cancelled` | 4 | The run was cancelled before the test finished. Doesn't count as a failure. |
| `Unsupported` | 5 | The test needs something the current environment can't provide, so it didn't run. Doesn't count as a failure. |
