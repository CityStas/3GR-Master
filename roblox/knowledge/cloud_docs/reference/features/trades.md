---
name: "Trades"
last_updated: 2026-12-14T17:58:11Z
type: feature
api_base_url: "https://apis.roblox.com"
endpoints: 0
legacy_endpoints: 16
auth: [api-key, oauth2, cookie]
description: "Manage item trades between users on the Roblox platform"
---

# Trades

Manage item trades between users on the Roblox platform. [Check trade eligibility](#trades_get_v2_users__userId__can_trade_with) between users, [retrieve trade details](#trades_get_v2_trades__tradeId_), and [list trades by status](#trades_get_v1_trades__tradeStatusType_) (pending, completed, declined, expired).

**Base URL:** `https://apis.roblox.com`

## Authentication

Each endpoint requires one of the following authentication methods:

- **API Key**: Pass your key in the `x-api-key` HTTP header. Create keys at [Creator Dashboard](https://create.roblox.com/dashboard/credentials).
- **OAuth 2.0**: Use Bearer token in the `Authorization` header. Authorization URL: `https://apis.roblox.com/oauth/v1/authorize`, Token URL: `https://apis.roblox.com/oauth/v1/token`
- **Cookie** *(not recommended)*: `.ROBLOSECURITY` cookie. Do not use in production.

```
# API Key example
curl -H "x-api-key: YOUR_API_KEY" https://apis.roblox.com/...

# OAuth 2.0 example
curl -H "Authorization: Bearer YOUR_ACCESS_TOKEN" https://apis.roblox.com/...
```

## Endpoint index

Every endpoint in this feature. Endpoints marked *(legacy page)* are deprecated, have a recommended replacement, are served from a legacy domain instead of the base URL, or accept only cookie authentication. They are documented on [Trades (legacy)](/docs/cloud/reference/features/trades-legacy.md).

- GET trades.roblox.com/v1/trades/{tradeId} — Gets detailed information about a trade. *(legacy page, use `GET https://trades.roblox.com/v2/trades/{tradeId}`)*
- POST trades.roblox.com/v1/trades/{tradeId}/accept — Accepts a trade. *(legacy page)*
- POST trades.roblox.com/v1/trades/{tradeId}/counter — Counters a trade. *(legacy page)*
- POST trades.roblox.com/v1/trades/{tradeId}/decline — Declines a trade. *(legacy page)*
- GET trades.roblox.com/v1/trades/{tradeStatusType} — Fetches a list of the authenticated user's trades. *(legacy page)*
- GET trades.roblox.com/v1/trades/{tradeStatusType}/count — Gets the total number of pending trades for the authenticated user. Inbound is the only accepted tradeStatusType. *(legacy page)*
- POST trades.roblox.com/v1/trades/expire-outdated — Deprecated. TradeSession are automatically set to expire while the inbound/outbound trades are fetched. Expires Outdated Inbound Trades for User *(legacy page)*
- GET trades.roblox.com/v1/trades/metadata — Gets metadata about the trade system. *(legacy page)*
- POST trades.roblox.com/v1/trades/send — Sends a trade. *(legacy page)*
- GET trades.roblox.com/v1/users/{userId}/can-trade-with — Returns whether you can trade with another user. *(legacy page, use `GET https://trades.roblox.com/v2/users/{userId}/can-trade-with`)*
- GET trades.roblox.com/v2/trades/{tradeId} — Gets the details of a trade. *(legacy page)*
- POST trades.roblox.com/v2/trades/{tradeId}/counter — Counters an existing trade. *(legacy page)*
- POST trades.roblox.com/v2/trades/send — Sends a new trade. *(legacy page)*
- GET trades.roblox.com/v2/users/{userId}/can-trade-with — Checks if the user can trade with a specific user. *(legacy page)*
- GET trades.roblox.com/v2/users/{userId}/tradableItems — Gets tradable items for a user. *(legacy page)*
- GET trades.roblox.com/v2/users/me/can-trade — Checks if the calling user can trade with others. *(legacy page)*