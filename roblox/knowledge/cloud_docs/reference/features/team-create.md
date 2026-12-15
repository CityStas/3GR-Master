---
name: "Team Create"
last_updated: 2026-12-14T17:58:11Z
type: feature
api_base_url: "https://apis.roblox.com"
endpoints: 8
legacy_endpoints: 4
auth: [api-key, oauth2, cookie]
description: "Manage Team Create collaborative sessions for your experiences, including session monitoring, membership management, and collaboration settings"
---

# Team Create

Manage Team Create collaborative sessions for your experiences, including session monitoring, membership management, and collaboration settings. [Retrieve place](#Annotations_GetPlacePreference) and [channel](#Annotations_GetChannelPreference) annotation preferences, or [create or update place](#Annotations_CreateOrUpdatePlacePreference) and [channel](#Annotations_CreateOrUpdateChannelPreference) annotation preferences.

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

Every endpoint in this feature. Endpoints marked *(legacy page)* are deprecated, have a recommended replacement, are served from a legacy domain instead of the base URL, or accept only cookie authentication. They are documented on [Team Create (legacy)](/docs/cloud/reference/features/team-create-legacy.md).

- GET /legacy-develop/v1/universes/{universeId}/teamcreate — Gets TeamCreate settings for an Roblox.Platform.Universes.IUniverse.
- PATCH /legacy-develop/v1/universes/{universeId}/teamcreate — Edit team create settings for a universe.
- DELETE /legacy-develop/v1/universes/{universeId}/teamcreate/memberships — Removes a user from a TeamCreate permissions list.
- GET /legacy-develop/v1/universes/multiget/teamcreate — Gets TeamCreate settings for multiple universes specified by Ids
- POST /place-annotations-service/v1/channel-preference
- POST /place-annotations-service/v1/get-channel-preference
- POST /place-annotations-service/v1/get-place-preference
- POST /place-annotations-service/v1/place-preference
- GET develop.roblox.com/v1/universes/{universeId}/teamcreate — Gets TeamCreate settings for an Roblox.Platform.Universes.IUniverse. *(legacy page, use `GET https://apis.roblox.com/legacy-develop/v1/universes/{universeId}/teamcreate`)*
- PATCH develop.roblox.com/v1/universes/{universeId}/teamcreate — Edit team create settings for a universe. *(legacy page, use `PATCH https://apis.roblox.com/legacy-develop/v1/universes/{universeId}/teamcreate`)*
- DELETE develop.roblox.com/v1/universes/{universeId}/teamcreate/memberships — Removes a user from a TeamCreate permissions list. *(legacy page, use `DELETE https://apis.roblox.com/legacy-develop/v1/universes/{universeId}/teamcreate/memberships`)*
- GET develop.roblox.com/v1/universes/multiget/teamcreate — Gets TeamCreate settings for multiple universes specified by Ids *(legacy page, use `GET https://apis.roblox.com/legacy-develop/v1/universes/multiget/teamcreate`)*

## Endpoints

### GET /legacy-develop/v1/universes/multiget/teamcreate

Gets TeamCreate settings for multiple universes specified by Ids

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `legacy-team-collaboration:manage`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `ids` | query | `integer[]` | Yes | The universe Ids. |

**Responses:**

- `200`: OK → `Roblox.Web.WebAPI.Models.ApiArrayResponse_Roblox.Api.Develop.Models.UniverseTeamCreateSettingsModel_`
- `400`: Roblox.Api.Develop.ResponseEnums.TeamCreateErrors.TooManyUniverseIdsSent
- `401`: 0: Authorization has been denied for this request.

**Response fields** (`Roblox.Web.WebAPI.Models.ApiArrayResponse_Roblox.Api.Develop.Models.UniverseTeamCreateSettingsModel_`)

See [Roblox.Web.WebAPI.Models.ApiArrayResponse_Roblox.Api.Develop.Models.UniverseTeamCreateSettingsModel_](#roblox-web-webapi-models-apiarrayresponse-roblox-api-develop-models-universeteamcreatesettingsmodel-) in Models.

**Response example:**
```json
{
  "data": [
    {
      "id": 0,
      "isEnabled": false
    }
  ]
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 500/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/legacy-develop/v1/universes/multiget/teamcreate?ids={VALUE}"
```

### GET /legacy-develop/v1/universes/{universeId}/teamcreate

Gets TeamCreate settings for an Roblox.Platform.Universes.IUniverse.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `legacy-team-collaboration:manage`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universeId` | path | `integer` | Yes | The universe Id. |

**Responses:**

- `200`: OK → `Roblox.Api.Develop.Models.Response.TeamCreateSettingsResponse`
- `400`: Roblox.Api.Develop.ResponseEnums.TeamCreateErrors.InvalidUniverse
- `401`: 0: Authorization has been denied for this request.
- `403`: Roblox.Api.Develop.ResponseEnums.TeamCreateErrors.Unauthorized

**Response fields** (`Roblox.Api.Develop.Models.Response.TeamCreateSettingsResponse`)

See [Roblox.Api.Develop.Models.Response.TeamCreateSettingsResponse](#roblox-api-develop-models-response-teamcreatesettingsresponse) in Models.

**Response example:**
```json
{
  "isEnabled": false
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 500/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/legacy-develop/v1/universes/{UNIVERSEID}/teamcreate"
```

### PATCH /legacy-develop/v1/universes/{universeId}/teamcreate

Edit team create settings for a universe.

Enables, or disables team create for a universe.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `legacy-team-collaboration:manage`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universeId` | path | `integer` | Yes | The universe Id. |

**Request Body:** `application/json` — Type: `Roblox.Api.Develop.Models.UpdateTeamCreateSettingsRequest`

See [Roblox.Api.Develop.Models.UpdateTeamCreateSettingsRequest](#roblox-api-develop-models-updateteamcreatesettingsrequest) in Models.

**Request example:**
```json
{
  "isEnabled": false
}
```

**Responses:**

- `200`: OK → `Roblox.Web.WebAPI.ApiEmptyResponseModel`
- `400`: Roblox.Api.Develop.ResponseEnums.TeamCreateErrors.InvalidUniverse
- `401`: 0: Authorization has been denied for this request.
- `403`: Roblox.Api.Develop.ResponseEnums.TeamCreateErrors.Unauthorized 0: Token Validation Failed

**Response fields** (`Roblox.Web.WebAPI.ApiEmptyResponseModel`)

See [Roblox.Web.WebAPI.ApiEmptyResponseModel](#roblox-web-webapi-apiemptyresponsemodel) in Models.

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 500/minute

**Example:**
```bash
curl -X PATCH -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/legacy-develop/v1/universes/{UNIVERSEID}/teamcreate" \
  -H "Content-Type: application/json" \
  -d '{
  "isEnabled": false
}'
```

### DELETE /legacy-develop/v1/universes/{universeId}/teamcreate/memberships

Removes a user from a TeamCreate permissions list.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `legacy-team-collaboration:manage`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universeId` | path | `integer` | Yes | The universe Id. |

**Request Body:** `application/json` — Type: `Roblox.Api.Develop.Models.TeamCreateMembershipRequest`

See [Roblox.Api.Develop.Models.TeamCreateMembershipRequest](#roblox-api-develop-models-teamcreatemembershiprequest) in Models.

**Request example:**
```json
{
  "userId": 0
}
```

**Responses:**

- `200`: OK → `Roblox.Web.WebAPI.ApiEmptyResponseModel`
- `400`: Roblox.Api.Develop.ResponseEnums.TeamCreateErrors.InvalidUniverse OR Roblox.Api.Develop.ResponseEnums.TeamCreateErrors.InvalidUser
- `401`: 0: Authorization has been denied for this request.
- `403`: Roblox.Api.Develop.ResponseEnums.TeamCreateErrors.TeamCreateDisabled 0: Token Validation Failed

**Response fields** (`Roblox.Web.WebAPI.ApiEmptyResponseModel`)

See [Roblox.Web.WebAPI.ApiEmptyResponseModel](#roblox-web-webapi-apiemptyresponsemodel) in Models.

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 500/minute

**Example:**
```bash
curl -X DELETE -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/legacy-develop/v1/universes/{UNIVERSEID}/teamcreate/memberships" \
  -H "Content-Type: application/json" \
  -d '{
  "userId": 0
}'
```

### POST /place-annotations-service/v1/channel-preference

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `universe.place:write`

**Request Body:** `application/json` — Type: `ChannelPreferenceRequest`

See [ChannelPreferenceRequest](#channelpreferencerequest) in Models.

**Request example:**
```json
{
  "userId": 0,
  "placeId": 0,
  "channelId": "string",
  "channelContentPreference": 0
}
```

**Responses:**

- `200`: OK → `ChannelPreferenceResponse`
- `401`: Unauthorized → `OperationErrorResponse`
- `403`: Forbidden → `OperationErrorResponse`

**Response fields** (`ChannelPreferenceResponse`)

See [ChannelPreferenceResponse](#channelpreferenceresponse) in Models.

**Response example:**
```json
{
  "userId": 0,
  "placeId": 0,
  "channelId": "string",
  "channelContentPreference": 0
}
```

**Error handling:** `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 1000/minute

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/place-annotations-service/v1/channel-preference" \
  -H "Content-Type: application/json" \
  -d '{
  "userId": 0,
  "placeId": 0,
  "channelId": "string",
  "channelContentPreference": 0
}'
```

### POST /place-annotations-service/v1/get-channel-preference

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `universe.place:read`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `channelId` | query | `string` | No |  |
| `placeId` | query | `integer` | No |  |
| `userId` | query | `integer` | No |  |

**Responses:**

- `200`: OK → `ChannelPreferenceResponse`
- `401`: Unauthorized → `OperationErrorResponse`
- `403`: Forbidden → `OperationErrorResponse`

**Response fields** (`ChannelPreferenceResponse`)

See [ChannelPreferenceResponse](#channelpreferenceresponse) in Models.

**Response example:**
```json
{
  "userId": 0,
  "placeId": 0,
  "channelId": "string",
  "channelContentPreference": 0
}
```

**Error handling:** `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 1000/minute

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/place-annotations-service/v1/get-channel-preference"
```

### POST /place-annotations-service/v1/get-place-preference

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `universe.place:read`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `placeId` | query | `integer` | No |  |
| `userId` | query | `integer` | No |  |

**Responses:**

- `200`: OK → `PlacePreferenceResponse`
- `401`: Unauthorized → `OperationErrorResponse`
- `403`: Forbidden → `OperationErrorResponse`

**Response fields** (`PlacePreferenceResponse`)

See [PlacePreferenceResponse](#placepreferenceresponse) in Models.

**Response example:**
```json
{
  "userId": 0,
  "placeId": 0,
  "placeContentPreference": 0
}
```

**Error handling:** `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 1000/minute

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/place-annotations-service/v1/get-place-preference"
```

### POST /place-annotations-service/v1/place-preference

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `universe.place:write`

**Request Body:** `application/json` — Type: `PlacePreferenceRequest`

See [PlacePreferenceRequest](#placepreferencerequest) in Models.

**Request example:**
```json
{
  "userId": 0,
  "placeId": 0,
  "placeContentPreference": 0
}
```

**Responses:**

- `200`: OK → `PlacePreferenceResponse`
- `401`: Unauthorized → `OperationErrorResponse`
- `403`: Forbidden → `OperationErrorResponse`

**Response fields** (`PlacePreferenceResponse`)

See [PlacePreferenceResponse](#placepreferenceresponse) in Models.

**Response example:**
```json
{
  "userId": 0,
  "placeId": 0,
  "placeContentPreference": 0
}
```

**Error handling:** `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 1000/minute

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/place-annotations-service/v1/place-preference" \
  -H "Content-Type: application/json" \
  -d '{
  "userId": 0,
  "placeId": 0,
  "placeContentPreference": 0
}'
```

## Models

### Roblox.Web.WebAPI.Models.ApiArrayResponse_Roblox.Api.Develop.Models.UniverseTeamCreateSettingsModel_

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `data` | `Roblox.Api.Develop.Models.UniverseTeamCreateSettingsModel[]` | No |  |

### Roblox.Api.Develop.Models.Response.TeamCreateSettingsResponse

Team create settings

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `isEnabled` | `boolean` | No | Whether or not the universe should be enabled for team create |

### Roblox.Api.Develop.Models.UpdateTeamCreateSettingsRequest

Team create settings request

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `isEnabled` | `boolean` | No | Whether or not the universe should be enabled for team create |

### Roblox.Api.Develop.Models.TeamCreateMembershipRequest

Request model for a TeamCreate membership

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `userId` | `integer` | No | The id of the user. |

### ChannelPreferenceRequest

Request format for POST /v1/channel-preference

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `userId` | `integer` | Yes | The User ID of the requesting user. |
| `placeId` | `integer` | Yes | The place the channel is associated with. |
| `channelId` | `string` | Yes | The channel the preference is being added to. |
| `channelContentPreference` | `ChannelContentPreference` | Yes | Type of channel content preference.  0 = None  1 = All  2 = Unknown |

### ChannelPreferenceResponse

Response for POST /v1/channel-preference and GET /v1/channel-preference

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `userId` | `integer` | Yes | The User ID of the user. |
| `placeId` | `integer` | Yes | The place the channel is associated with. |
| `channelId` | `string` | Yes | The channel the preference is associated with. |
| `channelContentPreference` | `ChannelContentPreference` | Yes | Type of channel content preference.  0 = None  1 = All  2 = Unknown |

### OperationErrorResponse

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `code` | `integer` | Output only |  |
| `error` | `string` | Output only |  |
| `message` | `string` | No |  |

### PlacePreferenceResponse

Response for POST /v1/place-preference and GET /v1/place-preference

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `userId` | `integer` | Yes | The User ID of the user. |
| `placeId` | `integer` | Yes | The place the preference is associated with. |
| `placeContentPreference` | `PlaceContentPreference` | Yes | Type of place content preference.  0 = None  1 = All  2 = MentionsAndReplies  3 = Unknown |

### PlacePreferenceRequest

Request format for POST /v1/place-preference

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `userId` | `integer` | Yes | The User ID of the requesting user. |
| `placeId` | `integer` | Yes | The place the preference is being added to. |
| `placeContentPreference` | `PlaceContentPreference` | Yes | Type of place content preference.  0 = None  1 = All  2 = MentionsAndReplies  3 = Unknown |

### PlaceContentPreference

Type of preference. Used to determine what types of notifications a user is sent for a given place.

0 = None

1 = All

2 = MentionsAndReplies

3 = Unknown

Values: `0`, `1`, `2`, `3`

### ChannelContentPreference

Type of preference. Used to determine what types of notifications a user is sent for a given channel.

0 = None

1 = All

2 = Unknown

Values: `0`, `1`, `2`

### Roblox.Api.Develop.Models.UniverseTeamCreateSettingsModel

Team create settings of a universe

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | `integer` | No | Id of the universe. |
| `isEnabled` | `boolean` | No | Whether or not the universe is enabled for team create |