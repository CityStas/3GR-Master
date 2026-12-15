---
name: "Private servers"
last_updated: 2026-12-14T17:58:11Z
type: feature
api_base_url: "https://apis.roblox.com"
endpoints: 0
legacy_endpoints: 9
auth: [api-key, oauth2, cookie]
description: "Create and manage private servers for your experiences, including server creation, access control, and subscription management"
---

# Private servers

Create and manage private servers for your experiences, including server creation, access control, and subscription management.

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

Every endpoint in this feature. Endpoints marked *(legacy page)* are deprecated, have a recommended replacement, are served from a legacy domain instead of the base URL, or accept only cookie authentication. They are documented on [Private servers (legacy)](/docs/cloud/reference/features/private-servers-legacy.md).

- GET games.roblox.com/v1/games/{placeId}/private-servers — Gets the private servers for a place's experience that the authenticated user owns or has access to. *(legacy page)*
- POST games.roblox.com/v1/games/vip-servers/{universeId} — Create private server for a game *(legacy page)*
- GET games.roblox.com/v1/private-servers/enabled-in-universe/{universeId} — Checks if the private servers are enabled in the specified universe. *(legacy page)*
- GET games.roblox.com/v1/private-servers/my-private-servers — Get private servers for the authenticated user *(legacy page)*
- GET develop.roblox.com/v1/universes/{universeId}/configuration/vip-servers — Get settings for an owned universe's VIP servers. *(legacy page)*
- GET games.roblox.com/v1/vip-server/can-invite/{userId} — Determines if a user by id is allowed to receive a private server invite from the authenticated user. *(legacy page)*
- PATCH games.roblox.com/v1/vip-servers/{id} — Updates private server *(legacy page)*
- PATCH games.roblox.com/v1/vip-servers/{id}/subscription — Updates subscription status of a private server *(legacy page)*
- GET games.roblox.com/v1/vip-servers/my-private-servers — Get private servers for the authenticated user *(legacy page)*