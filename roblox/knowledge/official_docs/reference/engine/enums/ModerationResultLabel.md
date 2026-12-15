---
name: ModerationResultLabel
last_updated: 2026-12-14T17:57:55Z
type: enum
summary: "Identifies the policy category a moderation violation falls under."
---

# ModerationResultLabel

Identifies the policy category a moderation violation falls under.

**Type:** enum

## Description

The `ModerationResultLabel` enum identifies why content was flagged by
moderation.

## Items

| Name | Value | Description |
|------|-------|-------------|
| `Profanity` | 9 | Profane content. |
| `HighSeverity` | 10 | High-severity harm. |
| `Bullying` | 11 | Bullying content. |
| `Discrimination` | 12 | Discriminatory content. |
| `Violence` | 13 | Violent content. |
| `RomanticOrSexual` | 14 | Romantic or sexual content. |
| `Other` | 100 | Any other policy violation. |
