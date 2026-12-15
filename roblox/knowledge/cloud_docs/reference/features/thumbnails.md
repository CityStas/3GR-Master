---
name: "Thumbnails"
last_updated: 2026-12-14T17:58:11Z
type: feature
api_base_url: "https://apis.roblox.com"
endpoints: 0
legacy_endpoints: 11
auth: [api-key, oauth2, cookie]
description: "Generate and retrieve thumbnails for [users](#Cloud_GenerateUserThumbnail), [experiences](#post_legacy_game_internationalization_v1_game_thumbnails_games__gameId__language_codes__languageCode__image), [badges](#post_legacy_publish_v1_badges__badgeId__icon), and [avatar images](#Cloud_GenerateUserThumbnail) in various formats"
---

# Thumbnails

Generate and retrieve thumbnails for [users](#Cloud_GenerateUserThumbnail), [experiences](#post_legacy_game_internationalization_v1_game_thumbnails_games__gameId__language_codes__languageCode__image), [badges](#post_legacy_publish_v1_badges__badgeId__icon), and [avatar images](#Cloud_GenerateUserThumbnail) in various formats. [Retrieve thumbnail-generation status](#Cloud_GetUserThumbnailGenerationOperation) as part of the user thumbnail workflow.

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

Every endpoint in this feature. Endpoints marked *(legacy page)* are deprecated, have a recommended replacement, are served from a legacy domain instead of the base URL, or accept only cookie authentication. They are documented on [Thumbnails (legacy)](/docs/cloud/reference/features/thumbnails-legacy.md).

- POST thumbnails.roblox.com/v1/batch — Returns a list of thumbnails with varying types and sizes *(legacy page)*
- GET games.roblox.com/v1/games/{universeId}/media — Get the game media data *(deprecated, legacy page, use `GET https://games.roblox.com/v2/games/{universeId}/media`)*
- GET thumbnails.roblox.com/v1/games/{universeId}/thumbnails — Fetches game thumbnail URLs for a list of universes' thumbnail ids. Ids that do not correspond to a valid thumbnail will be filtered out. *(legacy page)*
- GET thumbnails.roblox.com/v1/games/icons — Fetches game icon URLs for a list of universes' root places. Ids that do not correspond to a valid universe will be filtered out. The ordering of the results is not guaranteed to be the same as the inputs. In order to correlated inputs with outputs please use the 'targetId' of the objects in the result array. *(legacy page)*
- GET thumbnails.roblox.com/v1/games/multiget/thumbnails — Fetch game thumbnail URLs for a list of universe IDs. *(legacy page)*
- GET thumbnails.roblox.com/v1/places/gameicons — Fetches game icon URLs for a list of places. Ids that do not correspond to a valid place will be filtered out. *(legacy page)*
- GET thumbnailsresizer.roblox.com/v1/resize/{hash}/{width}/{height}/{type}/{format}/{filterType} — Resizes larger thumbnails to specified size and format *(legacy page)*
- GET thumbnailsresizer.roblox.com/v1/secureresize/{thumbPrint}/{hash}/{width}/{height}/{type}/{format}/{filterType} — Decrypts and Resizes larger thumbnails to specified size and format *(legacy page)*
- GET thumbnails.roblox.com/v1/users/outfit-3d — Get 3d object for an outfit *(legacy page)*
- GET thumbnails.roblox.com/v1/users/outfits — Get outfits for the given CSV of userOutfitIds *(legacy page)*
- GET games.roblox.com/v2/games/{universeId}/media — Get the game media data *(legacy page)*