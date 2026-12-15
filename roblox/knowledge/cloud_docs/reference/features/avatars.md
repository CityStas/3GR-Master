---
name: "Avatars"
last_updated: 2026-12-14T17:58:11Z
type: feature
api_base_url: "https://apis.roblox.com"
endpoints: 15
legacy_endpoints: 37
auth: [api-key, oauth2, cookie]
description: "Customize user avatars and manage outfits programmatically, including [retrieving a user's avatar configuration](#avatar_get_v4_avatar_users__userId_), body colors, scales, [thumbnail generation](#Cloud_GenerateUserThumbnail), and [thumbnail generation operation retrieval](#Cloud_GetUserThumbnailGenerationOperation)"
---

# Avatars

Customize user avatars and manage outfits programmatically, including [retrieving a user's avatar configuration](#avatar_get_v4_avatar_users__userId_), body colors, scales, [thumbnail generation](#Cloud_GenerateUserThumbnail), and [thumbnail generation operation retrieval](#Cloud_GetUserThumbnailGenerationOperation).

Looks: [preview](#Look_PreviewLook) or [create](#Look_CreateLook) an avatar or makeup look, [retrieve it](#LookV2_GetLookDetailV2) or [the look made from an outfit](#LookV2_GetLookDetailByOutfitIdV2), and [update](#Look_UpdateLook) or [delete](#Look_DeleteAvatar) it.

Pinned outfits: [get a user's pinned outfit](#avatar_get_v4_outfits_pinned_outfit), [pin an outfit](#avatar_put_v4_outfits_pin), or [remove a pinned outfit](#avatar_delete_v4_outfits_pin) for an experience.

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

Every endpoint in this feature. Endpoints marked *(legacy page)* are deprecated, have a recommended replacement, are served from a legacy domain instead of the base URL, or accept only cookie authentication. They are documented on [Avatars (legacy)](/docs/cloud/reference/features/avatars-legacy.md).

- GET /cloud/v2/users/{user_id}:generateThumbnail — Generate User Thumbnail
- GET /cloud/v2/users/{user_id}/operations/{operation_id} — Get User Thumbnail Generation Operation
- GET /look-api/v1/groups/{curatorGroupIdString}/looks/{lookType} — Lists the looks of one type that a group created.
- PATCH /look-api/v1/looks/{lookId} — Updates a look's name or description.
- DELETE /look-api/v1/looks/{lookId} — Deletes a look.
- GET /look-api/v1/looks/{lookId}/favorite — Gets whether the signed-in user has favorited a look.
- POST /look-api/v1/looks/create — Creates an avatar or makeup look.
- POST /look-api/v1/looks/favorite/create — Adds a look to the signed-in user's favorites.
- POST /look-api/v1/looks/favorite/delete — Removes a look from the signed-in user's favorites.
- POST /look-api/v1/looks/preview — Previews the items and price of an avatar or makeup look without creating it.
- POST /look-api/v1/looks/purchase-details — Gets the items and price for buying a set of avatar items as a look.
- GET /look-api/v1/users/{curatorUserIdString}/looks — Lists the avatar looks that a user created.
- GET /look-api/v1/users/{curatorUserIdString}/looks/{lookType} — Lists the looks of one type that a user created.
- GET /look-api/v2/looks/{LookId} — Gets a look's details: its name, description, items and prices.
- GET /look-api/v2/looks/by-outfit/{outfitId} — Gets the details of the look made from an outfit.
- GET avatar.roblox.com/v1/avatar — Returns details about the authenticated user's avatar. *(deprecated, legacy page, use `GET https://avatar.roblox.com/v2/avatar/avatar`)*
- GET avatar.roblox.com/v1/avatar-rules — Returns the business rules related to avatars. *(legacy page)*
- GET avatar.roblox.com/v1/avatar/metadata — Returns metadata used by the avatar page of the website. *(legacy page)*
- POST avatar.roblox.com/v1/avatar/redraw-thumbnail — Requests the authenticated user's thumbnail be redrawn. *(legacy page)*
- POST avatar.roblox.com/v1/avatar/set-body-colors — Sets the authenticated user's body colors. *(deprecated, legacy page)*
- POST avatar.roblox.com/v1/avatar/set-player-avatar-type — Sets the authenticated user's player avatar type (e.g. R6 or R15). *(deprecated, legacy page)*
- POST avatar.roblox.com/v1/avatar/set-scales — Sets the authenticated user's scales. *(deprecated, legacy page)*
- GET thumbnails.roblox.com/v1/bundles/thumbnails — Get bundle thumbnails for the given CSV of bundle ids *(legacy page)*
- GET avatar.roblox.com/v1/game-start-info — The server will call this on game server start to request general information about the universe This is version 1.1, which returns an entry from the UniverseAvatarType enum. During mixed mode this may return unreliable results. *(legacy page)*
- POST avatar.roblox.com/v1/outfits/{userOutfitId}/delete — Deletes the outfit. *(legacy page)*
- GET avatar.roblox.com/v1/outfits/{userOutfitId}/details — Gets details about the contents of an outfit. *(deprecated, legacy page)*
- GET avatar.roblox.com/v1/users/{userId}/avatar — Returns details about a specified user's avatar. *(deprecated, legacy page)*
- GET avatar.roblox.com/v1/users/{userId}/outfits — Deprecated, user v2. Gets a list of outfits for the specified user. *(deprecated, legacy page)*
- GET thumbnails.roblox.com/v1/users/avatar — Get Avatar Full body shots for the given CSV of userIds *(legacy page)*
- GET thumbnails.roblox.com/v1/users/avatar-3d — Get Avatar 3d object for a user *(legacy page)*
- GET thumbnails.roblox.com/v1/users/avatar-bust — Get Avatar Busts for the given CSV of userIds *(legacy page)*
- GET thumbnails.roblox.com/v1/users/avatar-headshot — Get Avatar Headshots for the given CSV of userIds *(legacy page)*
- PATCH avatar.roblox.com/v2/avatar — Sets the avatar to the incoming avatar using field masks. *(deprecated, legacy page)*
- GET avatar.roblox.com/v2/avatar/avatar — Returns details about the authenticated user's avatar. *(deprecated, legacy page)*
- POST avatar.roblox.com/v2/avatar/set-body-colors — Sets the authenticated user's body colors. *(deprecated, legacy page)*
- POST avatar.roblox.com/v2/avatar/set-wearing-assets — Sets the avatar's current assets to the list. *(deprecated, legacy page)*
- GET avatar.roblox.com/v2/avatar/users/{userId}/avatar — Returns details about a specified user's avatar. *(deprecated, legacy page)*
- GET avatar.roblox.com/v2/avatar/users/{userId}/outfits — Gets a list of outfits for the specified user. *(legacy page)*
- PATCH avatar.roblox.com/v2/outfits/{userOutfitId} — Updates the contents of an outfit. *(deprecated, legacy page, use `PATCH https://avatar.roblox.com/v3/outfits/{userOutfitId}`)*
- POST avatar.roblox.com/v2/outfits/create — Creates a new outfit. *(deprecated, legacy page, use `POST https://avatar.roblox.com/v3/outfits/create`)*
- PATCH avatar.roblox.com/v3/outfits/{userOutfitId} — Updates the contents of an outfit. *(deprecated, legacy page)*
- GET avatar.roblox.com/v3/outfits/{userOutfitId}/details — Gets details about the contents of an outfit. *(deprecated, legacy page)*
- POST avatar.roblox.com/v3/outfits/create — Creates a new outfit. *(deprecated, legacy page)*
- GET avatar.roblox.com/v4/avatar — Gets the currently wearing avatar definition for the authenticated user. *(legacy page)*
- PATCH avatar.roblox.com/v4/avatar — Sets the avatar to the incoming avatar using field masks. *(legacy page)*
- GET avatar.roblox.com/v4/avatar/users/{userId} — Gets the currently wearing avatar definition for the specified user. *(legacy page)*
- PATCH avatar.roblox.com/v4/outfits/{outfitId} — Updates the contents of an outfit. *(legacy page)*
- GET avatar.roblox.com/v4/outfits/{outfitId}/details — Gets the definition for an outfit. *(legacy page)*
- POST avatar.roblox.com/v4/outfits/create — Creates a new outfit. *(legacy page)*
- PUT avatar.roblox.com/v4/outfits/pin — Pins an outfit for the authenticated user and universe. *(legacy page)*
- DELETE avatar.roblox.com/v4/outfits/pin — Removes the pin for the authenticated user and universe. *(legacy page)*
- GET avatar.roblox.com/v4/outfits/pinned-outfit — Gets the outfit pinned for the authenticated user in a universe. *(legacy page)*

## Endpoints

### GET /cloud/v2/users/{user_id}/operations/{operation_id}

Get User Thumbnail Generation Operation

Gets the status and result of a
[Generate User Thumbnail](https://create.roblox.com/docs/cloud/reference/features/users#Cloud_GenerateUserThumbnail)
long-running operation.
            
Call this with the operation `path` returned by Generate User Thumbnail,
polling until `done` is `true`. Once complete, the operation contains
either `response` or `error`:
            
- If `response` is set, `response.imageUri` contains the generated
  thumbnail URL.
- If `error` is set, the thumbnail couldn't be generated and `response` is
  not set. `error.code` and `error.message` describe the reason.
            
Always check for `error` before reading `response.imageUri`.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `user_id` | path | `string` | Yes | The user ID. |
| `operation_id` | path | `string` | Yes | The operation ID returned by Generate User Thumbnail. |

**Responses:**

- `200`: OK → `OpenCloudUsers.Operation`

**Response fields** (`OpenCloudUsers.Operation`)

See [OpenCloudUsers.Operation](#opencloudusers-operation) in Models.

**Response example:**
```json
{
  "path": "string",
  "metadata": "...",
  "done": false,
  "error": {
    "code": 0,
    "message": "string",
    "details": [
      "..."
    ]
  },
  "response": {
    "@type": "string",
    "imageUri": "string"
  }
}
```

**Rate Limits:** perApiKeyOwner: 1000/minute, perOauth2Authorization: 10/minute, perIp: 1000/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud/v2/users/{USER_ID}/operations/{OPERATION_ID}"
```

### GET /cloud/v2/users/{user_id}:generateThumbnail

Generate User Thumbnail

Generates and returns the URL for the user's avatar thumbnail.
            
This is a long-running operation: the response is an `Operation` object.
Poll the operation using its returned `path` until `done` is `true`. A
completed operation contains either `response` or `error`:
            
- If `response` is set, `response.imageUri` contains the thumbnail URL.
- If `error` is set, the thumbnail couldn't be generated and `response` is
  not set. `error.code` and `error.message` describe the reason.
            
Always check for `error` before reading `response.imageUri`. See
[Get User Thumbnail Generation Operation](https://create.roblox.com/docs/cloud/reference/features/users#Cloud_GetUserThumbnailGenerationOperation).

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `user_id` | path | `string` | Yes | The user ID. |
| `size` | query | `integer` | No | Size of the generated thumbnail. The generated thumbnail will have `size * size` dimension.              Currently supported values: 48, 50, 60, 75, 100, 110, 150, 180, 352, 420, 720 Default is 420. |
| `format` | query | `FORMAT_UNSPECIFIED \| PNG \| JPEG` | No | Specify the format of the generated thumbnail. Default is `PNG`.              Possible values:                \| Value \| Description \|   \| --- \| --- \|   \| FORMAT_UNSPECIFIED \| Default UserThumbnail Format -- set to png \|   \| PNG \| Generate thumbnail in `.png` format \|   \| JPEG \| Generate thumbnail in `.jpg` format \| Valid values: `FORMAT_UNSPECIFIED`, `PNG`, `JPEG` |
| `shape` | query | `SHAPE_UNSPECIFIED \| ROUND \| SQUARE` | No | Specify the shape of the thumbnail. Default is `ROUND` (circular).              Possible values:                \| Value \| Description \|   \| --- \| --- \|   \| SHAPE_UNSPECIFIED \| Default UserThumbnail Shape -- set to round \|   \| ROUND \| Generate thumbnail as a circle. \|   \| SQUARE \| Generate thumbnail as a rectangle. \| Valid values: `SHAPE_UNSPECIFIED`, `ROUND`, `SQUARE` |

**Responses:**

- `200`: OK → `OpenCloudUsers.Operation`

**Response fields** (`OpenCloudUsers.Operation`)

See [OpenCloudUsers.Operation](#opencloudusers-operation) in Models.

**Response example:**
```json
{
  "path": "string",
  "metadata": "...",
  "done": false,
  "error": {
    "code": 0,
    "message": "string",
    "details": [
      "..."
    ]
  },
  "response": {
    "@type": "string",
    "imageUri": "string"
  }
}
```

**Rate Limits:** perApiKeyOwner: 1000/minute, perOauth2Authorization: 10/minute, perIp: 1000/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud/v2/users/{USER_ID}:generateThumbnail"
```

### GET /look-api/v1/groups/{curatorGroupIdString}/looks/{lookType}

Lists the looks of one type that a group created.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `marketplace.look:read`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `curatorGroupIdString` | path | `string` | Yes |  |
| `lookType` | path | `string` | Yes |  |
| `limit` | query | `integer` | No |  |
| `cursor` | query | `string` | No |  |
| `isPrevious` | query | `boolean` | No |  |
| `universeId` | query | `integer` | No |  |

**Responses:**

- `200`: OK → `GetLooksByCuratorResponse`
- `400`: Bad Request
- `403`: Forbidden
- `404`: Not Found
- `429`: Too Many Requests

**Response fields** (`GetLooksByCuratorResponse`)

See [GetLooksByCuratorResponse](#getlooksbycuratorresponse) in Models.

**Response example:**
```json
{
  "data": [
    {
      "lookId": "string",
      "moderationStatus": "Pending",
      "displayProperties": "...",
      "lookType": "Outfit",
      "assets": "...",
      "bundles": "...",
      "totalValue": 0,
      "name": "string",
      "createdTime": "2024-01-01T00:00:00Z",
      "updatedTime": "2024-01-01T00:00:00Z",
      "outfitId": 0,
      "eligibleForFreeAvatar": false
    }
  ],
  "nextCursor": "string",
  "previousCursor": "string"
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `403`: Verify your API key has the required scopes listed above. `404`: Check the ID format and the path. The resource may not exist. `429`: Retry with exponential backoff (start at 1s). 

**Rate Limits:** perApiKeyOwner: 100/minute, perIpApiKeyOverride: 600/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/look-api/v1/groups/{CURATORGROUPIDSTRING}/looks/{LOOKTYPE}"
```

### POST /look-api/v1/looks/create

Creates an avatar or makeup look.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `marketplace.look:write`

**Request Body:** `application/json` — Type: `CreateLookRequest`

See [CreateLookRequest](#createlookrequest) in Models.

**Request example:**
```json
{
  "name": "string",
  "description": "string",
  "displayProperties": {
    "backgroundType": "string",
    "backgroundValue": "string",
    "emoteAssetId": 0
  },
  "avatarProperties": {
    "playerAvatarType": "R6",
    "bodyColor3s": {
      "headColor3": "string",
      "leftArmColor3": "string",
      "leftLegColor3": "string",
      "rightArmColor3": "string",
      "rightLegColor3": "string",
      "torsoColor3": "string"
    },
    "scale": {
      "height": 0,
      "width": 0,
      "head": 0,
      "proportion": 0,
      "bodyType": 0,
      "depth": 0
    }
  },
  "assets": [
    {
      "id": 0,
      "bundleId": 0,
      "meta": "..."
    }
  ],
  "lookType": "string",
  "validationType": "default",
  "groupId": 0
}
```

**Responses:**

- `200`: OK → `CreateLookResponse`
- `400`: Bad Request
- `403`: Forbidden
- `404`: Not Found
- `429`: Too Many Requests

**Response fields** (`CreateLookResponse`)

See [CreateLookResponse](#createlookresponse) in Models.

**Response example:**
```json
{
  "id": "string",
  "errorCode": 0,
  "errorDescription": "string",
  "warnings": [
    {
      "errorCode": 0,
      "errorDescription": "string",
      "warnings": "..."
    }
  ]
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `403`: Verify your API key has the required scopes listed above. `404`: Check the ID format and the path. The resource may not exist. `429`: Retry with exponential backoff (start at 1s). 

**Rate Limits:** perApiKeyOwner: 10/minute, perIpApiKeyOverride: 50/minute

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/look-api/v1/looks/create" \
  -H "Content-Type: application/json" \
  -d '{"name":"string","description":"string","displayProperties":{"backgroundType":"string","backgroundValue":"string","emoteAssetId":0},"avatarProperties":{"playerAvatarType":"R6","bodyColor3s":{"headColor3":"string","leftArmColor3":"string","leftLegColor3":"string","rightArmColor3":"string","rightLegColor3":"string","torsoColor3":"string"},"scale":{"height":0,"width":0,"head":0,"proportion":0,"bodyType":0,"depth":0}},"assets":[{"id":0,"bundleId":0,"meta":"..."}],"lookType":"string","groupId":0}'
```

### POST /look-api/v1/looks/favorite/create

Adds a look to the signed-in user's favorites.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `marketplace.favorite:write`

**Request Body:** `application/json` — Type: `LookFavoriteRequest`

See [LookFavoriteRequest](#lookfavoriterequest) in Models.

**Request example:**
```json
{
  "id": 0,
  "lookType": "Outfit"
}
```

**Responses:**

- `200`: OK → `LookFavoriteResponse`
- `400`: Bad Request
- `403`: Forbidden
- `404`: Not Found
- `429`: Too Many Requests

**Response fields** (`LookFavoriteResponse`)

See [LookFavoriteResponse](#lookfavoriteresponse) in Models.

**Response example:**
```json
{
  "isFavorited": false
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `403`: Verify your API key has the required scopes listed above. `404`: Check the ID format and the path. The resource may not exist. `429`: Retry with exponential backoff (start at 1s). 

**Rate Limits:** perApiKeyOwner: 6000/minute

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/look-api/v1/looks/favorite/create" \
  -H "Content-Type: application/json" \
  -d '{
  "id": 0,
  "lookType": "Outfit"
}'
```

### POST /look-api/v1/looks/favorite/delete

Removes a look from the signed-in user's favorites.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `marketplace.favorite:write`

**Request Body:** `application/json` — Type: `LookFavoriteRequest`

See [LookFavoriteRequest](#lookfavoriterequest) in Models.

**Request example:**
```json
{
  "id": 0,
  "lookType": "Outfit"
}
```

**Responses:**

- `200`: OK → `LookFavoriteResponse`
- `400`: Bad Request
- `403`: Forbidden
- `404`: Not Found
- `429`: Too Many Requests

**Response fields** (`LookFavoriteResponse`)

See [LookFavoriteResponse](#lookfavoriteresponse) in Models.

**Response example:**
```json
{
  "isFavorited": false
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `403`: Verify your API key has the required scopes listed above. `404`: Check the ID format and the path. The resource may not exist. `429`: Retry with exponential backoff (start at 1s). 

**Rate Limits:** perApiKeyOwner: 6000/minute

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/look-api/v1/looks/favorite/delete" \
  -H "Content-Type: application/json" \
  -d '{
  "id": 0,
  "lookType": "Outfit"
}'
```

### POST /look-api/v1/looks/preview

Previews the items and price of an avatar or makeup look without creating it.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `marketplace.look:read`

**Request Body:** `application/json` — Type: `PreviewLookRequest`

See [PreviewLookRequest](#previewlookrequest) in Models.

**Request example:**
```json
{
  "assets": [
    {
      "id": 0,
      "bundleId": 0,
      "meta": "..."
    }
  ],
  "lookType": "string",
  "validationType": "default",
  "groupId": 0
}
```

**Responses:**

- `200`: OK → `PreviewAvatarResponse`

**Response fields** (`PreviewAvatarResponse`)

See [PreviewAvatarResponse](#previewavatarresponse) in Models.

**Response example:**
```json
{
  "look": {
    "totalValue": 0,
    "totalPrice": 0,
    "items": [
      "..."
    ]
  },
  "eligibilityChecks": [
    {
      "checkType": "string",
      "isDiscoverable": false
    }
  ],
  "errorCode": 0,
  "errorDescription": "string",
  "warnings": [
    {
      "errorCode": 0,
      "errorDescription": "string",
      "warnings": "..."
    }
  ]
}
```

**Rate Limits:** perApiKeyOwner: 30/minute, perIpApiKeyOverride: 150/minute

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/look-api/v1/looks/preview" \
  -H "Content-Type: application/json" \
  -d '{
  "assets": [
    {
      "id": 0,
      "bundleId": 0,
      "meta": "..."
    }
  ],
  "lookType": "string",
  "validationType": "default",
  "groupId": 0
}'
```

### POST /look-api/v1/looks/purchase-details

Gets the items and price for buying a set of avatar items as a look.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `marketplace.look:read`

**Request Body:** `application/json` — Type: `PurchaseDetailsRequest`

See [PurchaseDetailsRequest](#purchasedetailsrequest) in Models.

**Request example:**
```json
{
  "assets": [
    {
      "id": 0,
      "bundleId": 0,
      "meta": "..."
    }
  ]
}
```

**Responses:**

- `200`: OK → `PurchaseDetailsRequest`

**Response fields** (`PurchaseDetailsRequest`)

See [PurchaseDetailsRequest](#purchasedetailsrequest) in Models.

**Response example:**
```json
{
  "assets": [
    {
      "id": 0,
      "bundleId": 0,
      "meta": "..."
    }
  ]
}
```

**Rate Limits:** perApiKeyOwner: 30/minute, perIpApiKeyOverride: 50/minute

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/look-api/v1/looks/purchase-details" \
  -H "Content-Type: application/json" \
  -d '{
  "assets": [
    {
      "id": 0,
      "bundleId": 0,
      "meta": "..."
    }
  ]
}'
```

### PATCH /look-api/v1/looks/{lookId}

Updates a look's name or description.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `marketplace.look:write`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `lookId` | path | `string` | Yes |  |

**Request Body:** `application/json` — Type: `UpdateLookRequest`

See [UpdateLookRequest](#updatelookrequest) in Models.

**Request example:**
```json
{
  "name": "string",
  "description": "string"
}
```

**Responses:**

- `200`: OK
- `400`: Bad Request
- `403`: Forbidden
- `404`: Not Found
- `429`: Too Many Requests

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `403`: Verify your API key has the required scopes listed above. `404`: Check the ID format and the path. The resource may not exist. `429`: Retry with exponential backoff (start at 1s). 

**Rate Limits:** perApiKeyOwner: 50/minute, perIpApiKeyOverride: 1000/minute

**Example:**
```bash
curl -X PATCH -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/look-api/v1/looks/{LOOKID}" \
  -H "Content-Type: application/json" \
  -d '{
  "name": "string",
  "description": "string"
}'
```

### DELETE /look-api/v1/looks/{lookId}

Deletes a look.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `marketplace.look:write`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `lookId` | path | `string` | Yes |  |

**Responses:**

- `200`: OK
- `400`: Bad Request
- `403`: Forbidden
- `404`: Not Found
- `429`: Too Many Requests

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `403`: Verify your API key has the required scopes listed above. `404`: Check the ID format and the path. The resource may not exist. `429`: Retry with exponential backoff (start at 1s). 

**Rate Limits:** perApiKeyOwner: 10/minute, perIpApiKeyOverride: 1000/minute

**Example:**
```bash
curl -X DELETE -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/look-api/v1/looks/{LOOKID}"
```

### GET /look-api/v1/looks/{lookId}/favorite

Gets whether the signed-in user has favorited a look.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `marketplace.favorite:read`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `lookId` | path | `string` | Yes |  |

**Responses:**

- `200`: OK → `LookFavoriteResponse`
- `400`: Bad Request
- `403`: Forbidden
- `404`: Not Found
- `429`: Too Many Requests

**Response fields** (`LookFavoriteResponse`)

See [LookFavoriteResponse](#lookfavoriteresponse) in Models.

**Response example:**
```json
{
  "isFavorited": false
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `403`: Verify your API key has the required scopes listed above. `404`: Check the ID format and the path. The resource may not exist. `429`: Retry with exponential backoff (start at 1s). 

**Rate Limits:** perApiKeyOwner: 6000/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/look-api/v1/looks/{LOOKID}/favorite"
```

### GET /look-api/v1/users/{curatorUserIdString}/looks

Lists the avatar looks that a user created.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `marketplace.look:read`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `curatorUserIdString` | path | `string` | Yes |  |
| `limit` | query | `integer` | No |  |
| `cursor` | query | `string` | No |  |
| `isPrevious` | query | `boolean` | No |  |

**Responses:**

- `200`: OK → `GetLooksByCuratorResponse`
- `400`: Bad Request
- `403`: Forbidden
- `404`: Not Found
- `429`: Too Many Requests

**Response fields** (`GetLooksByCuratorResponse`)

See [GetLooksByCuratorResponse](#getlooksbycuratorresponse) in Models.

**Response example:**
```json
{
  "data": [
    {
      "lookId": "string",
      "moderationStatus": "Pending",
      "displayProperties": "...",
      "lookType": "Outfit",
      "assets": "...",
      "bundles": "...",
      "totalValue": 0,
      "name": "string",
      "createdTime": "2024-01-01T00:00:00Z",
      "updatedTime": "2024-01-01T00:00:00Z",
      "outfitId": 0,
      "eligibleForFreeAvatar": false
    }
  ],
  "nextCursor": "string",
  "previousCursor": "string"
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `403`: Verify your API key has the required scopes listed above. `404`: Check the ID format and the path. The resource may not exist. `429`: Retry with exponential backoff (start at 1s). 

**Rate Limits:** perApiKeyOwner: 50/minute, perIpApiKeyOverride: 5000/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/look-api/v1/users/{CURATORUSERIDSTRING}/looks"
```

### GET /look-api/v1/users/{curatorUserIdString}/looks/{lookType}

Lists the looks of one type that a user created.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `marketplace.look:read`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `curatorUserIdString` | path | `string` | Yes |  |
| `lookType` | path | `string` | Yes |  |
| `limit` | query | `integer` | No |  |
| `cursor` | query | `string` | No |  |
| `isPrevious` | query | `boolean` | No |  |
| `universeId` | query | `integer` | No |  |

**Responses:**

- `200`: OK → `GetLooksByCuratorResponse`
- `400`: Bad Request
- `403`: Forbidden
- `404`: Not Found
- `429`: Too Many Requests

**Response fields** (`GetLooksByCuratorResponse`)

See [GetLooksByCuratorResponse](#getlooksbycuratorresponse) in Models.

**Response example:**
```json
{
  "data": [
    {
      "lookId": "string",
      "moderationStatus": "Pending",
      "displayProperties": "...",
      "lookType": "Outfit",
      "assets": "...",
      "bundles": "...",
      "totalValue": 0,
      "name": "string",
      "createdTime": "2024-01-01T00:00:00Z",
      "updatedTime": "2024-01-01T00:00:00Z",
      "outfitId": 0,
      "eligibleForFreeAvatar": false
    }
  ],
  "nextCursor": "string",
  "previousCursor": "string"
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `403`: Verify your API key has the required scopes listed above. `404`: Check the ID format and the path. The resource may not exist. `429`: Retry with exponential backoff (start at 1s). 

**Rate Limits:** perApiKeyOwner: 100/minute, perIpApiKeyOverride: 600/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/look-api/v1/users/{CURATORUSERIDSTRING}/looks/{LOOKTYPE}"
```

### GET /look-api/v2/looks/by-outfit/{outfitId}

Gets the details of the look made from an outfit.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `marketplace.look:read`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `outfitId` | path | `integer` | Yes |  |

**Responses:**

- `200`: OK → `GetLookDetailResponseV2`

**Response fields** (`GetLookDetailResponseV2`)

See [GetLookDetailResponseV2](#getlookdetailresponsev2) in Models.

**Response example:**
```json
{
  "look": {
    "lookId": "string",
    "items": [
      "..."
    ],
    "curator": {
      "type": "User",
      "id": 0,
      "name": "string",
      "hasVerifiedBadge": false
    },
    "totalValue": 0,
    "totalPrice": 0,
    "favoriteCount": 0,
    "avatarProperties": {
      "playerAvatarType": "R6",
      "bodyColor3s": "...",
      "scale": "..."
    },
    "createdTime": "2024-01-01T00:00:00Z",
    "updatedTime": "2024-01-01T00:00:00Z",
    "lookType": "Outfit",
    "moderationStatus": "Pending",
    "name": "string",
    "description": "string",
    "displayProperties": {
      "backgroundType": "string",
      "backgroundValue": "string",
      "emoteAssetId": 0
    },
    "creatingUniverseId": 0,
    "rootPlaceId": 0,
    "universeName": "string",
    "outfitId": 0
  },
  "errorCode": 0,
  "errorDescription": "string",
  "warnings": [
    {
      "errorCode": 0,
      "errorDescription": "string",
      "warnings": "..."
    }
  ]
}
```

**Rate Limits:** perApiKeyOwner: 50/minute, perIpApiKeyOverride: 5000/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/look-api/v2/looks/by-outfit/{OUTFITID}"
```

### GET /look-api/v2/looks/{LookId}

Gets a look's details: its name, description, items and prices.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `marketplace.look:read`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `lookId` | path | `string` | Yes |  |

**Responses:**

- `200`: OK → `GetLookDetailResponseV2`

**Response fields** (`GetLookDetailResponseV2`)

See [GetLookDetailResponseV2](#getlookdetailresponsev2) in Models.

**Response example:**
```json
{
  "look": {
    "lookId": "string",
    "items": [
      "..."
    ],
    "curator": {
      "type": "User",
      "id": 0,
      "name": "string",
      "hasVerifiedBadge": false
    },
    "totalValue": 0,
    "totalPrice": 0,
    "favoriteCount": 0,
    "avatarProperties": {
      "playerAvatarType": "R6",
      "bodyColor3s": "...",
      "scale": "..."
    },
    "createdTime": "2024-01-01T00:00:00Z",
    "updatedTime": "2024-01-01T00:00:00Z",
    "lookType": "Outfit",
    "moderationStatus": "Pending",
    "name": "string",
    "description": "string",
    "displayProperties": {
      "backgroundType": "string",
      "backgroundValue": "string",
      "emoteAssetId": 0
    },
    "creatingUniverseId": 0,
    "rootPlaceId": 0,
    "universeName": "string",
    "outfitId": 0
  },
  "errorCode": 0,
  "errorDescription": "string",
  "warnings": [
    {
      "errorCode": 0,
      "errorDescription": "string",
      "warnings": "..."
    }
  ]
}
```

**Rate Limits:** perApiKeyOwner: 50/minute, perIpApiKeyOverride: 5000/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/look-api/v2/looks/{LookId}"
```

## Models

### OpenCloudUsers.Operation

This resource represents a long-running operation that is the result of a
network API call.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `path` | `string` | No | The server-assigned path, which is only unique within the same service that originally returns it. If you use the default HTTP mapping, the `path` should be a resource path ending with `operations/{unique_id}`. |
| `metadata` | `GenerateUserThumbnailMetadata` | No | Service-specific metadata associated with the operation.  It typically contains progress information and common metadata such as create time. Some services might not provide such metadata.  Any method that returns a long-running operation should document the metadata type, if any. |
| `done` | `boolean` | No | If the value is `false`, it means the operation is still in progress. If `true`, the operation is completed, and either `error` or `response` is available. |
| `error` | `OpenCloudUsers.Status` | No | The error result of the operation in case of failure or cancellation. |
| `response` | `GenerateUserThumbnailResponse` | No | The normal response of the operation in case of success.  If the original method returns no data on success, such as `Delete`, the response is `google.protobuf.Empty`.  If the original method is standard `Get`/`Create`/`Update`, the response should be the resource.  For other methods, the response should have the type `XxxResponse`, where `Xxx` is the original method name.  For example, if the original method name is `TakeSnapshot()`, the inferred response type is `TakeSnapshotResponse`. |

### GetLooksByCuratorResponse

A page of looks that a user or group created.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `data` | `PagedLook[]` | No |  |
| `nextCursor` | `string` | No |  |
| `previousCursor` | `string` | No |  |

### CreateLookRequest

Request model for creating an avatar or makeup look.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `name` | `string` | No | Name of a look. |
| `description` | `string` | No | Description of a look. |
| `displayProperties` | `DisplayProperties` | No | Display properties for thumbnail customization |
| `avatarProperties` | `AvatarProperties` | No | Avatar properties for thumbnail customization |
| `assets` | `AvatarAsset[]` | No | The assets in the look. |
| `lookType` | `string` | No | The look type. |
| `validationType` | `ValidationType` | No | The validation type. |
| `groupId` | `integer` | No | Group the look is for, if any. |

### CreateLookResponse

Response model for creating an avatar or makeup look.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | `string` | No | ID of a created look. |
| `errorCode` | `integer` | No | Error code, if failed. |
| `errorDescription` | `string` | No | Error description, if failed. |
| `warnings` | `LookApi.ErrorResponse[]` | No | Warning messages, if any. |

### LookFavoriteRequest

Request model for favoriting/unfavoriting a look

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | `integer` | No | The look id |
| `lookType` | `LookType` | No | Look type |

### LookFavoriteResponse

Whether the signed-in user has favorited the look.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `isFavorited` | `boolean` | No |  |

### PreviewLookRequest

Request model for preview avatar endpoint

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `assets` | `AvatarAsset[]` | No | The assets in the look. |
| `lookType` | `string` | No | The look type. |
| `validationType` | `ValidationType` | No | The validation type. |
| `groupId` | `integer` | No | Group the look is for, if any. |

### PreviewAvatarResponse

Response model for preview avatar endpoint.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `look` | `PreviewAvatar` | No | The top level avatar that is supposed to be previewed. |
| `eligibilityChecks` | `EligibilityCheck[]` | No | Eligibility checks evaluated for the previewed look (e.g. marketplace discoverability). Only returned for some Studio previews. |
| `errorCode` | `integer` | No | Error code, if failed. |
| `errorDescription` | `string` | No | Error description, if failed. |
| `warnings` | `LookApi.ErrorResponse[]` | No | Warning messages, if any. |

### PurchaseDetailsRequest

Request model for preview avatar endpoint

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `assets` | `AvatarAsset[]` | No | The assets in the look. |

### UpdateLookRequest

Request model for updating a look.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `name` | `string` | No | Name of a look to update, otherwise empty. |
| `description` | `string` | No | Description of a look to update, otherwise empty. |

### GetLookDetailResponseV2

Response for a single GET look detail

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `look` | `LookDetailV2` | No | Look complete with details required for purchase. |
| `errorCode` | `integer` | No | Error code, if failed. |
| `errorDescription` | `string` | No | Error description, if failed. |
| `warnings` | `LookApi.ErrorResponse[]` | No | Warning messages, if any. |

### LookDetailV2

Look complete with details required for purchase.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `lookId` | `string` | No | ID of the look, as a string. |
| `items` | `LookItemDetailV2[]` | No | The assets and bundles in this look. |
| `curator` | `LookApi.Creator` | No | The curator of the look. |
| `totalValue` | `integer` | No | How much the entire look would cost if user did not own a single item within the look. |
| `totalPrice` | `integer` | No | Total price in Robux. How much the entire look would cost for this particular user who may own certain assets within the look. |
| `favoriteCount` | `integer` | No | How many users favorited this item |
| `avatarProperties` | `AvatarProperties` | No | Avatar properties of the look. |
| `createdTime` | `string` | No | Time in UTC the look was created. |
| `updatedTime` | `string` | No | Time in UTC the look was last updated. |
| `lookType` | `LookType` | No | Type of the look. |
| `moderationStatus` | `ModerationStatus` | No | Moderation status of the look. |
| `name` | `string` | No | Name of the look, localized. |
| `description` | `string` | No | Description of the look, localized. |
| `displayProperties` | `DisplayProperties` | No | Display properties for thumbnail rendering. |
| `creatingUniverseId` | `integer` | No | The experience (universe) a makeup look was created in. Null for other looks. |
| `rootPlaceId` | `integer` | No | Root place ID of the experience a makeup look was created in, for linking to it (https://www.roblox.com/games/{rootPlaceId}). Null for other looks, or when it can't be found. |
| `universeName` | `string` | No | Display name of the experience a makeup look was created in. Null for other looks, or when it can't be found. |
| `outfitId` | `integer` | No | The outfit id associated with this look. |

### LookApi.ErrorResponse

Response model that contains error with some descriptive message.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `errorCode` | `integer` | No | Error code, if failed. |
| `errorDescription` | `string` | No | Error description, if failed. |
| `warnings` | `LookApi.ErrorResponse[]` | No | Warning messages, if any. |

### LookItemDetailV2

An asset that is part of a look, complete with details required for purchase.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | `integer` | No |  |
| `name` | `string` | No |  |
| `description` | `string` | No |  |
| `priceInRobux` | `integer` | No |  |
| `discountInformation` | `DiscountInformation` | No | Discount details for the price shown in PriceInRobux. |
| `collectibleItemId` | `string` | No |  |
| `collectibleProductId` | `string` | No |  |
| `isPurchasable` | `boolean` | No |  |
| `quantityOwned` | `integer` | No |  |
| `assetType` | `integer` | No |  |
| `bundleType` | `integer` | No |  |
| `creator` | `LookApi.Creator` | No | Creator of an asset or bundle, curator of a look / avatar. |
| `assetsInBundle` | `LookBundleItem[]` | No |  |
| `noPriceStatus` | `NoPriceStatus` | No |  |
| `itemRestrictions` | `CatalogItemRestriction[]` | No |  |
| `itemType` | `string` | No |  |
| `meta` | `AvatarAssetMeta` | No | How the asset is layered and fitted on the avatar. |
| `supportsHeadShapes` | `boolean` | No |  |
| `timedOptions` | `TimedOptionForHydration[]` | No | Timed options for the item. |
| `isPlusExclusive` | `boolean` | No | True when the item is Roblox Plus exclusive. Omitted otherwise. |

### LookApi.Creator

Creator of an asset or bundle, curator of a look / avatar.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `type` | `LookApi.CreatorType` | No | Type of creator, user or group. |
| `id` | `integer` | No |  |
| `name` | `string` | No |  |
| `hasVerifiedBadge` | `boolean` | No |  |

### AvatarProperties

Avatar properties for thumbnail customization.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `playerAvatarType` | `AvatarType` | No | The avatar's body type, R6 or R15. |
| `bodyColor3s` | `BodyColorSet` | No | Body colors of the avatar. |
| `scale` | `Scale` | No | Body scale of the avatar. |

### LookType

Values: `Invalid`, `Outfit`, `Avatar`, `Makeup`, `AvatarMoment`

### ModerationStatus

Values: `Invalid`, `Pending`, `Moderated`, `Approved`

### DisplayProperties

Display properties for thumbnail customization

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `backgroundType` | `string` | No |  |
| `backgroundValue` | `string` | No |  |
| `emoteAssetId` | `integer` | No |  |

### AvatarType

The avatar's body type, R6 or R15.

Values: `Invalid`, `R6`, `R15`

### BodyColorSet

Body colors of the avatar.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `headColor3` | `string` | No |  |
| `leftArmColor3` | `string` | No |  |
| `leftLegColor3` | `string` | No |  |
| `rightArmColor3` | `string` | No |  |
| `rightLegColor3` | `string` | No |  |
| `torsoColor3` | `string` | No |  |

### Scale

Body scale of the avatar.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `height` | `number` | No |  |
| `width` | `number` | No |  |
| `head` | `number` | No |  |
| `proportion` | `number` | No |  |
| `bodyType` | `number` | No |  |
| `depth` | `number` | No |  |

### LookApi.CreatorType

Type of creator, user or group.

Values: `Invalid`, `User`, `Group`

### DiscountInformation

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `originalPrice` | `integer` | No |  |
| `totalAmountSaved` | `integer` | No |  |
| `discounts` | `Discount[]` | No |  |

### LookBundleItem

This represents the individual assets that are part of a bundle which is included in a look.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | `integer` | No |  |
| `assetType` | `integer` | No |  |
| `isIncluded` | `boolean` | No |  |
| `meta` | `AvatarAssetMeta` | No | How the asset is layered and fitted on the avatar. |
| `supportsHeadShapes` | `boolean` | No |  |

### NoPriceStatus

Values: `Free`, `OffSale`, `NoResellers`, `InExperience`, `ContentDeleted`

### CatalogItemRestriction

Values: `Invalid`, `LimitedUnique`, `Limited`, `Rthro`, `Live`, `Collectible`

### AvatarAssetMeta

How the asset is layered and fitted on the avatar.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `version` | `integer` | No |  |
| `order` | `integer` | No |  |
| `puffiness` | `number` | No |  |
| `position` | `AssetPosition` | No | Position of the asset on the avatar. |
| `rotation` | `AssetRotation` | No | Rotation of the asset on the avatar. |
| `scale` | `AssetScale` | No | Scale of the asset on the avatar. |
| `headShape` | `HeadShape` | No | All Head Shapes that are supported with swappable Dynamic Heads. |

### TimedOptionForHydration

Timed option for a hydrated avatar item.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `days` | `integer` | No |  |
| `price` | `integer` | No |  |
| `discountInformation` | `DiscountInformation` | No |  |

### AssetPosition

Position of the asset on the avatar.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `x` | `number` | No |  |
| `y` | `number` | No |  |
| `z` | `number` | No |  |

### AssetRotation

Rotation of the asset on the avatar.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `x` | `number` | No |  |
| `y` | `number` | No |  |
| `z` | `number` | No |  |

### AssetScale

Scale of the asset on the avatar.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `scale` | `number` | No |  |
| `x` | `number` | No |  |
| `y` | `number` | No |  |
| `z` | `number` | No |  |

### HeadShape

All Head Shapes that are supported with swappable Dynamic Heads.

Values: `Invalid`, `Default`, `Blockhead`, `Cheeks`, `Chiseled`, `ClassicFemaleV2`, `ClassicMaleV2`, `CoolThing`, `EraserHead`, `FatHead`, `FlatTop`, `GoldenKorbloxGeneral`, `GoldenMrRobot`, `KnightOfChivalry`, `KnightOfCourage`, `ManHead`, `MercilessNinja`, `MrToilet`, `Narrow`, `NeoClassicFemaleV2`, `NeoClassicMaleV2`, `Paragon`, `Peabrain`, `Perfection`, `Roll`, `Roundy`, `RoxBox`, `StrongJaw`, `TheEngineer`, `Trim`, `WomanHead`

### Discount

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `discountCampaign` | `string` | No |  |
| `robuxDiscountPercentage` | `number` | No |  |
| `robuxDiscountAmount` | `integer` | No |  |
| `localizedDiscountAttribution` | `string` | No |  |

### AvatarAsset

Represents an asset that can be equipped on an avatar.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | `integer` | No | The asset ID. |
| `bundleId` | `integer` | No | If the asset comes from a bundle, this field refers to its parent bundle. |
| `meta` | `AvatarAssetMeta` | No | Metadata for each asset. It uses Order, Version, Puffiness, while it doesn't use Position, Rotation, Scale. |

### PreviewAvatar

A look that hasn't been created, as returned by the preview endpoints.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `totalValue` | `integer` | No | How much the entire look would cost if user did not own a single item within the look. |
| `totalPrice` | `integer` | No | Total price in Robux. How much the entire look would cost for this particular user who may own certain assets within the look. |
| `items` | `LookItemDetailV2[]` | No | The assets and bundles in this look. |

### EligibilityCheck

Result of a single eligibility check evaluated against a previewed avatar look.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `checkType` | `string` | No | The type of eligibility check, such as marketplace discoverability. |
| `isDiscoverable` | `boolean` | No | Whether the look satisfies this eligibility check. |

### ValidationType

Values: `default`, `filterUnsupportedTypes`

### PagedLook

A look as returned by the list endpoints, with fewer details than a full look.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `lookId` | `string` | No | ID of the look, as a string. |
| `moderationStatus` | `ModerationStatus` | No | Moderation status of the look. |
| `displayProperties` | `DisplayProperties` | No | Display properties for thumbnail rendering. |
| `lookType` | `LookType` | No | Type of the look. |
| `assets` | `PagedLookItem[]` | No | The assets in this look. The assets that are part of bundles will not appear here. |
| `bundles` | `PagedLookItem[]` | No | The bundles in this look. |
| `totalValue` | `integer` | No | How much the entire look would cost if user did not own a single item within the look. |
| `name` | `string` | No | Name of the look, localized. |
| `createdTime` | `string` | No | Time in UTC the look was created. |
| `updatedTime` | `string` | No | Time in UTC the look was last updated. |
| `outfitId` | `integer` | No | The outfit id associated with this look. |
| `eligibleForFreeAvatar` | `boolean` | No | Whether this look passes the free-avatar link validation (asset/bundle creatorship, no limited items, not moderated) for a given target universe. Populated only when the caller supplies a universe id; otherwise `null` (not evaluated). |

### PagedLookItem

An asset or bundle in a look.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | `integer` | No | ID of the item, an asset or a bundle. |

### OpenCloudUsers.Status

The `Status` type defines a logical error model that is suitable for different programming environments, including REST APIs and RPC APIs. It is used by [gRPC](https://github.com/grpc). Each `Status` message contains three pieces of data: error code, error message, and error details. You can find out more about this error model and how to work with it in the [API Design Guide](https://cloud.google.com/apis/design/errors).

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `code` | `integer` | No | The status code, which should be an enum value of [google.rpc.Code][google.rpc.Code]. |
| `message` | `string` | No | A developer-facing error message, which should be in English. Any user-facing error message should be localized and sent in the [google.rpc.Status.details][google.rpc.Status.details] field, or localized by the client. |
| `details` | `any[]` | No | A list of messages that carry the error details.  There is a common set of message types for APIs to use. |

### GenerateUserThumbnailResponse

Returns the URL for the user's avatar thumbnail.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `@type` | `string` | Output only | The fully-qualified type of the packed operation response. Mirrors the `@type` field the legacy transcoder emitted via `Any.Pack`, kept so clients reading `response["@type"]` continue to work. Declared first so it serializes before the payload fields. |
| `imageUri` | `string` | No | URI for the generated thumbnail. |