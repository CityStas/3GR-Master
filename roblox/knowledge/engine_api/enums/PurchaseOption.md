---
name: PurchaseOption
last_updated: 2026-12-14T17:57:55Z
type: enum
summary: "Specifies the type of purchase option in a bulk purchase prompt."
---

# PurchaseOption

Specifies the type of purchase option in a bulk purchase prompt.

**Type:** enum

## Description

The [PurchaseOption](/docs/reference/engine/enums/PurchaseOption.md) enum specifies the type of purchase option when
building the `PurchaseOptions` array for
[MarketplaceService:PromptBulkPurchase()](/docs/reference/engine/classes/MarketplaceService.md).

Use `Permanent` for standard full-price purchase. `TimedOption` is deprecated.
Only one entry is allowed in `PurchaseOptions`; providing more than one throws
an error.

## Items

| Name | Value | Description |
|------|-------|-------------|
| `TimedOption` | 1 | A timed ownership option. The `Value` field specified the duration in seconds. |
| `Permanent` | 2 | A permanent ownership purchase option. |