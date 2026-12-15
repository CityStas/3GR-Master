---
name: "Badges"
last_updated: 2026-12-14T17:58:11Z
type: feature
api_base_url: "https://apis.roblox.com"
endpoints: 10
legacy_endpoints: 24
auth: [api-key, oauth2, cookie]
description: "Create and manage experience badges to recognize player achievements"
---

# Badges

Create and manage experience badges to recognize player achievements. [Create](#post_legacy_badges_v1_universes__universeId__badges) and [update](#patch_legacy_badges_v1_badges__badgeId_) badges with custom icons, and [track which badges users have earned](#badges_get_v1_users__userId__badges_awarded_dates) and when they were awarded.

Badge ordering: [reorder badges](#badges_patch_v1_universes__universeId__badges) and [check whether reordering is available](#badges_get_v1_universes__universeId__badges_is_authorized_to_reorder) for an experience.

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

Every endpoint in this feature. Endpoints marked *(legacy page)* are deprecated, have a recommended replacement, are served from a legacy domain instead of the base URL, or accept only cookie authentication. They are documented on [Badges (legacy)](/docs/cloud/reference/features/badges-legacy.md).

- PATCH /legacy-badges/v1/badges/{badgeId} — Updates badge configuration.
- POST /legacy-badges/v1/universes/{universeId}/badges — Creates a new badge.
- PATCH /legacy-game-internationalization/v1/badges/{badgeId}/description/language-codes/{languageCode} — Update localized description of a badge
- GET /legacy-game-internationalization/v1/badges/{badgeId}/icons — Get all icons for a badge
- POST /legacy-game-internationalization/v1/badges/{badgeId}/icons/language-codes/{languageCode} — Update a badge's localized icon
- DELETE /legacy-game-internationalization/v1/badges/{badgeId}/icons/language-codes/{languageCode} — Delete a localized icon from a badge
- GET /legacy-game-internationalization/v1/badges/{badgeId}/name-description — Get all names and descriptions of a badge
- PATCH /legacy-game-internationalization/v1/badges/{badgeId}/name-description/language-codes/{languageCode} — Update localized name and description of a badge
- DELETE /legacy-game-internationalization/v1/badges/{badgeId}/name-description/language-codes/{languageCode} — Delete localized name and description of a badge
- PATCH /legacy-game-internationalization/v1/badges/{badgeId}/name/language-codes/{languageCode} — Update localized name of a badge
- GET badges.roblox.com/v1/badges/{badgeId} — Gets badge information by the badge Id. *(legacy page)*
- PATCH badges.roblox.com/v1/badges/{badgeId} — Updates badge configuration. *(legacy page, use `PATCH https://apis.roblox.com/legacy-badges/v1/badges/{badgeId}`)*
- PATCH gameinternationalization.roblox.com/v1/badges/{badgeId}/description/language-codes/{languageCode} — Update localized description of a badge *(legacy page, use `PATCH https://apis.roblox.com/legacy-game-internationalization/v1/badges/{badgeId}/description/language-codes/{languageCode}`)*
- GET gameinternationalization.roblox.com/v1/badges/{badgeId}/icons — Get all icons for a badge *(legacy page, use `GET https://apis.roblox.com/legacy-game-internationalization/v1/badges/{badgeId}/icons`)*
- POST gameinternationalization.roblox.com/v1/badges/{badgeId}/icons/language-codes/{languageCode} — Update a badge's localized icon *(legacy page, use `POST https://apis.roblox.com/legacy-game-internationalization/v1/badges/{badgeId}/icons/language-codes/{languageCode}`)*
- DELETE gameinternationalization.roblox.com/v1/badges/{badgeId}/icons/language-codes/{languageCode} — Delete a localized icon from a badge *(legacy page, use `DELETE https://apis.roblox.com/legacy-game-internationalization/v1/badges/{badgeId}/icons/language-codes/{languageCode}`)*
- GET gameinternationalization.roblox.com/v1/badges/{badgeId}/name-description — Get all names and descriptions of a badge *(legacy page, use `GET https://apis.roblox.com/legacy-game-internationalization/v1/badges/{badgeId}/name-description`)*
- PATCH gameinternationalization.roblox.com/v1/badges/{badgeId}/name-description/language-codes/{languageCode} — Update localized name and description of a badge *(legacy page, use `PATCH https://apis.roblox.com/legacy-game-internationalization/v1/badges/{badgeId}/name-description/language-codes/{languageCode}`)*
- DELETE gameinternationalization.roblox.com/v1/badges/{badgeId}/name-description/language-codes/{languageCode} — Delete localized name and description of a badge *(legacy page, use `DELETE https://apis.roblox.com/legacy-game-internationalization/v1/badges/{badgeId}/name-description/language-codes/{languageCode}`)*
- PATCH gameinternationalization.roblox.com/v1/badges/{badgeId}/name/language-codes/{languageCode} — Update localized name of a badge *(legacy page, use `PATCH https://apis.roblox.com/legacy-game-internationalization/v1/badges/{badgeId}/name/language-codes/{languageCode}`)*
- GET thumbnails.roblox.com/v1/badges/icons — Thumbnails badge icons. *(legacy page)*
- GET badges.roblox.com/v1/badges/metadata — Gets metadata about the badges system. *(legacy page)*
- GET badges.roblox.com/v1/universes/{universeId}/badges — Gets badges by their awarding game. *(legacy page)*
- POST badges.roblox.com/v1/universes/{universeId}/badges — Creates a new badge. *(legacy page, use `POST https://apis.roblox.com/legacy-badges/v1/universes/{universeId}/badges`)*
- PATCH badges.roblox.com/v1/universes/{universeId}/badges — Updates the order of a set of badges. *(legacy page)*
- GET badges.roblox.com/v1/universes/{universeId}/badges/is-authorized-to-reorder — Returns whether the requesting user is authorized to reorder badges for the given universe. *(legacy page)*
- GET badges.roblox.com/v1/universes/{universeId}/free-badges-quota — Gets the number of free badges left for the current UTC day by their awarding game. *(legacy page)*
- DELETE badges.roblox.com/v1/user/badges/{badgeId} — Removes a badge from the authenticated user. *(legacy page)*
- GET badges.roblox.com/v1/users/{userId}/badges — Gets a list of badges a user has been awarded. *(legacy page, use `GET https://apis.roblox.com/cloud/v2/users/{user_id}/inventory-items`)*
- GET badges.roblox.com/v1/users/{userId}/badges/{badgeId}/awarded-date — Gets timestamp for when a single badge was awarded to a user. *(legacy page, use `GET https://apis.roblox.com/cloud/v2/users/{user_id}/inventory-items`)*
- GET badges.roblox.com/v1/users/{userId}/badges/awarded-dates — Gets timestamps for when badges were awarded to a user. *(legacy page, use `GET https://apis.roblox.com/cloud/v2/users/{user_id}/inventory-items`)*
- GET badges.roblox.com/v3/users/{userId}/badges — Gets a list of badges a user has been awarded. *(legacy page, use `GET https://apis.roblox.com/cloud/v2/users/{userId}/inventory-items`)*
- GET badges.roblox.com/v3/users/{userId}/badges/{badgeId}/awarded-date — Gets timestamp for when a single badge was awarded to a user. *(legacy page, use `GET https://apis.roblox.com/cloud/v2/users/{userId}/inventory-items`)*
- GET badges.roblox.com/v3/users/{userId}/badges/awarded-dates — Gets timestamps for when badges were awarded to a user. *(legacy page, use `GET https://apis.roblox.com/cloud/v2/users/{userId}/inventory-items`)*

## Endpoints

### PATCH /legacy-badges/v1/badges/{badgeId}

Updates badge configuration.

Managers may change enabled state, name, and description when authorized for the badge.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `legacy-universe.badge:write`, `legacy-universe.badge:manage-and-spend-robux`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `badgeId` | path | `integer` | Yes | The badge Id. |

**Request Body:** `application/json` — Type: `Roblox.Badges.Api.UpdateBadgeRequest`

See [Roblox.Badges.Api.UpdateBadgeRequest](#roblox-badges-api-updatebadgerequest) in Models.

**Request example:**
```json
{
  "name": "string",
  "description": "string",
  "enabled": false
}
```

**Responses:**

- `200`: OK → `Roblox.Web.WebAPI.ApiEmptyResponseModel`
- `400`: 6: Text moderated. 14: Invalid badge name. 15: Invalid badge description.
- `401`: 0: Authorization has been denied for this request.
- `403`: 0: Token Validation Failed 2: You do not have permission to manage this badge.
- `404`: 1: Badge is invalid or does not exist. 3: The game is invalid or does not exist.

**Response fields** (`Roblox.Web.WebAPI.ApiEmptyResponseModel`)

See [Roblox.Web.WebAPI.ApiEmptyResponseModel](#roblox-web-webapi-apiemptyresponsemodel) in Models.

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. `404`: Check the ID format and the path. The resource may not exist. 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 500/minute

**Example:**
```bash
curl -X PATCH -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/legacy-badges/v1/badges/{BADGEID}" \
  -H "Content-Type: application/json" \
  -d '{
  "name": "string",
  "description": "string",
  "enabled": false
}'
```

### POST /legacy-badges/v1/universes/{universeId}/badges

Creates a new badge.

Charges the selected payment source and creates the badge under the universe's root place.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `legacy-universe.badge:manage-and-spend-robux`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universeId` | path | `integer` | Yes | The ID of the universe to create the badge for. |

**Request Body:** `multipart/form-data` — Type: `object`

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `name` | `string` | No | The badge name. |
| `description` | `string` | No | The badge description. |
| `paymentSourceType` | `1 \| 2` | No | Whether or not to pay for the badge with user funds, or group funds. |
| `files` | `string` | No | The badge icon. Optional: when omitted and a curated default badge icon is configured on the service, the badge is created with that default icon. When provided, exactly one file must be supplied. |
| `expectedCost` | `integer` | No | User expected cost of a badge. |
| `isActive` | `boolean` | No | Whether or not the badge should be created in the active state. |
| `idempotencyKey` | `string` | No | The client's key for this create attempt. Optional; when passed it must be a UUID. A resend with the same key is not charged again. It fails rather than returning the first badge, so check whether the first create succeeded before retrying with a new key. |

Send each property as its own form field, not as a JSON body. A JSON body can fail with 415. Upload `files` as a file. See the curl **Example** below.

**Responses:**

- `200`: OK → `Roblox.Web.Responses.Badges.BadgeResponseV2`
- `400`: 11: The badge icon is invalid. 14: Invalid badge name. 15: Invalid badge description. 16: Payment source is invalid. 18: Expected badge cost is different from the actual badge cost. 29: The request is missing or contains invalid form data. 30: The idempotency key must be a UUID.
- `401`: 0: Authorization has been denied for this request.
- `403`: 0: Token Validation Failed 6: Text moderated. 12: You do not have permission to manage this game's badges. 17: Insufficient funds. 28: You do not have permission to spend this group's funds.
- `404`: 3: The game is invalid or does not exist.
- `429`: 13: Too many requests, try again later.

**Response fields** (`Roblox.Web.Responses.Badges.BadgeResponseV2`)

See [Roblox.Web.Responses.Badges.BadgeResponseV2](#roblox-web-responses-badges-badgeresponsev2) in Models.

**Response example:**
```json
{
  "id": 0,
  "name": "string",
  "description": "string",
  "displayName": "string",
  "displayDescription": "string",
  "enabled": false,
  "iconImageId": 0,
  "displayIconImageId": 0,
  "awarder": {
    "id": 0,
    "type": 1,
    "name": "string"
  },
  "statistics": {
    "pastDayAwardedCount": 0,
    "awardedCount": 0,
    "winRatePercentage": 0
  },
  "created": "2024-01-01T00:00:00Z",
  "updated": "2024-01-01T00:00:00Z"
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. `404`: Check the ID format and the path. The resource may not exist. `429`: Retry with exponential backoff (start at 1s). 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 500/minute

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/legacy-badges/v1/universes/{UNIVERSEID}/badges" \
  -F "name=string" \
  -F "description=string" \
  -F "paymentSourceType=1" \
  -F "files=@file.bin;type=application/octet-stream" \
  -F "expectedCost=0" \
  -F "isActive=false" \
  -F "idempotencyKey=string"
```

### PATCH /legacy-game-internationalization/v1/badges/{badgeId}/description/language-codes/{languageCode}

Update localized description of a badge

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `legacy-badge:manage`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `badgeId` | path | `integer` | Yes | The badge id |
| `languageCode` | path | `string` | Yes | The language code of the description to update |

**Request Body:** `application/json` — Type: `Roblox.GameInternationalization.Api.UpdateBadgeDescriptionRequest`

See [Roblox.GameInternationalization.Api.UpdateBadgeDescriptionRequest](#roblox-gameinternationalization-api-updatebadgedescriptionrequest) in Models.

**Request example:**
```json
{
  "description": "string"
}
```

**Responses:**

- `200`: OK → `Roblox.GameInternationalization.Api.UpdateBadgeDescriptionResponse`
- `400`: 13: Request body can't be null 19: New name is null or whitespaces or new name/description is too long 20: New name or description is moderated 22: Invalid language code 26: You can't update translations for source language 53: Language is not supported for the game. 62: Invalid game badge id
- `401`: 0: Authorization has been denied for this request.
- `403`: 0: Token Validation Failed 18: You do not have permission to manage this game
- `500`: 0: An unknown error occurred.
- `503`: 17: Feature is disabled

**Response fields** (`Roblox.GameInternationalization.Api.UpdateBadgeDescriptionResponse`)

See [Roblox.GameInternationalization.Api.UpdateBadgeDescriptionResponse](#roblox-gameinternationalization-api-updatebadgedescriptionresponse) in Models.

**Response example:**
```json
{
  "description": "string"
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 500/minute

**Example:**
```bash
curl -X PATCH -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/legacy-game-internationalization/v1/badges/{BADGEID}/description/language-codes/{LANGUAGECODE}" \
  -H "Content-Type: application/json" \
  -d '{
  "description": "string"
}'
```

### GET /legacy-game-internationalization/v1/badges/{badgeId}/icons

Get all icons for a badge

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `legacy-badge:manage`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `badgeId` | path | `integer` | Yes | The id of the badge |
| `width` | query | `integer` | No | The width of the icon to request |
| `height` | query | `integer` | No | The height of the icon to request |

**Responses:**

- `200`: OK → `Roblox.Web.WebAPI.Models.ApiArrayResponse_Roblox.GameInternationalization.Api.GetBadgeIconResponse_`
- `400`: 52: Image dimensions are invalid 62: Invalid game badge id
- `401`: 0: Authorization has been denied for this request.
- `500`: 0: An unknown error occurred.
- `503`: 17: Feature is disabled

**Response fields** (`Roblox.Web.WebAPI.Models.ApiArrayResponse_Roblox.GameInternationalization.Api.GetBadgeIconResponse_`)

See [Roblox.Web.WebAPI.Models.ApiArrayResponse_Roblox.GameInternationalization.Api.GetBadgeIconResponse_](#roblox-web-webapi-models-apiarrayresponse-roblox-gameinternationalization-api-getbadgeiconresponse-) in Models.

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

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 500/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/legacy-game-internationalization/v1/badges/{BADGEID}/icons"
```

### POST /legacy-game-internationalization/v1/badges/{badgeId}/icons/language-codes/{languageCode}

Update a badge's localized icon

Cannot update the experience's source language.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `legacy-badge:manage`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `badgeId` | path | `integer` | Yes | The id of the badge |
| `languageCode` | path | `string` | Yes | The language code of the localized icon to update |

**Request Body:** `multipart/form-data` — Type: `object`

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `Files` | `string` | No |  |

Send each property as its own form field, not as a JSON body. A JSON body can fail with 415. Upload `Files` as a file. See the curl **Example** below.

**Responses:**

- `200`: OK → `Roblox.Web.WebAPI.ApiEmptyResponseModel`
- `400`: 22: Invalid language code 26: You can't update translations for source language 45: File uploaded does not match known image format 46: File not present in request 53: Language is not supported for the game. 62: Invalid game badge id 91: FileTooLarge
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
  "https://apis.roblox.com/legacy-game-internationalization/v1/badges/{BADGEID}/icons/language-codes/{LANGUAGECODE}" \
  -F "Files=@file.bin;type=application/octet-stream"
```

### DELETE /legacy-game-internationalization/v1/badges/{badgeId}/icons/language-codes/{languageCode}

Delete a localized icon from a badge

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `legacy-badge:manage`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `badgeId` | path | `integer` | Yes | The id of the badge |
| `languageCode` | path | `string` | Yes | The language code of the localized icon to delete |

**Responses:**

- `200`: OK → `Roblox.Web.WebAPI.ApiEmptyResponseModel`
- `400`: 22: Invalid language code 23: You can't delete translations for source language 53: Language is not supported for the game. 62: Invalid game badge id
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
  "https://apis.roblox.com/legacy-game-internationalization/v1/badges/{BADGEID}/icons/language-codes/{LANGUAGECODE}"
```

### GET /legacy-game-internationalization/v1/badges/{badgeId}/name-description

Get all names and descriptions of a badge

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `legacy-badge:manage`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `badgeId` | path | `integer` | Yes | The badge id |

**Responses:**

- `200`: OK → `Roblox.Web.WebAPI.Models.ApiArrayResponse_Roblox.GameInternationalization.Api.NameDescription_`
- `400`: 62: Invalid game badge id
- `401`: 0: Authorization has been denied for this request.
- `503`: 17: Feature is disabled

**Response fields** (`Roblox.Web.WebAPI.Models.ApiArrayResponse_Roblox.GameInternationalization.Api.NameDescription_`)

See [Roblox.Web.WebAPI.Models.ApiArrayResponse_Roblox.GameInternationalization.Api.NameDescription_](#roblox-web-webapi-models-apiarrayresponse-roblox-gameinternationalization-api-namedescription-) in Models.

**Response example:**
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

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 500/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/legacy-game-internationalization/v1/badges/{BADGEID}/name-description"
```

### PATCH /legacy-game-internationalization/v1/badges/{badgeId}/name-description/language-codes/{languageCode}

Update localized name and description of a badge

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `legacy-badge:manage`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `badgeId` | path | `integer` | Yes | The badge id |
| `languageCode` | path | `string` | Yes | The language code of the name and description to Update |

**Request Body:** `application/json` — Type: `Roblox.GameInternationalization.Api.UpdateBadgeNameDescriptionRequest`

See [Roblox.GameInternationalization.Api.UpdateBadgeNameDescriptionRequest](#roblox-gameinternationalization-api-updatebadgenamedescriptionrequest) in Models.

**Request example:**
```json
{
  "name": "string",
  "description": "string"
}
```

**Responses:**

- `200`: OK → `Roblox.GameInternationalization.Api.UpdateBadgeNameDescriptionResponse`
- `400`: 13: Request body can't be null 19: New name is null or whitespaces or new name/description is too long 20: New name or description is moderated 22: Invalid language code 26: You can't update translations for source language 53: Language is not supported for the game. 62: Invalid game badge id
- `401`: 0: Authorization has been denied for this request.
- `403`: 0: Token Validation Failed 18: You do not have permission to manage this game
- `500`: 0: An unknown error occurred.
- `503`: 17: Feature is disabled

**Response fields** (`Roblox.GameInternationalization.Api.UpdateBadgeNameDescriptionResponse`)

See [Roblox.GameInternationalization.Api.UpdateBadgeNameDescriptionResponse](#roblox-gameinternationalization-api-updatebadgenamedescriptionresponse) in Models.

**Response example:**
```json
{
  "name": "string",
  "description": "string"
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 500/minute

**Example:**
```bash
curl -X PATCH -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/legacy-game-internationalization/v1/badges/{BADGEID}/name-description/language-codes/{LANGUAGECODE}" \
  -H "Content-Type: application/json" \
  -d '{
  "name": "string",
  "description": "string"
}'
```

### DELETE /legacy-game-internationalization/v1/badges/{badgeId}/name-description/language-codes/{languageCode}

Delete localized name and description of a badge

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `legacy-badge:manage`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `badgeId` | path | `integer` | Yes | The badge id |
| `languageCode` | path | `string` | Yes | The language code of the name and description to delete |

**Responses:**

- `200`: OK → `Roblox.Web.WebAPI.ApiEmptyResponseModel`
- `400`: 22: Invalid language code 23: You can't delete translations for source language 53: Language is not supported for the game. 62: Invalid game badge id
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
  "https://apis.roblox.com/legacy-game-internationalization/v1/badges/{BADGEID}/name-description/language-codes/{LANGUAGECODE}"
```

### PATCH /legacy-game-internationalization/v1/badges/{badgeId}/name/language-codes/{languageCode}

Update localized name of a badge

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `legacy-badge:manage`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `badgeId` | path | `integer` | Yes | The badge id |
| `languageCode` | path | `string` | Yes | The language code of the name to update |

**Request Body:** `application/json` — Type: `Roblox.GameInternationalization.Api.UpdateBadgeNameRequest`

See [Roblox.GameInternationalization.Api.UpdateBadgeNameRequest](#roblox-gameinternationalization-api-updatebadgenamerequest) in Models.

**Request example:**
```json
{
  "name": "string"
}
```

**Responses:**

- `200`: OK → `Roblox.GameInternationalization.Api.UpdateBadgeNameResponse`
- `400`: 13: Request body can't be null 19: New name is null or whitespaces or new name/description is too long 20: New name or description is moderated 22: Invalid language code 26: You can't update translations for source language 53: Language is not supported for the game. 62: Invalid game badge id
- `401`: 0: Authorization has been denied for this request.
- `403`: 0: Token Validation Failed 18: You do not have permission to manage this game
- `500`: 0: An unknown error occurred.
- `503`: 17: Feature is disabled

**Response fields** (`Roblox.GameInternationalization.Api.UpdateBadgeNameResponse`)

See [Roblox.GameInternationalization.Api.UpdateBadgeNameResponse](#roblox-gameinternationalization-api-updatebadgenameresponse) in Models.

**Response example:**
```json
{
  "name": "string"
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 500/minute

**Example:**
```bash
curl -X PATCH -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/legacy-game-internationalization/v1/badges/{BADGEID}/name/language-codes/{LANGUAGECODE}" \
  -H "Content-Type: application/json" \
  -d '{
  "name": "string"
}'
```

## Models

### Roblox.Badges.Api.UpdateBadgeRequest

A request model used for updating badge information.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `name` | `string` | No | The new badge name. |
| `description` | `string` | No | The new badge description. |
| `enabled` | `boolean` | No | The new enabled state of the badge. |

### Roblox.Web.Responses.Badges.BadgeResponseV2

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | `integer` | No |  |
| `name` | `string` | No |  |
| `description` | `string` | No |  |
| `displayName` | `string` | No |  |
| `displayDescription` | `string` | No |  |
| `enabled` | `boolean` | No |  |
| `iconImageId` | `integer` | No |  |
| `displayIconImageId` | `integer` | No |  |
| `awarder` | `Roblox.Web.Responses.RelatedEntityTypeResponse_Roblox.Platform.Badges.BadgeAwarderType_` | No |  |
| `statistics` | `Roblox.Web.Responses.Badges.BadgeAwardStatisticsResponse` | No |  |
| `created` | `string` | No |  |
| `updated` | `string` | No |  |

### Roblox.GameInternationalization.Api.UpdateBadgeDescriptionRequest

A request model for updating badge description

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `description` | `string` | No | Badge description |

### Roblox.GameInternationalization.Api.UpdateBadgeDescriptionResponse

A response model for updating badge description

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `description` | `string` | No | Badge description saved |

### Roblox.Web.WebAPI.Models.ApiArrayResponse_Roblox.GameInternationalization.Api.GetBadgeIconResponse_

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `data` | `Roblox.GameInternationalization.Api.GetBadgeIconResponse[]` | No |  |

### Roblox.Web.WebAPI.Models.ApiArrayResponse_Roblox.GameInternationalization.Api.NameDescription_

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `data` | `Roblox.GameInternationalization.Api.NameDescription[]` | No |  |

### Roblox.GameInternationalization.Api.UpdateBadgeNameDescriptionRequest

A request model for updating badge name and description

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `name` | `string` | No | Badge name |
| `description` | `string` | No | Badge description |

### Roblox.GameInternationalization.Api.UpdateBadgeNameDescriptionResponse

A response model for updating badge name and description

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `name` | `string` | No | Badge name saved |
| `description` | `string` | No | Badge description saved |

### Roblox.GameInternationalization.Api.UpdateBadgeNameRequest

A request model for updating badge name

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `name` | `string` | No | Badge name |

### Roblox.GameInternationalization.Api.UpdateBadgeNameResponse

A response model for updating badge name

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `name` | `string` | No | Badge name saved |

### Roblox.GameInternationalization.Api.NameDescription

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `name` | `string` | No |  |
| `description` | `string` | No |  |
| `updateType` | `Invalid \| Name \| Description` | No |  |
| `languageCode` | `string` | No |  |

### Roblox.GameInternationalization.Api.GetBadgeIconResponse

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `imageId` | `string` | No |  |
| `imageUrl` | `string` | No |  |
| `state` | `Approved \| PendingReview \| UnAvailable \| Rejected \| Error` | No | Enum for image status. |
| `languageCode` | `string` | No |  |

### Roblox.Web.Responses.RelatedEntityTypeResponse_Roblox.Platform.Badges.BadgeAwarderType_

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | `integer` | No |  |
| `type` | `1` | No | ['Place' = 1] |
| `name` | `string` | No |  |

### Roblox.Web.Responses.Badges.BadgeAwardStatisticsResponse

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `pastDayAwardedCount` | `integer` | No |  |
| `awardedCount` | `integer` | No |  |
| `winRatePercentage` | `number` | No |  |