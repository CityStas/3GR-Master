---
name: "User profiles"
last_updated: 2026-12-14T17:58:11Z
type: feature
api_base_url: "https://apis.roblox.com"
endpoints: 0
legacy_endpoints: 5
auth: [api-key, oauth2, cookie]
description: "Access user profile pages"
---

# User profiles

Access user profile pages. [Retrieve user descriptions](#users_get_v1_description), [badges](#badges_get_v1_users__userId__badges), [avatar configuration](#avatar_get_v1_users__userId__avatar), and [wearing items](#avatar_get_v1_users__userId__currently_wearing).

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

Every endpoint in this feature. Endpoints marked *(legacy page)* are deprecated, have a recommended replacement, are served from a legacy domain instead of the base URL, or accept only cookie authentication. They are documented on [User profiles (legacy)](/docs/cloud/reference/features/user-profiles-legacy.md).

- GET users.roblox.com/v1/users/{userId} — Gets detailed user information by id. *(legacy page, use `GET https://apis.roblox.com/cloud/v2/users/{user_id}`)*
- PATCH users.roblox.com/v1/users/{userId}/display-names — Set the display name for the authorized user. *(legacy page)*
- GET premiumfeatures.roblox.com/v1/users/{userId}/premium-upsell-precheck — Premium upsell precheck *(legacy page)*
- GET users.roblox.com/v1/users/{userId}/username-history — Retrieves the username history for a particular user. *(legacy page)*
- GET premiumfeatures.roblox.com/v1/users/{userId}/validate-membership — Get if a user has a Premium membership *(legacy page)*