---
name: "Sponsored items"
last_updated: 2026-12-14T17:58:11Z
type: feature
api_base_url: "https://apis.roblox.com"
endpoints: 0
legacy_endpoints: 15
auth: [api-key, oauth2, cookie]
description: "Legacy endpoints for sponsoring Marketplace items, such as avatar items, bundles, and passes, and for ad click tracking"
---

# Sponsored items

Legacy endpoints for sponsoring Marketplace items, such as avatar items, bundles, and passes, and for ad click tracking. These endpoints use cookie authentication. To create and manage ad campaigns from your own tools with an API key or OAuth 2.0, use the [Ads API](https://create.roblox.com/docs/cloud/reference/features/advertising).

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

Every endpoint in this feature. Endpoints marked *(legacy page)* are deprecated, have a recommended replacement, are served from a legacy domain instead of the base URL, or accept only cookie authentication. They are documented on [Sponsored items (legacy)](/docs/cloud/reference/features/sponsored-items-legacy.md).

- POST ads.roblox.com/v1/ads-tracking/click — Records an ad click. *(legacy page)*
- POST ads.roblox.com/v1/sponsored-games/click — Records clicks for sponsored games. *(legacy page)*
- GET ads.roblox.com/v1/sponsored-pages — Retrieves sponsored pages to serve to a user on a specific device type in a specific country. *(legacy page)*
- GET ads.roblox.com/v1/sponsored/catalog-assets/{targetId}/create — Returns the asset information for creating a new sponsored campaign. *(legacy page)*
- GET adconfiguration.roblox.com/v2/sponsored-campaigns — Gets a page of Roblox.AdConfiguration.Api.SponsoredCampaignModel with specified input parameters. *(legacy page)*
- POST adconfiguration.roblox.com/v2/sponsored-campaigns/create — Creates a complete ad. Including ad campaign, ad set, escrow, and the ad. Currently intended for creation of sponsorships only. *(legacy page)*
- GET adconfiguration.roblox.com/v2/sponsored-campaigns/eligible-asset-type-ids — Get all asset type IDs that are eligible to be sponsored. *(legacy page)*
- POST adconfiguration.roblox.com/v2/sponsored-campaigns/eligible-campaign-targets — Returns a collection of Roblox.AdConfiguration.Api.Models.CampaignTargetModel that the user is authorized to sponsor, ordered by most recently advertised *(legacy page)*
- GET adconfiguration.roblox.com/v2/sponsored-campaigns/multi-get-can-user-sponsor — Checks whether the targets are eligible for sponsorship, and if the user is authorized to sponsor the targets. *(legacy page)*
- POST adconfiguration.roblox.com/v2/sponsored-campaigns/stop — Stops a sponsored campaign / ad (ad set) from running. Initiated by a user. *(legacy page)*
- GET adconfiguration.roblox.com/v2/sponsored-games — Gets a page of Roblox.AdConfiguration.Api.SponsoredGameV2Model with specified input parameters. *(legacy page)*
- POST adconfiguration.roblox.com/v2/sponsored-games/create — Creates a new sponsored game ad with specified input parameters. *(legacy page)*
- POST adconfiguration.roblox.com/v2/sponsored-games/stop — To stop a sponsored-game ad (ad set) from running, initiated by a user. *(legacy page)*
- GET adconfiguration.roblox.com/v2/sponsored-games/universes — Gets a list of universes for the authenticated user, or the given group, ordered by most recently created sponsored game ads. *(legacy page)*
- POST adconfiguration.roblox.com/v2/tracking/click — Records an ad click. *(legacy page)*