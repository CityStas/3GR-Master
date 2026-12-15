---
name: "Localization"
last_updated: 2026-12-14T17:58:11Z
type: feature
api_base_url: "https://apis.roblox.com"
endpoints: 25
legacy_endpoints: 71
auth: [api-key, oauth2, cookie]
description: "Extend [built-in Roblox localization features](/docs/en-us/production/localization.md) with automation"
---

# Localization

Extend [built-in Roblox localization features](/docs/en-us/production/localization.md) with automation.

Common use cases include:

- Content translation: Update localized names and descriptions for [badges](#patch_legacy_game_internationalization_v1_badges__badgeId__description_language_codes__languageCode_), [game passes](#patch_legacy_game_internationalization_v1_game_passes__gamePassId__description_language_codes__languageCode_), and [developer products](#patch_legacy_game_internationalization_v1_developer_products__developerProductId__description_language_codes__languageCode_)
- Localization tables: [Manage localization table entries](#patch_legacy_localization_tables_v1_localization_table_tables__tableId_) and [retrieve localized asset entries](#localizationtables_get_v1_localization_table_tables__tableId__asset_entries) for in-game text
- Automatic translation: [Configure automatic translation settings](#patch_legacy_localization_tables_v1_autolocalization_games__gameId__settings) for supported languages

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

Every endpoint in this feature. Endpoints marked *(legacy page)* are deprecated, have a recommended replacement, are served from a legacy domain instead of the base URL, or accept only cookie authentication. They are documented on [Localization (legacy)](/docs/cloud/reference/features/localization-legacy.md).

- GET /legacy-game-internationalization/v1/game-icon/games/{gameId} — Get all icons for a game
- POST /legacy-game-internationalization/v1/game-icon/games/{gameId}/language-codes/{languageCode} — Update a game's localized icon
- DELETE /legacy-game-internationalization/v1/game-icon/games/{gameId}/language-codes/{languageCode} — Delete a localized icon from a game
- POST /legacy-game-internationalization/v1/game-thumbnails/games/{gameId}/language-codes/{languageCode}/alt-text — Updates the game thumbnail alt text.
- POST /legacy-game-internationalization/v1/game-thumbnails/games/{gameId}/language-codes/{languageCode}/image — Uploads a localized game thumbnail.
- DELETE /legacy-game-internationalization/v1/game-thumbnails/games/{gameId}/language-codes/{languageCode}/images/{imageId} — Deletes the game thumbnail.
- POST /legacy-game-internationalization/v1/game-thumbnails/games/{gameId}/language-codes/{languageCode}/images/order — Orders the specified image Ids for the game thumbnails.
- PATCH /legacy-game-internationalization/v1/name-description/games/{gameId} — Updates a game's name and/or description in multiple languages.
- POST /legacy-game-internationalization/v1/name-description/games/translation-history — Gets the history for name or description in a provided language.
- PATCH /legacy-game-internationalization/v1/source-language/games/{gameId} — Sets the source language of a game
- PATCH /legacy-game-internationalization/v1/supported-languages/games/{gameId} — Add or remove supported languages for a game.
- GET /legacy-game-internationalization/v1/supported-languages/games/{gameId}/automatic-translation-status — Get the automatic translation status of supported languages for a game.
- PATCH /legacy-game-internationalization/v1/supported-languages/games/{gameId}/languages/{languageCode}/automatic-translation-status — Enable or disable automatic translation for a game and language.
- PATCH /legacy-game-internationalization/v1/supported-languages/games/{gameId}/languages/{languageCode}/image-translation-status — Enable or disable image translation for a game and language.
- PATCH /legacy-game-internationalization/v1/supported-languages/games/{gameId}/languages/{languageCode}/universe-display-info-automatic-translation-settings — Update the switch which controls if the UniverseDisplayInformation should be automatically translated.
- GET /legacy-game-internationalization/v1/supported-languages/games/{gameId}/universe-display-info-automatic-translation-settings — Get UniverseDisplayInfo automatic translation settings.
- POST /legacy-localization-tables/v1/autolocalization/games/{gameId}/autolocalizationtable — Gets the auto-localization table for a game, creating it if it doesn't exist
- PATCH /legacy-localization-tables/v1/autolocalization/games/{gameId}/settings — Sets a game's auto-localization related settings
- GET /legacy-localization-tables/v1/autolocalization/metadata — Metadata for AutoLocalization Configuration
- GET /legacy-localization-tables/v1/localization-table/limits — Get limits for translation table entries operations
- GET /legacy-localization-tables/v1/localization-table/tables/{tableId} — Get table information by the id of the table.
- PATCH /legacy-localization-tables/v1/localization-table/tables/{tableId} — Updates the tables contents based on what is provided.
- GET /legacy-localization-tables/v1/localization-table/tables/{tableId}/entries — Gets a batch of entries for a table.
- POST /legacy-localization-tables/v1/localization-table/tables/{tableId}/entries/translation-history — Gets the translation history for each entry passed in.
- GET /legacy-localization-tables/v1/localization-table/tables/{tableId}/entry-count — Gets the number of entries in the specified table
- POST localizationtables.roblox.com/v1/auto-localization-table/games/{gameId}/assets-generation-request — Generates localization asset of a game. *(legacy page)*
- POST localizationtables.roblox.com/v1/auto-localization-table/games/{gameId}/auto-scrape-cleanup-request — Enqueues an event to flush the auto scraped entries which doesn't have translations. *(legacy page)*
- PATCH localizationtables.roblox.com/v1/auto-localization-table/games/{gameId}/ingestion — Ingests entries for auto localization. Needs to be an authorized user. *(legacy page)*
- POST gameinternationalization.roblox.com/v1/autolocalization/games/{gameId}/autolocalizationtable *(deprecated, legacy page, use `POST https://apis.roblox.com/legacy-localization-tables/v1/autolocalization/games/{gameId}/autolocalizationtable`)*
- PATCH gameinternationalization.roblox.com/v1/autolocalization/games/{gameId}/autolocalizationtable *(deprecated, legacy page, use `PATCH https://localizationtables.roblox.com/v1/autolocalization/games/{gameId}/autolocalizationtable`)*
- POST localizationtables.roblox.com/v1/autolocalization/games/{gameId}/autolocalizationtable — Gets the auto-localization table for a game, creating it if it doesn't exist *(legacy page, use `POST https://apis.roblox.com/legacy-localization-tables/v1/autolocalization/games/{gameId}/autolocalizationtable`)*
- PATCH localizationtables.roblox.com/v1/autolocalization/games/{gameId}/autolocalizationtable — Sets the auto-localization table for a game *(legacy page)*
- PATCH gameinternationalization.roblox.com/v1/autolocalization/games/{gameId}/settings — Sets a game's auto-localization related settings *(deprecated, legacy page, use `PATCH https://apis.roblox.com/legacy-localization-tables/v1/autolocalization/games/{gameId}/settings`)*
- PATCH localizationtables.roblox.com/v1/autolocalization/games/{gameId}/settings — Sets a game's auto-localization related settings *(legacy page, use `PATCH https://apis.roblox.com/legacy-localization-tables/v1/autolocalization/games/{gameId}/settings`)*
- GET localizationtables.roblox.com/v1/autolocalization/metadata — Metadata for AutoLocalization Configuration *(legacy page, use `GET https://apis.roblox.com/legacy-localization-tables/v1/autolocalization/metadata`)*
- GET gameinternationalization.roblox.com/v1/automatic-translation/games/{gameId}/feature-status — Checks if automatic translation can be enabled for a game. The user must still have proper permissions for the game to get this info. *(legacy page)*
- GET gameinternationalization.roblox.com/v1/automatic-translation/games/{gameId}/quota — Returns the automatic translation quota info for a game. The user must still have proper permissions for the game to get this info. *(legacy page)*
- GET gameinternationalization.roblox.com/v1/automatic-translation/languages/{languageCode}/target-languages — Checks if the requested target languages are allowed for automatic translation based on the source language. If there are no requested target languages, then all allowed target languages for the source language will be returned. *(legacy page)*
- GET locale.roblox.com/v1/country-regions — Get list of country regions sorted by localized name *(legacy page)*
- GET gameinternationalization.roblox.com/v1/game-icon/games/{gameId} — Get all icons for a game *(legacy page, use `GET https://apis.roblox.com/legacy-game-internationalization/v1/game-icon/games/{gameId}`)*
- POST gameinternationalization.roblox.com/v1/game-icon/games/{gameId}/language-codes/{languageCode} — Update a game's localized icon *(legacy page, use `POST https://apis.roblox.com/legacy-game-internationalization/v1/game-icon/games/{gameId}/language-codes/{languageCode}`)*
- DELETE gameinternationalization.roblox.com/v1/game-icon/games/{gameId}/language-codes/{languageCode} — Delete a localized icon from a game *(legacy page, use `DELETE https://apis.roblox.com/legacy-game-internationalization/v1/game-icon/games/{gameId}/language-codes/{languageCode}`)*
- PATCH translationroles.roblox.com/v1/game-localization-roles/games/{gameId} — Assigns or revokes a role *(legacy page)*
- GET translationroles.roblox.com/v1/game-localization-roles/games/{gameId}/current-user/roles — Retrieves the list of roles granted to current logged-in user *(legacy page)*
- GET translationroles.roblox.com/v1/game-localization-roles/games/{gameId}/roles/{role}/assignees — Gets list of users assigned a specific role in a game. *(legacy page)*
- GET translationroles.roblox.com/v1/game-localization-roles/roles/{role}/current-user — Gets the list of games and associated role assignment info for the requested user and role. *(legacy page)*
- GET gameinternationalization.roblox.com/v1/game-localization-status/{gameId}/translation-counts — Gets the language translation counts for all languages of a game *(legacy page)*
- GET gameinternationalization.roblox.com/v1/game-localization-status/translation-counts-for-language-or-locale — Gets the language translation counts for the specified table. The languages to retrieve must be provided. *(legacy page)*
- GET gameinternationalization.roblox.com/v1/game-thumbnails/games/{gameId}/images — Get the localized image ids in all languages for a game. *(legacy page)*
- POST gameinternationalization.roblox.com/v1/game-thumbnails/games/{gameId}/language-codes/{languageCode}/alt-text — Updates the game thumbnail alt text. *(legacy page, use `POST https://apis.roblox.com/legacy-game-internationalization/v1/game-thumbnails/games/{gameId}/language-codes/{languageCode}/alt-text`)*
- POST gameinternationalization.roblox.com/v1/game-thumbnails/games/{gameId}/language-codes/{languageCode}/image — Uploads a localized game thumbnail. *(legacy page, use `POST https://apis.roblox.com/legacy-game-internationalization/v1/game-thumbnails/games/{gameId}/language-codes/{languageCode}/image`)*
- DELETE gameinternationalization.roblox.com/v1/game-thumbnails/games/{gameId}/language-codes/{languageCode}/images/{imageId} — Deletes the game thumbnail. *(legacy page, use `DELETE https://apis.roblox.com/legacy-game-internationalization/v1/game-thumbnails/games/{gameId}/language-codes/{languageCode}/images/{imageId}`)*
- POST gameinternationalization.roblox.com/v1/game-thumbnails/games/{gameId}/language-codes/{languageCode}/images/order — Orders the specified image Ids for the game thumbnails. *(legacy page, use `POST https://apis.roblox.com/legacy-game-internationalization/v1/game-thumbnails/games/{gameId}/language-codes/{languageCode}/images/order`)*
- GET locale.roblox.com/v1/locales — Get list of Supported locales with user locus information. *(legacy page)*
- POST locale.roblox.com/v1/locales/set-show-roblox-translations — Sets whether translations suggested by Roblox will be shown to the user. *(legacy page)*
- POST locale.roblox.com/v1/locales/set-user-supported-locale — Sets user's supported locale. Null supported locale will clear out user's supported locale (set users' supported locale to null) *(legacy page)*
- GET locale.roblox.com/v1/locales/supported-locales — Get list of supported locales sorted by the Native Name property. *(legacy page)*
- GET locale.roblox.com/v1/locales/supported-locales-for-creators — Get list of Supported locales with user locus information for creators. *(legacy page)*
- GET locale.roblox.com/v1/locales/supported-locales-for-feature — Get list of Supported locales for a specific feature. *(legacy page)*
- GET locale.roblox.com/v1/locales/user-locale — Gets user locale. If user is absent returns, locale from http request object. *(legacy page)*
- GET locale.roblox.com/v1/locales/user-localization-locus-supported-locales — Gets each of a user's localization locus supported locales. A localization locus supported locale is a page (or group of pages) that have been defined by the International team which need independent locale support. If the user is null we will attempt to return the locales appropriate for the user's device language. *(legacy page)*
- GET localizationtables.roblox.com/v1/localization-table/limits — Get limits for translation table entries operations *(legacy page, use `GET https://apis.roblox.com/legacy-localization-tables/v1/localization-table/limits`)*
- GET localizationtables.roblox.com/v1/localization-table/metadata — Get metadata for localization UI *(legacy page)*
- POST localizationtables.roblox.com/v1/localization-table/tables — Creates a Localization Table with the given data. Note that this endpoint simply creates a table and does not associate it with any universe, so if intending to use this to create tables usable in experience more setup will be needed to grant those experiences access. *(legacy page)*
- GET localizationtables.roblox.com/v1/localization-table/tables/{tableId} — Get table information by the id of the table. *(legacy page, use `GET https://apis.roblox.com/legacy-localization-tables/v1/localization-table/tables/{tableId}`)*
- PATCH localizationtables.roblox.com/v1/localization-table/tables/{tableId} — Updates the tables contents based on what is provided. *(legacy page, use `PATCH https://apis.roblox.com/legacy-localization-tables/v1/localization-table/tables/{tableId}`)*
- GET localizationtables.roblox.com/v1/localization-table/tables/{tableId}/asset-entries — Gets a page of asset (image) entries for the specified table, along with the table's per-locale asset translations. *(legacy page)*
- GET localizationtables.roblox.com/v1/localization-table/tables/{tableId}/entries — Gets a batch of entries for a table. *(legacy page, use `GET https://apis.roblox.com/legacy-localization-tables/v1/localization-table/tables/{tableId}/entries`)*
- POST localizationtables.roblox.com/v1/localization-table/tables/{tableId}/entries/translation-feedback — Gets the translation feedback for each entry passed in. *(legacy page)*
- POST localizationtables.roblox.com/v1/localization-table/tables/{tableId}/entries/translation-history — Gets the translation history for each entry passed in. *(legacy page, use `POST https://apis.roblox.com/legacy-localization-tables/v1/localization-table/tables/{tableId}/entries/translation-history`)*
- GET localizationtables.roblox.com/v1/localization-table/tables/{tableId}/entry-count — Gets the number of entries in the specified table *(legacy page, use `GET https://apis.roblox.com/legacy-localization-tables/v1/localization-table/tables/{tableId}/entry-count`)*
- PATCH gameinternationalization.roblox.com/v1/localizationtable/gametables/{gameId} *(legacy page)*
- GET gameinternationalization.roblox.com/v1/name-description/games/{gameId} — Gets a game's name and description in all supported languages *(legacy page)*
- PATCH gameinternationalization.roblox.com/v1/name-description/games/{gameId} — Updates a game's name and/or description in multiple languages. *(legacy page, use `PATCH https://apis.roblox.com/legacy-game-internationalization/v1/name-description/games/{gameId}`)*
- POST gameinternationalization.roblox.com/v1/name-description/games/translation-history — Gets the history for name or description in a provided language. *(legacy page, use `POST https://apis.roblox.com/legacy-game-internationalization/v1/name-description/games/translation-history`)*
- GET gameinternationalization.roblox.com/v1/name-description/metadata — Rollout settings for name/description migration to new page *(legacy page)*
- GET gameinternationalization.roblox.com/v1/source-language/games/{gameId} — Gets the source language of a game *(legacy page)*
- PATCH gameinternationalization.roblox.com/v1/source-language/games/{gameId} — Sets the source language of a game *(legacy page, use `PATCH https://apis.roblox.com/legacy-game-internationalization/v1/source-language/games/{gameId}`)*
- GET gameinternationalization.roblox.com/v1/source-language/games/{gameId}/language-with-locales — Gets the source language of a game *(legacy page)*
- GET gameinternationalization.roblox.com/v1/supported-languages/games/{gameId} — Get the supported languages for a game. *(legacy page)*
- PATCH gameinternationalization.roblox.com/v1/supported-languages/games/{gameId} — Add or remove supported languages for a game. *(legacy page, use `PATCH https://apis.roblox.com/legacy-game-internationalization/v1/supported-languages/games/{gameId}`)*
- GET gameinternationalization.roblox.com/v1/supported-languages/games/{gameId}/automatic-translation-status — Get the automatic translation status of supported languages for a game. *(legacy page, use `GET https://apis.roblox.com/legacy-game-internationalization/v1/supported-languages/games/{gameId}/automatic-translation-status`)*
- GET gameinternationalization.roblox.com/v1/supported-languages/games/{gameId}/in-experience-language-selection — Get the user's in-experience language selector languages for a game. *(legacy page)*
- PATCH gameinternationalization.roblox.com/v1/supported-languages/games/{gameId}/languages/{languageCode}/automatic-translation-status — Enable or disable automatic translation for a game and language. *(legacy page, use `PATCH https://apis.roblox.com/legacy-game-internationalization/v1/supported-languages/games/{gameId}/languages/{languageCode}/automatic-translation-status`)*
- PATCH gameinternationalization.roblox.com/v1/supported-languages/games/{gameId}/languages/{languageCode}/image-translation-status — Enable or disable image translation for a game and language. *(legacy page)*
- PATCH gameinternationalization.roblox.com/v1/supported-languages/games/{gameId}/languages/{languageCode}/universe-display-info-automatic-translation-settings — Update the switch which controls if the UniverseDisplayInformation should be automatically translated. *(legacy page, use `PATCH https://apis.roblox.com/legacy-game-internationalization/v1/supported-languages/games/{gameId}/languages/{languageCode}/universe-display-info-automatic-translation-settings`)*
- GET gameinternationalization.roblox.com/v1/supported-languages/games/{gameId}/universe-display-info-automatic-translation-settings — Get UniverseDisplayInfo automatic translation settings. *(legacy page, use `GET https://apis.roblox.com/legacy-game-internationalization/v1/supported-languages/games/{gameId}/universe-display-info-automatic-translation-settings`)*
- GET gameinternationalization.roblox.com/v1/supported-languages/metadata — Rollout settings for supported languages of a game *(legacy page)*
- GET gameinternationalization.roblox.com/v1/translation-analytics/games/{gameId}/download-translation-analytics-report — Download translation analytics report after the report is ready *(legacy page)*
- POST gameinternationalization.roblox.com/v1/translation-analytics/games/{gameId}/request-translation-analytics-report — Request translation analytics report to be generated *(legacy page)*
- GET gameinternationalization.roblox.com/v1/translation-analytics/metadata — Get metadata related to UI and rollout settings *(legacy page)*
- GET gameinternationalization.roblox.com/v1/ui-configurations — Get ui configurations for frontend to use. *(legacy page)*
- GET gameinternationalization.roblox.com/v1/user-localization-settings/player-choice/{universeId} — Get user player choice settings for universe. *(legacy page)*
- GET gameinternationalization.roblox.com/v1/user-localization-settings/universe/{universeId} — Get user localization settings for universe. *(legacy page)*
- POST gameinternationalization.roblox.com/v1/user-localization-settings/universe/{universeId} — Set user localization settings for universe. *(legacy page)*
- GET economy.roblox.com/v1/user/currency — Gets currency for the authenticated user. *(legacy page)*

## Endpoints

### GET /legacy-game-internationalization/v1/game-icon/games/{gameId}

Get all icons for a game

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `legacy-universe:manage`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `gameId` | path | `integer` | Yes | The id of the game |
| `width` | query | `integer` | No | The width of the icon to request |
| `height` | query | `integer` | No | The height of the icon to request |

**Responses:**

- `200`: OK → `Roblox.Web.WebAPI.Models.ApiArrayResponse_Roblox.GameInternationalization.Api.GetGameIconResponse_`
- `400`: 14: Invalid game id 52: Image dimensions are invalid
- `500`: 0: An unknown error occurred.
- `503`: 17: Feature is disabled

**Response fields** (`Roblox.Web.WebAPI.Models.ApiArrayResponse_Roblox.GameInternationalization.Api.GetGameIconResponse_`)

See [Roblox.Web.WebAPI.Models.ApiArrayResponse_Roblox.GameInternationalization.Api.GetGameIconResponse_](#roblox-web-webapi-models-apiarrayresponse-roblox-gameinternationalization-api-getgameiconresponse-) in Models.

**Response example:**
```json
{
  "data": [
    {
      "imageId": "string",
      "imageUrl": "string",
      "state": "Approved",
      "languageCode": "string"
    }
  ]
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 500/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/legacy-game-internationalization/v1/game-icon/games/{GAMEID}"
```

### POST /legacy-game-internationalization/v1/game-icon/games/{gameId}/language-codes/{languageCode}

Update a game's localized icon

Cannot update the experience's source language. To update the primary place icon, use PATCH /assets/v1/assets/{placeId}?updateMask=icon.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `legacy-universe:manage`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `gameId` | path | `integer` | Yes | The id of the game |
| `languageCode` | path | `string` | Yes | The language code of the localized icon to update |

**Request Body:** `multipart/form-data` — Type: `object`

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `Files` | `string` | No |  |

Send each property as its own form field, not as a JSON body. A JSON body can fail with 415. Upload `Files` as a file. See the curl **Example** below.

**Responses:**

- `200`: OK → `Roblox.Web.WebAPI.ApiEmptyResponseModel`
- `400`: 14: Invalid game id 22: Invalid language code 26: You can't update translations for source language 45: File uploaded does not match known image format 46: File not present in request 53: Language is not supported for the game. 91: FileTooLarge
- `401`: 0: Authorization has been denied for this request.
- `403`: 0: Token Validation Failed 18: You do not have permission to manage this game
- `429`: 24: Too many attempts.Please try again later.
- `500`: 0: An unknown error occurred.
- `503`: 17: Feature is disabled

**Response fields** (`Roblox.Web.WebAPI.ApiEmptyResponseModel`)

See [Roblox.Web.WebAPI.ApiEmptyResponseModel](#roblox-web-webapi-apiemptyresponsemodel) in Models.

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. `429`: Retry with exponential backoff (start at 1s). 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 500/minute

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/legacy-game-internationalization/v1/game-icon/games/{GAMEID}/language-codes/{LANGUAGECODE}" \
  -F "Files=@file.bin;type=application/octet-stream"
```

### DELETE /legacy-game-internationalization/v1/game-icon/games/{gameId}/language-codes/{languageCode}

Delete a localized icon from a game

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `legacy-universe:manage`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `gameId` | path | `integer` | Yes | The id of the game |
| `languageCode` | path | `string` | Yes | The language code of the localized icon to delete |

**Responses:**

- `200`: OK → `Roblox.Web.WebAPI.ApiEmptyResponseModel`
- `400`: 14: Invalid game id 22: Invalid language code 23: You can't delete translations for source language 53: Language is not supported for the game.
- `401`: 0: Authorization has been denied for this request.
- `403`: 0: Token Validation Failed 18: You do not have permission to manage this game
- `500`: 0: An unknown error occurred.
- `503`: 17: Feature is disabled

**Response fields** (`Roblox.Web.WebAPI.ApiEmptyResponseModel`)

See [Roblox.Web.WebAPI.ApiEmptyResponseModel](#roblox-web-webapi-apiemptyresponsemodel) in Models.

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 500/minute

**Example:**
```bash
curl -X DELETE -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/legacy-game-internationalization/v1/game-icon/games/{GAMEID}/language-codes/{LANGUAGECODE}"
```

### POST /legacy-game-internationalization/v1/game-thumbnails/games/{gameId}/language-codes/{languageCode}/alt-text

Updates the game thumbnail alt text.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `legacy-universe:manage`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `gameId` | path | `integer` | Yes | The game identifier. |
| `languageCode` | path | `string` | Yes | The language code. |

**Request Body:** `application/json` — Type: `Roblox.GameInternationalization.Api.UpdateThumbnailAltTextRequest`

See [Roblox.GameInternationalization.Api.UpdateThumbnailAltTextRequest](#roblox-gameinternationalization-api-updatethumbnailalttextrequest) in Models.

**Request example:**
```json
{
  "thumbnailId": 0,
  "altText": "string"
}
```

**Responses:**

- `200`: OK → `string`
- `400`: 14: Invalid game id 19: New name is null or whitespaces or new name/description is too long 20: New name or description is moderated 22: Invalid language code 26: You can't update translations for source language 45: File uploaded does not match known image format 53: Language is not supported for the game.
- `401`: 0: Authorization has been denied for this request.
- `403`: 0: Token Validation Failed 18: You do not have permission to manage this game
- `429`: 24: Too many attempts.Please try again later.
- `500`: 0: An unknown error occurred. 88: Failed to filter text
- `503`: 17: Feature is disabled

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. `429`: Retry with exponential backoff (start at 1s). 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 500/minute

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/legacy-game-internationalization/v1/game-thumbnails/games/{GAMEID}/language-codes/{LANGUAGECODE}/alt-text" \
  -H "Content-Type: application/json" \
  -d '{
  "thumbnailId": 0,
  "altText": "string"
}'
```

### POST /legacy-game-internationalization/v1/game-thumbnails/games/{gameId}/language-codes/{languageCode}/image

Uploads a localized game thumbnail.

Cannot update the experience's source language. To update primary experience detail page thumbnails, use PATCH /assets/v1/assets/{placeId}?updateMask=previews.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `legacy-universe:manage`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `gameId` | path | `integer` | Yes | The game identifier. |
| `languageCode` | path | `string` | Yes | The language code. |

**Request Body:** `multipart/form-data` — Type: `object`

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `Files` | `string` | No |  |

Send each property as its own form field, not as a JSON body. A JSON body can fail with 415. Upload `Files` as a file. See the curl **Example** below.

**Responses:**

- `200`: OK → `Roblox.GameInternationalization.Api.Models.Response.UploadImageForGameThumbnailResponse`
- `400`: 14: Invalid game id 22: Invalid language code 26: You can't update translations for source language 45: File uploaded does not match known image format 53: Language is not supported for the game. 91: FileTooLarge
- `401`: 0: Authorization has been denied for this request.
- `403`: 0: Token Validation Failed 18: You do not have permission to manage this game
- `429`: 24: Too many attempts.Please try again later.
- `500`: 0: An unknown error occurred.
- `503`: 17: Feature is disabled

**Response fields** (`Roblox.GameInternationalization.Api.Models.Response.UploadImageForGameThumbnailResponse`)

See [Roblox.GameInternationalization.Api.Models.Response.UploadImageForGameThumbnailResponse](#roblox-gameinternationalization-api-models-response-uploadimageforgamethumbnailresponse) in Models.

**Response example:**
```json
{
  "mediaAssetId": "string"
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. `429`: Retry with exponential backoff (start at 1s). 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 500/minute

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/legacy-game-internationalization/v1/game-thumbnails/games/{GAMEID}/language-codes/{LANGUAGECODE}/image" \
  -F "Files=@file.bin;type=application/octet-stream"
```

### POST /legacy-game-internationalization/v1/game-thumbnails/games/{gameId}/language-codes/{languageCode}/images/order

Orders the specified image Ids for the game thumbnails.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `legacy-universe:manage`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `gameId` | path | `integer` | Yes | The game identifier. |
| `languageCode` | path | `string` | Yes | The language code. |

**Request Body:** `application/json` — Type: `Roblox.GameInternationalization.Api.SortImageIdsRequest`

See [Roblox.GameInternationalization.Api.SortImageIdsRequest](#roblox-gameinternationalization-api-sortimageidsrequest) in Models.

**Request example:**
```json
{
  "mediaAssetIds": [
    0
  ]
}
```

**Responses:**

- `200`: OK → `Roblox.Web.WebAPI.ApiEmptyResponseModel`
- `400`: 14: Invalid game id 22: Invalid language code 26: You can't update translations for source language 53: Language is not supported for the game.
- `401`: 0: Authorization has been denied for this request.
- `403`: 0: Token Validation Failed 18: You do not have permission to manage this game
- `503`: 17: Feature is disabled

**Response fields** (`Roblox.Web.WebAPI.ApiEmptyResponseModel`)

See [Roblox.Web.WebAPI.ApiEmptyResponseModel](#roblox-web-webapi-apiemptyresponsemodel) in Models.

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 500/minute

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/legacy-game-internationalization/v1/game-thumbnails/games/{GAMEID}/language-codes/{LANGUAGECODE}/images/order" \
  -H "Content-Type: application/json" \
  -d '{
  "mediaAssetIds": [
    0
  ]
}'
```

### DELETE /legacy-game-internationalization/v1/game-thumbnails/games/{gameId}/language-codes/{languageCode}/images/{imageId}

Deletes the game thumbnail.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `legacy-universe:manage`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `gameId` | path | `integer` | Yes | The game identifier. |
| `languageCode` | path | `string` | Yes | The language code. |
| `imageId` | path | `integer` | Yes | The image identifier. |

**Responses:**

- `200`: OK → `Roblox.Web.WebAPI.ApiEmptyResponseModel`
- `400`: 14: Invalid game id 22: Invalid language code 23: You can't delete translations for source language 53: Language is not supported for the game.
- `401`: 0: Authorization has been denied for this request.
- `403`: 0: Token Validation Failed 18: You do not have permission to manage this game
- `503`: 17: Feature is disabled

**Response fields** (`Roblox.Web.WebAPI.ApiEmptyResponseModel`)

See [Roblox.Web.WebAPI.ApiEmptyResponseModel](#roblox-web-webapi-apiemptyresponsemodel) in Models.

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 500/minute

**Example:**
```bash
curl -X DELETE -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/legacy-game-internationalization/v1/game-thumbnails/games/{GAMEID}/language-codes/{LANGUAGECODE}/images/{IMAGEID}"
```

### POST /legacy-game-internationalization/v1/name-description/games/translation-history

Gets the history for name or description in a provided language.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `legacy-universe:manage`

**Request Body:** `application/json` — Type: `Roblox.GameInternationalization.Api.GetNameDescriptionHistoryV2Request`

See [Roblox.GameInternationalization.Api.GetNameDescriptionHistoryV2Request](#roblox-gameinternationalization-api-getnamedescriptionhistoryv2request) in Models.

**Request example:**
```json
{
  "contentId": 0,
  "contentType": "UniverseDisplayNames",
  "languageCode": "string",
  "cursor": "string",
  "count": 0,
  "sortOrder": "Asc"
}
```

**Responses:**

- `200`: OK → `Roblox.GameInternationalization.Api.GetNameDescriptionHistoryResponse`
- `400`: 13: Request body can't be null 14: Invalid game id 18: You do not have permission to manage this game 22: Invalid language code 39: Count should be at least 1 and less than 50. 53: Language is not supported for the game. 54: No history available for source data 55: Invalid exclusive start Id
- `401`: 0: Authorization has been denied for this request.
- `403`: 0: Token Validation Failed
- `500`: 0: An unknown error occurred.
- `503`: 17: Feature is disabled

**Response fields** (`Roblox.GameInternationalization.Api.GetNameDescriptionHistoryResponse`)

See [Roblox.GameInternationalization.Api.GetNameDescriptionHistoryResponse](#roblox-gameinternationalization-api-getnamedescriptionhistoryresponse) in Models.

**Response example:**
```json
{
  "history": [
    {
      "translationText": "string",
      "translator": "...",
      "created": "2024-01-01T00:00:00Z"
    }
  ],
  "lastEvaluatedId": "string"
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 500/minute

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/legacy-game-internationalization/v1/name-description/games/translation-history" \
  -H "Content-Type: application/json" \
  -d '{
  "contentId": 0,
  "contentType": "UniverseDisplayNames",
  "languageCode": "string",
  "cursor": "string",
  "count": 0,
  "sortOrder": "Asc"
}'
```

### PATCH /legacy-game-internationalization/v1/name-description/games/{gameId}

Updates a game's name and/or description in multiple languages.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `legacy-universe:manage`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `gameId` | path | `integer` | Yes | The id of the game. |

**Request Body:** `application/json` — Type: `Roblox.GameInternationalization.Api.UpdateNameDescriptionsRequest`

See [Roblox.GameInternationalization.Api.UpdateNameDescriptionsRequest](#roblox-gameinternationalization-api-updatenamedescriptionsrequest) in Models.

**Request example:**
```json
{
  "data": [
    {
      "name": "string",
      "description": "string",
      "updateType": "Name",
      "languageCode": "string"
    }
  ]
}
```

**Responses:**

- `200`: OK → `Roblox.GameInternationalization.Api.UpdateNameDescriptionsResponse`
- `400`: 14: Invalid game id 19: New name is null or whitespaces or new name/description is too long 20: New name or description is moderated 22: Invalid language code 23: You can't delete translations for source language 26: You can't update translations for source language 49: Duplicate language codes are not allowed. 53: Language is not supported for the game.
- `401`: 0: Authorization has been denied for this request.
- `403`: 0: Token Validation Failed 18: You do not have permission to manage this game
- `429`: 24: Too many attempts.Please try again later.
- `503`: 17: Feature is disabled

**Response fields** (`Roblox.GameInternationalization.Api.UpdateNameDescriptionsResponse`)

See [Roblox.GameInternationalization.Api.UpdateNameDescriptionsResponse](#roblox-gameinternationalization-api-updatenamedescriptionsresponse) in Models.

**Response example:**
```json
{
  "successOperations": [
    {
      "name": "string",
      "description": "string",
      "updateType": "Name",
      "languageCode": "string"
    }
  ],
  "failedOperations": [
    {
      "languageCode": "string",
      "errorCode": 0
    }
  ]
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. `429`: Retry with exponential backoff (start at 1s). 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 500/minute

**Example:**
```bash
curl -X PATCH -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/legacy-game-internationalization/v1/name-description/games/{GAMEID}" \
  -H "Content-Type: application/json" \
  -d '{
  "data": [
    {
      "name": "string",
      "description": "string",
      "updateType": "Name",
      "languageCode": "string"
    }
  ]
}'
```

### PATCH /legacy-game-internationalization/v1/source-language/games/{gameId}

Sets the source language of a game

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `legacy-universe:manage`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `gameId` | path | `integer` | Yes |  |
| `languageCode` | query | `string` | Yes |  |

**Responses:**

- `200`: OK → `Roblox.Web.WebAPI.ApiEmptyResponseModel`
- `400`: 14: Invalid game id 22: Invalid language code
- `401`: 0: Authorization has been denied for this request.
- `403`: 0: Token Validation Failed 18: You do not have permission to manage this game
- `500`: 85: Failed to disable automatic translation status for languages
- `503`: 17: Feature is disabled

**Response fields** (`Roblox.Web.WebAPI.ApiEmptyResponseModel`)

See [Roblox.Web.WebAPI.ApiEmptyResponseModel](#roblox-web-webapi-apiemptyresponsemodel) in Models.

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 500/minute

**Example:**
```bash
curl -X PATCH -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/legacy-game-internationalization/v1/source-language/games/{GAMEID}?languageCode={VALUE}"
```

### PATCH /legacy-game-internationalization/v1/supported-languages/games/{gameId}

Add or remove supported languages for a game.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `legacy-universe:manage`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `gameId` | path | `integer` | Yes | The id of the game. |

**Request Body:** `application/json` — Type: `Roblox.GameInternationalization.Api.PatchLanguage[]`

See [Roblox.GameInternationalization.Api.PatchLanguage](#roblox-gameinternationalization-api-patchlanguage) in Models.

**Responses:**

- `200`: OK → `Roblox.Web.WebAPI.ApiEmptyResponseModel`
- `400`: 14: Invalid game id 22: Invalid language code 49: Duplicate language codes are not allowed.
- `401`: 0: Authorization has been denied for this request.
- `403`: 0: Token Validation Failed 18: You do not have permission to manage this game
- `503`: 17: Feature is disabled

**Response fields** (`Roblox.Web.WebAPI.ApiEmptyResponseModel`)

See [Roblox.Web.WebAPI.ApiEmptyResponseModel](#roblox-web-webapi-apiemptyresponsemodel) in Models.

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 500/minute

**Example:**
```bash
curl -X PATCH -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/legacy-game-internationalization/v1/supported-languages/games/{GAMEID}" \
  -H "Content-Type: application/json" \
  -d '[
  {
    "languageCodeType": "Language",
    "languageCode": "string",
    "delete": false
  }
]'
```

### GET /legacy-game-internationalization/v1/supported-languages/games/{gameId}/automatic-translation-status

Get the automatic translation status of supported languages for a game.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `legacy-universe:manage`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `gameId` | path | `integer` | Yes | The id of the game. |

**Responses:**

- `200`: OK → `Roblox.Web.WebAPI.Models.ApiArrayResponse_Roblox.GameInternationalization.Api.LanguageOrLocaleSettings_`
- `400`: 14: Invalid game id
- `401`: 0: Authorization has been denied for this request.
- `403`: 18: You do not have permission to manage this game
- `503`: 17: Feature is disabled

**Response fields** (`Roblox.Web.WebAPI.Models.ApiArrayResponse_Roblox.GameInternationalization.Api.LanguageOrLocaleSettings_`)

See [Roblox.Web.WebAPI.Models.ApiArrayResponse_Roblox.GameInternationalization.Api.LanguageOrLocaleSettings_](#roblox-web-webapi-models-apiarrayresponse-roblox-gameinternationalization-api-languageorlocalesettings-) in Models.

**Response example:**
```json
{
  "data": [
    {
      "languageCodeType": "Language",
      "languageCode": "string",
      "isAutomaticTranslationEnabled": false,
      "isImageTranslationEnabled": false
    }
  ]
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 500/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/legacy-game-internationalization/v1/supported-languages/games/{GAMEID}/automatic-translation-status"
```

### PATCH /legacy-game-internationalization/v1/supported-languages/games/{gameId}/languages/{languageCode}/automatic-translation-status

Enable or disable automatic translation for a game and language.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `legacy-universe:manage`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `gameId` | path | `integer` | Yes | The id of the game. |
| `languageCode` | path | `string` | Yes | The language to enable or disable for automatic translation. |

**Request Body:** `application/json` — Type: `boolean`

**Responses:**

- `200`: OK → `Roblox.GameInternationalization.Api.EditAutomaticTranslationStatusForGameAndLanguageResponse`
- `400`: 14: Invalid game id 22: Invalid language code 53: Language is not supported for the game. 72: Automatic translation cannot be enabled for game. 75: Automatic translation cannot be enabled for language.
- `401`: 0: Authorization has been denied for this request.
- `403`: 0: Token Validation Failed 18: You do not have permission to manage this game
- `503`: 17: Feature is disabled

**Response fields** (`Roblox.GameInternationalization.Api.EditAutomaticTranslationStatusForGameAndLanguageResponse`)

See [Roblox.GameInternationalization.Api.EditAutomaticTranslationStatusForGameAndLanguageResponse](#roblox-gameinternationalization-api-editautomatictranslationstatusforgameandlanguageresponse) in Models.

**Response example:**
```json
{
  "gameId": 0,
  "languageCode": "string",
  "isAutomaticTranslationEnabled": false
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 500/minute

**Example:**
```bash
curl -X PATCH -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/legacy-game-internationalization/v1/supported-languages/games/{GAMEID}/languages/{LANGUAGECODE}/automatic-translation-status" \
  -H "Content-Type: application/json" \
  -d 'false'
```

### PATCH /legacy-game-internationalization/v1/supported-languages/games/{gameId}/languages/{languageCode}/image-translation-status

Enable or disable image translation for a game and language.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `legacy-universe:manage`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `gameId` | path | `integer` | Yes | The id of the game. |
| `languageCode` | path | `string` | Yes | The language to enable or disable for image translation. |

**Request Body:** `application/json` — Type: `boolean`

**Responses:**

- `200`: OK → `Roblox.GameInternationalization.Api.EditImageTranslationStatusForGameAndLanguageResponse`
- `400`: 14: Invalid game id 22: Invalid language code 53: Language is not supported for the game. 93: Image translation cannot be enabled for language.
- `401`: 0: Authorization has been denied for this request.
- `403`: 0: Token Validation Failed 18: You do not have permission to manage this game
- `503`: 17: Feature is disabled

**Response fields** (`Roblox.GameInternationalization.Api.EditImageTranslationStatusForGameAndLanguageResponse`)

See [Roblox.GameInternationalization.Api.EditImageTranslationStatusForGameAndLanguageResponse](#roblox-gameinternationalization-api-editimagetranslationstatusforgameandlanguageresponse) in Models.

**Response example:**
```json
{
  "gameId": 0,
  "languageCode": "string",
  "isImageTranslationEnabled": false
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 500/minute

**Example:**
```bash
curl -X PATCH -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/legacy-game-internationalization/v1/supported-languages/games/{GAMEID}/languages/{LANGUAGECODE}/image-translation-status" \
  -H "Content-Type: application/json" \
  -d 'false'
```

### PATCH /legacy-game-internationalization/v1/supported-languages/games/{gameId}/languages/{languageCode}/universe-display-info-automatic-translation-settings

Update the switch which controls if the UniverseDisplayInformation should be automatically translated.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `legacy-universe:manage`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `gameId` | path | `integer` | Yes | The game id. |
| `languageCode` | path | `string` | Yes | The language code. |

**Request Body:** `application/json` — Type: `boolean`

**Responses:**

- `200`: OK → `Roblox.GameInternationalization.Api.UpdateUniverseDisplayInfoAutomaticTranslationSettingsResponse`
- `400`: 14: Invalid game id 72: Automatic translation cannot be enabled for game.
- `401`: 0: Authorization has been denied for this request.
- `403`: 0: Token Validation Failed 18: You do not have permission to manage this game
- `500`: 77: Content localization set settings return error code invalid 79: Invalid content instance settings 80: Invalid quota settings 81: Invalid change agent 82: Failed to update UniverseDisplayInformation content instance auto translation settings

**Response fields** (`Roblox.GameInternationalization.Api.UpdateUniverseDisplayInfoAutomaticTranslationSettingsResponse`)

See [Roblox.GameInternationalization.Api.UpdateUniverseDisplayInfoAutomaticTranslationSettingsResponse](#roblox-gameinternationalization-api-updateuniversedisplayinfoautomatictranslationsettingsresponse) in Models.

**Response example:**
```json
{
  "gameId": 0,
  "languageCode": "string",
  "isUniverseDisplayInfoAutomaticTranslationEnabled": false
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 500/minute

**Example:**
```bash
curl -X PATCH -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/legacy-game-internationalization/v1/supported-languages/games/{GAMEID}/languages/{LANGUAGECODE}/universe-display-info-automatic-translation-settings" \
  -H "Content-Type: application/json" \
  -d 'false'
```

### GET /legacy-game-internationalization/v1/supported-languages/games/{gameId}/universe-display-info-automatic-translation-settings

Get UniverseDisplayInfo automatic translation settings.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `legacy-universe:manage`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `gameId` | path | `integer` | Yes | The game id. |

**Responses:**

- `200`: OK → `Roblox.Web.WebAPI.Models.ApiArrayResponse_Roblox.GameInternationalization.Api.UniverseDisplayInfoAutomaticTranslationSettings_`
- `400`: 14: Invalid game id
- `401`: 0: Authorization has been denied for this request.
- `403`: 18: You do not have permission to manage this game
- `500`: 0: An unknown error occurred. 22: Invalid language code 83: Failed to get UniverseDisplayInformation content instance auto translation settings 84: Count of language code is larger than max batch get size

**Response fields** (`Roblox.Web.WebAPI.Models.ApiArrayResponse_Roblox.GameInternationalization.Api.UniverseDisplayInfoAutomaticTranslationSettings_`)

See [Roblox.Web.WebAPI.Models.ApiArrayResponse_Roblox.GameInternationalization.Api.UniverseDisplayInfoAutomaticTranslationSettings_](#roblox-web-webapi-models-apiarrayresponse-roblox-gameinternationalization-api-universedisplayinfoautomatictranslationsettings-) in Models.

**Response example:**
```json
{
  "data": [
    {
      "languageCode": "string",
      "isUniverseDisplayInfoAutomaticTranslationEnabled": false
    }
  ]
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 500/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/legacy-game-internationalization/v1/supported-languages/games/{GAMEID}/universe-display-info-automatic-translation-settings"
```

### POST /legacy-localization-tables/v1/autolocalization/games/{gameId}/autolocalizationtable

Gets the auto-localization table for a game, creating it if it doesn't exist

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `legacy-universe:manage`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `gameId` | path | `integer` | Yes | The id of the game. |

**Responses:**

- `200`: OK → `Roblox.LocalizationTables.Api.GameAutolocalizationInformationResponse`
- `401`: 0: Authorization has been denied for this request.
- `403`: 0: Token Validation Failed

**Response fields** (`Roblox.LocalizationTables.Api.GameAutolocalizationInformationResponse`)

See [Roblox.LocalizationTables.Api.GameAutolocalizationInformationResponse](#roblox-localizationtables-api-gameautolocalizationinformationresponse) in Models.

**Response example:**
```json
{
  "isAutolocalizationEnabled": false,
  "isAutomaticEntriesSettingEnabled": false,
  "isAutomaticEntriesDeletionEnabled": false,
  "shouldUseLocalizationTable": false,
  "autoLocalizationTableId": "string",
  "sourceLanguage": "string",
  "assetId": 0,
  "shouldUseImageLocalizationTable": false,
  "isAutoLocalizationForImageEnabled": false
}
```

**Error handling:** `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 500/minute

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/legacy-localization-tables/v1/autolocalization/games/{GAMEID}/autolocalizationtable"
```

### PATCH /legacy-localization-tables/v1/autolocalization/games/{gameId}/settings

Sets a game's auto-localization related settings

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `legacy-universe:manage`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `gameId` | path | `integer` | Yes | The id of the game. |

**Request Body:** `application/json` — Type: `Roblox.LocalizationTables.Api.SetAutolocalizationSettingsForGameRequest`

See [Roblox.LocalizationTables.Api.SetAutolocalizationSettingsForGameRequest](#roblox-localizationtables-api-setautolocalizationsettingsforgamerequest) in Models.

**Request example:**
```json
{
  "isAutolocalizationEnabled": false,
  "isAutomaticEntriesSettingEnabled": false,
  "isAutomaticEntriesDeletionsEnabled": false,
  "shouldUseLocalizationTable": false,
  "shouldUseImageLocalizationTable": false,
  "isAutoLocalizationForImageEnabled": false
}
```

**Responses:**

- `200`: OK → `Roblox.Web.WebAPI.ApiEmptyResponseModel`
- `400`: 14: Invalid game id 61: IsAutomaticEntriesSettingEnabled can only be enabled if IsAutolocalizationEnabled is also enabled.
- `401`: 0: Authorization has been denied for this request.
- `403`: 0: Token Validation Failed 18: You do not have permission to manage this game
- `503`: 17: Feature is disabled

**Response fields** (`Roblox.Web.WebAPI.ApiEmptyResponseModel`)

See [Roblox.Web.WebAPI.ApiEmptyResponseModel](#roblox-web-webapi-apiemptyresponsemodel) in Models.

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 500/minute

**Example:**
```bash
curl -X PATCH -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/legacy-localization-tables/v1/autolocalization/games/{GAMEID}/settings" \
  -H "Content-Type: application/json" \
  -d '{
  "isAutolocalizationEnabled": false,
  "isAutomaticEntriesSettingEnabled": false,
  "isAutomaticEntriesDeletionsEnabled": false,
  "shouldUseLocalizationTable": false,
  "shouldUseImageLocalizationTable": false,
  "isAutoLocalizationForImageEnabled": false
}'
```

### GET /legacy-localization-tables/v1/autolocalization/metadata

Metadata for AutoLocalization Configuration

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `legacy-universe:manage`

**Responses:**

- `200`: OK → `Roblox.LocalizationTables.Api.AutoLocalizationMetadataResponse`
- `401`: 0: Authorization has been denied for this request.

**Response fields** (`Roblox.LocalizationTables.Api.AutoLocalizationMetadataResponse`)

See [Roblox.LocalizationTables.Api.AutoLocalizationMetadataResponse](#roblox-localizationtables-api-autolocalizationmetadataresponse) in Models.

**Response example:**
```json
{
  "isReactVersionEnabledForAutoLocalizationSettings": false,
  "isTabbedUIEnabledForConfigureLocalizationPage": false,
  "isAutomaticTranslationToggleUIEnabled": false,
  "isAutomaticTranslationQuotaUIEnabled": false
}
```

**Error handling:** `401`: Check that your API key/token is valid and not expired. 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 500/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/legacy-localization-tables/v1/autolocalization/metadata"
```

### GET /legacy-localization-tables/v1/localization-table/limits

Get limits for translation table entries operations

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `legacy-universe:manage`

**Responses:**

- `200`: OK → `Roblox.LocalizationTables.Api.GetLimitsResponse`
- `401`: 0: Authorization has been denied for this request.

**Response fields** (`Roblox.LocalizationTables.Api.GetLimitsResponse`)

See [Roblox.LocalizationTables.Api.GetLimitsResponse](#roblox-localizationtables-api-getlimitsresponse) in Models.

**Response example:**
```json
{
  "entryOperationLimits": {
    "maxContextLength": 0,
    "maxKeyLength": 0,
    "maxSourceLength": 0,
    "maxExampleLength": 0,
    "maxGameLocationPathLength": 0
  },
  "tableOperationLimits": {
    "maxEntriesPerUpdate": 0
  }
}
```

**Error handling:** `401`: Check that your API key/token is valid and not expired. 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 500/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/legacy-localization-tables/v1/localization-table/limits"
```

### GET /legacy-localization-tables/v1/localization-table/tables/{tableId}

Get table information by the id of the table.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `legacy-universe:manage`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `tableId` | path | `string` | Yes |  |

**Responses:**

- `200`: OK → `Roblox.LocalizationTables.Api.GetTableResponse`
- `400`: 3: Invalid table id.
- `401`: 0: Authorization has been denied for this request.
- `403`: 2: You do not have permission to get this table.

**Response fields** (`Roblox.LocalizationTables.Api.GetTableResponse`)

See [Roblox.LocalizationTables.Api.GetTableResponse](#roblox-localizationtables-api-gettableresponse) in Models.

**Response example:**
```json
{
  "id": "string",
  "name": "string",
  "ownerType": "User",
  "ownerId": 0,
  "assetId": 0
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 500/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/legacy-localization-tables/v1/localization-table/tables/{TABLEID}"
```

### PATCH /legacy-localization-tables/v1/localization-table/tables/{tableId}

Updates the tables contents based on what is provided.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `legacy-universe:manage`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `tableId` | path | `string` | Yes | The table guid for the table to update. |
| `gameId` | query | `integer` | No | The game id. |

**Request Body:** `application/json` — Type: `Roblox.LocalizationTables.Api.UpdateTableContentsRequest`

See [Roblox.LocalizationTables.Api.UpdateTableContentsRequest](#roblox-localizationtables-api-updatetablecontentsrequest) in Models.

**Request example:**
```json
{
  "name": "string",
  "entries": [
    {
      "identifier": "...",
      "metadata": "...",
      "translations": "...",
      "delete": false
    }
  ]
}
```

**Responses:**

- `200`: OK → `Roblox.LocalizationTables.Api.UpdateTableContentsResponse`
- `400`: 3: Invalid table id. 4: Table does not exist. 10: Maximum entries exceeded. Please keep the number of entries per request below the maximum. 13: Request body can't be null 14: Invalid game id
- `401`: 0: Authorization has been denied for this request.
- `403`: 0: Token Validation Failed 6: You do not have permission to create this table.
- `503`: 17: Feature is disabled

**Response fields** (`Roblox.LocalizationTables.Api.UpdateTableContentsResponse`)

See [Roblox.LocalizationTables.Api.UpdateTableContentsResponse](#roblox-localizationtables-api-updatetablecontentsresponse) in Models.

**Response example:**
```json
{
  "failedEntriesAndTranslations": [
    {
      "error": "...",
      "identifier": "...",
      "metadata": "...",
      "translations": "...",
      "createdTime": "2024-01-01T00:00:00Z"
    }
  ],
  "modifiedEntriesAndTranslations": [
    {
      "identifier": "...",
      "translations": "..."
    }
  ]
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 500/minute

**Example:**
```bash
curl -X PATCH -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/legacy-localization-tables/v1/localization-table/tables/{TABLEID}" \
  -H "Content-Type: application/json" \
  -d '{
  "name": "string",
  "entries": [
    {
      "identifier": "...",
      "metadata": "...",
      "translations": "...",
      "delete": false
    }
  ]
}'
```

### GET /legacy-localization-tables/v1/localization-table/tables/{tableId}/entries

Gets a batch of entries for a table.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `legacy-universe:manage`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `tableId` | path | `string` | Yes |  |
| `cursor` | query | `string` | No | If null, there are no more entries in the table and you've reached the last page. |
| `gameId` | query | `integer` | No |  |
| `entryFormat` | query | `Invalid \| Legacy \| Icu` | No | Valid values: `Invalid`, `Legacy`, `Icu` |

**Responses:**

- `200`: OK → `Roblox.LocalizationTables.Api.GetTableEntriesPagedResponse`
- `400`: 3: Invalid table id. 14: Invalid game id
- `401`: 0: Authorization has been denied for this request.
- `403`: 2: You do not have permission to get this table.

**Response fields** (`Roblox.LocalizationTables.Api.GetTableEntriesPagedResponse`)

See [Roblox.LocalizationTables.Api.GetTableEntriesPagedResponse](#roblox-localizationtables-api-gettableentriespagedresponse) in Models.

**Response example:**
```json
{
  "previousPageCursor": "string",
  "nextPageCursor": "string",
  "data": [
    {
      "identifier": "...",
      "metadata": "...",
      "translations": "...",
      "createdTime": "2024-01-01T00:00:00Z"
    }
  ]
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 500/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/legacy-localization-tables/v1/localization-table/tables/{TABLEID}/entries"
```

### POST /legacy-localization-tables/v1/localization-table/tables/{tableId}/entries/translation-history

Gets the translation history for each entry passed in.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `legacy-universe:manage`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `tableId` | path | `string` | Yes | The entries' tableId. |
| `gameId` | query | `integer` | No | The game id. |

**Request Body:** `application/json` — Type: `Roblox.LocalizationTables.Api.GetTableEntriesTranslationHistoryRequest`

See [Roblox.LocalizationTables.Api.GetTableEntriesTranslationHistoryRequest](#roblox-localizationtables-api-gettableentriestranslationhistoryrequest) in Models.

**Request example:**
```json
{
  "locale": "string",
  "entries": [
    {
      "cursor": "string",
      "identifier": "...",
      "count": 0,
      "sortOrder": "Asc"
    }
  ],
  "sourceType": "Text"
}
```

**Responses:**

- `200`: OK → `Roblox.LocalizationTables.Api.GetTableEntriesTranslationHistoryResponse`
- `400`: 3: Invalid table id. 13: Request body can't be null 14: Invalid game id 16: Entries can't be null or empty 35: The entries provided are invalid 37: Invalid locale code. 38: Invalid entry identifier. 39: Count should be between 1 and the maximum allowed. 45: Invalid exclusive start id.
- `401`: 0: Authorization has been denied for this request.
- `403`: 0: Token Validation Failed 2: You do not have permission to get this table.
- `429`: 24: Too many attempts.Please try again later.
- `503`: 17: Feature is disabled

**Response fields** (`Roblox.LocalizationTables.Api.GetTableEntriesTranslationHistoryResponse`)

See [Roblox.LocalizationTables.Api.GetTableEntriesTranslationHistoryResponse](#roblox-localizationtables-api-gettableentriestranslationhistoryresponse) in Models.

**Response example:**
```json
{
  "tableId": "string",
  "locale": "string",
  "entries": [
    {
      "identifier": "...",
      "history": "...",
      "nextCursor": "string"
    }
  ],
  "failedEntries": [
    {
      "identifier": "...",
      "count": 0,
      "error": "..."
    }
  ]
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. `429`: Retry with exponential backoff (start at 1s). 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 500/minute

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/legacy-localization-tables/v1/localization-table/tables/{TABLEID}/entries/translation-history" \
  -H "Content-Type: application/json" \
  -d '{
  "locale": "string",
  "entries": [
    {
      "cursor": "string",
      "identifier": "...",
      "count": 0,
      "sortOrder": "Asc"
    }
  ],
  "sourceType": "Text"
}'
```

### GET /legacy-localization-tables/v1/localization-table/tables/{tableId}/entry-count

Gets the number of entries in the specified table

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `legacy-universe:manage`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `tableId` | path | `string` | Yes | The table id |
| `gameId` | query | `integer` | No | The game id |
| `entryFormat` | query | `Invalid \| Legacy \| Icu` | No | Valid values: `Invalid`, `Legacy`, `Icu` |

**Responses:**

- `200`: OK → `Roblox.LocalizationTables.Api.GetTableEntryCountResponse`
- `400`: 3: Invalid table id. 14: Invalid game id
- `401`: 0: Authorization has been denied for this request.
- `403`: 2: You do not have permission to get this table.

**Response fields** (`Roblox.LocalizationTables.Api.GetTableEntryCountResponse`)

See [Roblox.LocalizationTables.Api.GetTableEntryCountResponse](#roblox-localizationtables-api-gettableentrycountresponse) in Models.

**Response example:**
```json
{
  "id": "string",
  "entryCount": 0
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 500/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/legacy-localization-tables/v1/localization-table/tables/{TABLEID}/entry-count"
```

## Models

### Roblox.Web.WebAPI.Models.ApiArrayResponse_Roblox.GameInternationalization.Api.GetGameIconResponse_

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `data` | `Roblox.GameInternationalization.Api.GetGameIconResponse[]` | No |  |

### Roblox.GameInternationalization.Api.UpdateThumbnailAltTextRequest

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `thumbnailId` | `integer` | No |  |
| `altText` | `string` | No |  |

### Roblox.GameInternationalization.Api.Models.Response.UploadImageForGameThumbnailResponse

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `mediaAssetId` | `string` | No |  |

### Roblox.GameInternationalization.Api.SortImageIdsRequest

A request model for sorting of image Ids for game thumbnails

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `mediaAssetIds` | `integer[]` | No | List of thumbnail ids in desired order. |

### Roblox.GameInternationalization.Api.GetNameDescriptionHistoryV2Request

A model containing request for getting the translation history of
a content source type's name or description.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `contentId` | `integer` | No |  |
| `contentType` | `string enum (8 values)` | No | The enum representing the type of request while requesting name/description history Values: UniverseDisplayNames, UniverseDisplayDescriptions, BadgeDisplayName, BadgeDisplayDescription, DeveloperProductDisplayName, DeveloperProductDisplayDescription, GamePassDisplayName, GamePassDisplayDescription |
| `languageCode` | `string` | No |  |
| `cursor` | `string` | No |  |
| `count` | `integer` | No |  |
| `sortOrder` | `Asc \| Desc` | No | ['Asc' = 1, 'Desc' = 2] |

### Roblox.GameInternationalization.Api.GetNameDescriptionHistoryResponse

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `history` | `Roblox.GameInternationalization.Api.TranslationHistory[]` | No |  |
| `lastEvaluatedId` | `string` | No |  |

### Roblox.GameInternationalization.Api.UpdateNameDescriptionsRequest

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `data` | `Roblox.GameInternationalization.Api.NameDescription[]` | No |  |

### Roblox.GameInternationalization.Api.UpdateNameDescriptionsResponse

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `successOperations` | `Roblox.GameInternationalization.Api.NameDescription[]` | No |  |
| `failedOperations` | `Roblox.GameInternationalization.Api.FailedNameDescription[]` | No |  |

### Roblox.GameInternationalization.Api.PatchLanguage

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `languageCodeType` | `Language \| Locale` | No | The language code type. |
| `languageCode` | `string` | No | The language code for the language to edit. |
| `delete` | `boolean` | No | An optional field used to indicate whether a language should be deleted from this game's list of supported languages. |

### Roblox.Web.WebAPI.Models.ApiArrayResponse_Roblox.GameInternationalization.Api.LanguageOrLocaleSettings_

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `data` | `Roblox.GameInternationalization.Api.LanguageOrLocaleSettings[]` | No |  |

### Roblox.GameInternationalization.Api.EditAutomaticTranslationStatusForGameAndLanguageResponse

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `gameId` | `integer` | No | The game id. |
| `languageCode` | `string` | No | The language code. |
| `isAutomaticTranslationEnabled` | `boolean` | No | Indicates whether or not automatic translation is currently enabled for the game and language. |

### Roblox.GameInternationalization.Api.EditImageTranslationStatusForGameAndLanguageResponse

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `gameId` | `integer` | No | The game id. |
| `languageCode` | `string` | No | The language code. |
| `isImageTranslationEnabled` | `boolean` | No | Indicates whether image translation is currently enabled for the game and language. |

### Roblox.GameInternationalization.Api.UpdateUniverseDisplayInfoAutomaticTranslationSettingsResponse

A response model for getting the automatic translation allowed status for game information.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `gameId` | `integer` | No | The game id. |
| `languageCode` | `string` | No | The language code. |
| `isUniverseDisplayInfoAutomaticTranslationEnabled` | `boolean` | No | Indicates universeDisplayInformation automatic translation is enabled. |

### Roblox.Web.WebAPI.Models.ApiArrayResponse_Roblox.GameInternationalization.Api.UniverseDisplayInfoAutomaticTranslationSettings_

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `data` | `Roblox.GameInternationalization.Api.UniverseDisplayInfoAutomaticTranslationSettings[]` | No |  |

### Roblox.LocalizationTables.Api.GameAutolocalizationInformationResponse

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `isAutolocalizationEnabled` | `boolean` | No |  |
| `isAutomaticEntriesSettingEnabled` | `boolean` | No |  |
| `isAutomaticEntriesDeletionEnabled` | `boolean` | No |  |
| `shouldUseLocalizationTable` | `boolean` | No |  |
| `autoLocalizationTableId` | `string` | No |  |
| `sourceLanguage` | `string` | No |  |
| `assetId` | `integer` | No |  |
| `shouldUseImageLocalizationTable` | `boolean` | No |  |
| `isAutoLocalizationForImageEnabled` | `boolean` | No |  |

### Roblox.LocalizationTables.Api.SetAutolocalizationSettingsForGameRequest

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `isAutolocalizationEnabled` | `boolean` | No |  |
| `isAutomaticEntriesSettingEnabled` | `boolean` | No |  |
| `isAutomaticEntriesDeletionsEnabled` | `boolean` | No |  |
| `shouldUseLocalizationTable` | `boolean` | No |  |
| `shouldUseImageLocalizationTable` | `boolean` | No |  |
| `isAutoLocalizationForImageEnabled` | `boolean` | No |  |

### Roblox.LocalizationTables.Api.AutoLocalizationMetadataResponse

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `isReactVersionEnabledForAutoLocalizationSettings` | `boolean` | No | Is React Implementation of AutoLocalization Settings Enabled |
| `isTabbedUIEnabledForConfigureLocalizationPage` | `boolean` | No | Is Tabbed UI Enabled for Configure Localization Page |
| `isAutomaticTranslationToggleUIEnabled` | `boolean` | No | Is Toggle UI Enabled for Automatic Translations |
| `isAutomaticTranslationQuotaUIEnabled` | `boolean` | No | Is Quota UI Enabled for Automatic Translations |

### Roblox.LocalizationTables.Api.GetLimitsResponse

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `entryOperationLimits` | `Roblox.LocalizationTables.Api.EntryOperationLimits` | No |  |
| `tableOperationLimits` | `Roblox.LocalizationTables.Api.TableOperationLimits` | No |  |

### Roblox.LocalizationTables.Api.GetTableResponse

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | `string` | No |  |
| `name` | `string` | No |  |
| `ownerType` | `User \| Group` | No | Enum for valid OwnerTypes. |
| `ownerId` | `integer` | No |  |
| `assetId` | `integer` | No |  |

### Roblox.LocalizationTables.Api.UpdateTableContentsRequest

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `name` | `string` | No |  |
| `entries` | `Roblox.LocalizationTables.Api.PatchEntry[]` | No |  |

### Roblox.LocalizationTables.Api.UpdateTableContentsResponse

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `failedEntriesAndTranslations` | `Roblox.LocalizationTables.Api.FailedEntry[]` | No |  |
| `modifiedEntriesAndTranslations` | `Roblox.LocalizationTables.Api.ModifiedEntry[]` | No |  |

### Roblox.LocalizationTables.Api.GetTableEntriesPagedResponse

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `previousPageCursor` | `string` | No |  |
| `nextPageCursor` | `string` | No |  |
| `data` | `Roblox.LocalizationTables.Api.Entry[]` | No |  |

### Roblox.LocalizationTables.Api.GetTableEntriesTranslationHistoryRequest

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `locale` | `string` | No |  |
| `entries` | `Roblox.LocalizationTables.Api.CursorEntryIdentifier[]` | No |  |
| `sourceType` | `Invalid \| Text \| AssetImage` | No |  |

### Roblox.LocalizationTables.Api.GetTableEntriesTranslationHistoryResponse

A response model for GetTableEntriesTranslationHistory.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `tableId` | `string` | No | The entries' tableId. |
| `locale` | `string` | No | The locale of the translations. |
| `entries` | `Roblox.LocalizationTables.Api.EntryTranslationHistoryPaged[]` | No | The entries with their identifier, translation history, and next cursor. |
| `failedEntries` | `Roblox.LocalizationTables.Api.FailedEntryTranslationHistoryPaged[]` | No | The failed entries. |

### Roblox.LocalizationTables.Api.GetTableEntryCountResponse

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | `string` | No |  |
| `entryCount` | `integer` | No |  |

### Roblox.LocalizationTables.Api.EntryTranslationHistoryPaged

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `identifier` | `Roblox.LocalizationTables.Api.EntryIdentifier` | No |  |
| `history` | `Roblox.LocalizationTables.Api.TranslationHistory[]` | No | A batch of TranslationHistory for the given entry identifier. |
| `nextCursor` | `string` | No | The cursor to send up on the next request if more history data is required. |

### Roblox.LocalizationTables.Api.FailedEntryTranslationHistoryPaged

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `identifier` | `Roblox.LocalizationTables.Api.EntryIdentifier` | No |  |
| `count` | `integer` | No |  |
| `error` | `Roblox.LocalizationTables.Api.Error` | No |  |

### Roblox.LocalizationTables.Api.EntryIdentifier

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `key` | `string` | No |  |
| `context` | `string` | No |  |
| `source` | `string` | No |  |
| `entryFormat` | `Invalid \| Legacy \| Icu` | No |  |

### Roblox.LocalizationTables.Api.Error

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `errorCode` | `integer` | No |  |
| `errorMessage` | `string` | No |  |

### Roblox.LocalizationTables.Api.TranslationHistory

A model containing a translation, translator, and translation time.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `translationText` | `string` | No | The translation provided by the translator. |
| `translator` | `Roblox.LocalizationTables.Api.Translator` | No |  |
| `created` | `string` | No | The time the translation was provided. |

### Roblox.LocalizationTables.Api.Translator

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | `integer` | No |  |
| `agentType` | `User \| Automation` | No | ['User' = 0, 'Automation' = 1] |

### Roblox.LocalizationTables.Api.CursorEntryIdentifier

A model that contains an entry identifier and an associated cursor for paged lookups.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `cursor` | `string` | No | The location to begin our query. |
| `identifier` | `Roblox.LocalizationTables.Api.EntryIdentifier` | No |  |
| `count` | `integer` | No | The translation history count to get. |
| `sortOrder` | `Asc \| Desc` | No | In which order the data is sorted. |

### Roblox.LocalizationTables.Api.Entry

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `identifier` | `Roblox.LocalizationTables.Api.EntryIdentifier` | No |  |
| `metadata` | `Roblox.LocalizationTables.Api.EntryMetadata` | No |  |
| `translations` | `Roblox.LocalizationTables.Api.Translation[]` | No |  |
| `createdTime` | `string` | No |  |

### Roblox.LocalizationTables.Api.EntryMetadata

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `example` | `string` | No |  |
| `gameLocations` | `Roblox.InGameContentTables.Client.GameLocation[]` | No |  |
| `entryFormat` | `Invalid \| Legacy \| Icu` | No |  |

### Roblox.LocalizationTables.Api.Translation

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `locale` | `string` | No |  |
| `translationText` | `string` | No |  |
| `translator` | `Roblox.LocalizationTables.Api.Translator` | No |  |
| `updatedTime` | `string` | No |  |
| `feedbackCount` | `integer` | No |  |

### Roblox.InGameContentTables.Client.GameLocation

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `path` | `string` | No |  |

### Roblox.LocalizationTables.Api.FailedEntry

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `error` | `Roblox.LocalizationTables.Api.Error` | No |  |
| `identifier` | `Roblox.LocalizationTables.Api.EntryIdentifier` | No |  |
| `metadata` | `Roblox.LocalizationTables.Api.EntryMetadata` | No |  |
| `translations` | `Roblox.LocalizationTables.Api.Translation[]` | No |  |
| `createdTime` | `string` | No |  |

### Roblox.LocalizationTables.Api.ModifiedEntry

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `identifier` | `Roblox.LocalizationTables.Api.EntryIdentifier` | No |  |
| `translations` | `Roblox.LocalizationTables.Api.Translation[]` | No |  |

### Roblox.LocalizationTables.Api.PatchEntry

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `identifier` | `Roblox.LocalizationTables.Api.EntryIdentifier` | No |  |
| `metadata` | `Roblox.LocalizationTables.Api.EntryMetadata` | No |  |
| `translations` | `Roblox.LocalizationTables.Api.PatchTranslation[]` | No |  |
| `delete` | `boolean` | No |  |

### Roblox.LocalizationTables.Api.PatchTranslation

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `locale` | `string` | No |  |
| `translationText` | `string` | No |  |
| `delete` | `boolean` | No |  |
| `changeAgent` | `Roblox.Localizationtables.Localizationtables.V1.ChangeAgent` | No |  |
| `updatedTime` | `string` | No |  |

### Roblox.Localizationtables.Localizationtables.V1.ChangeAgent

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `ChangeAgentType` | `Invalid \| User \| Automation \| Default` | No | ['Invalid' = 0, 'User' = 1, 'Automation' = 2, 'Default' = 3] |
| `Id` | `string` | No |  |
| `OptionalIdCase` | `None \| Id` | Output only | ['None' = 0, 'Id' = 2] |

### Roblox.LocalizationTables.Api.EntryOperationLimits

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `maxContextLength` | `integer` | No | Maximum character limit for entry context |
| `maxKeyLength` | `integer` | No | Maximum character limit for entry key |
| `maxSourceLength` | `integer` | No | Maximum character limit for entry source text |
| `maxExampleLength` | `integer` | No | Maximum character limit for entry example |
| `maxGameLocationPathLength` | `integer` | No | Maximum character limit for game location path |

### Roblox.LocalizationTables.Api.TableOperationLimits

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `maxEntriesPerUpdate` | `integer` | No | Maximum number of entries for a patch request |

### Roblox.GameInternationalization.Api.UniverseDisplayInfoAutomaticTranslationSettings

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `languageCode` | `string` | No | The language code. |
| `isUniverseDisplayInfoAutomaticTranslationEnabled` | `boolean` | No | Indicates whether or not automatic translation is currently enabled for Game and Place Information for a game and language. |

### Roblox.GameInternationalization.Api.LanguageOrLocaleSettings

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `languageCodeType` | `Language \| Locale` | No | The language code type. |
| `languageCode` | `string` | No | The language code. |
| `isAutomaticTranslationEnabled` | `boolean` | No | Indicates whether or not automatic translation is currently enabled for the game and language. |
| `isImageTranslationEnabled` | `boolean` | No | Indicates whether image translation is currently enabled for the game and language. |

### Roblox.GameInternationalization.Api.NameDescription

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `name` | `string` | No |  |
| `description` | `string` | No |  |
| `updateType` | `Invalid \| Name \| Description` | No |  |
| `languageCode` | `string` | No |  |

### Roblox.GameInternationalization.Api.FailedNameDescription

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `languageCode` | `string` | No |  |
| `errorCode` | `integer` | No |  |

### Roblox.GameInternationalization.Api.TranslationHistory

A model containing a translation, translator, and translation time.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `translationText` | `string` | No | The translation provided by the translator. |
| `translator` | `Roblox.GameInternationalization.Api.Translator` | No |  |
| `created` | `string` | No | The time the translation was provided. |

### Roblox.GameInternationalization.Api.Translator

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | `integer` | No |  |
| `agentType` | `User \| Automation` | No | ['User' = 0, 'Automation' = 1] |

### Roblox.GameInternationalization.Api.GetGameIconResponse

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `imageId` | `string` | No |  |
| `imageUrl` | `string` | No |  |
| `state` | `Approved \| PendingReview \| UnAvailable \| Rejected \| Error` | No | Enum for image status. |
| `languageCode` | `string` | No |  |