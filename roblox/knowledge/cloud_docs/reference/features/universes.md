---
name: "Universes"
last_updated: 2026-12-14T17:58:11Z
type: feature
api_base_url: "https://apis.roblox.com"
endpoints: 15
legacy_endpoints: 25
auth: [api-key, oauth2, cookie]
description: "Manage experiences (universes), publish updates, and communicate with live servers"
---

# Universes

Manage experiences (universes), publish updates, and communicate with live servers. See the [Messaging Usage Guide](/docs/en-us/cloud/guides/usage-messaging.md) and [Place Publishing Guide](/docs/en-us/cloud/guides/usage-place-publishing.md).

Common use cases include:

- **Cross-Server Messaging**: [Send announcements](#Cloud_PublishUniverseMessage), trigger events, or update all players across servers using the Messaging Service
- User restrictions: [Ban or restrict users](#Cloud_UpdateUserRestriction__Using_Universes) from your experience at the universe or place level
- Playtester access: [List](#develop_get_v1_universes__universeId__configuration_playtesters), [add](#develop_post_v1_universes__universeId__configuration_playtesters), or [remove](#develop_delete_v1_universes__universeId__configuration_playtesters) playtesters for a universe
- Service configuration and usage: [Retrieve](#ServiceEfficiencyApi_GetConsumerConfigurationsByUniverse) or [update](#ServiceEfficiencyApi_UpdateConsumerConfigurationsByUniverse) consumer configuration, and [retrieve live monthly free-tier usage](#ServiceEfficiencyApi_GetConsumerUsages) for a universe
- Subscription management: [Retrieve a subscription](#Cloud_GetSubscription) for a subscription product in your experience
- Ownership transfer: [List permissible target groups](#User_ListPermissibleGroupsForExperienceTransfer), [check group eligibility](#Transfer_GetGroupEligibility), [get the latest transfer](#Transfer_GetLatestTransferForResource), [list invalid targets](#Transfer_ListInvalidTargetsForResource), and [cancel](#Transfer_CancelTransfer) or [reject](#Transfer_RejectTransfer) a transfer
- Experience and place creation: [Create an experience](#Places_CreateUniverse) from a template place and [add a place](#Places_CreatePlaceUserAuth) to an existing experience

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

Every endpoint in this feature. Endpoints marked *(legacy page)* are deprecated, have a recommended replacement, are served from a legacy domain instead of the base URL, or accept only cookie authentication. They are documented on [Universes (legacy)](/docs/cloud/reference/features/universes-legacy.md).

- GET /cloud/v2/universes/{universe_id}/subscription-products/{subscription_product_id}/subscriptions/{subscription_id} — Get Subscription
- GET /cloud/v2/universes/{universeId} — Get Universe
- PATCH /cloud/v2/universes/{universeId} — Update Universe
- POST /cloud/v2/universes/{universeId}:publishMessage — Publish Universe Message
- POST /cloud/v2/universes/{universeId}:restartServers — Restart Universe Servers
- GET /cloud/v2/universes/{universeId}/secrets — List Secrets
- POST /cloud/v2/universes/{universeId}/secrets — Create Secret
- PATCH /cloud/v2/universes/{universeId}/secrets/{secretId} — Update Secret
- DELETE /cloud/v2/universes/{universeId}/secrets/{secretId} — Delete Secret
- GET /cloud/v2/universes/{universeId}/secrets/public-key — Get Public Key
- POST /legacy-develop/v1/universes/{universeId}/activate — Activates a universes.
- POST /legacy-develop/v1/universes/{universeId}/deactivate — Deactivates a universe.
- GET /legacy-develop/v1/universes/{universeId}/permissions — Returns list of granted and declined permissions related to the universe with the id universeId for authenticated user
- GET /legacy-develop/v1/universes/multiget/permissions — Returns an array of granted and declined permissions related to the universes with the ids in ids for the authenticated user.
- POST /messaging-service/v1/universes/{universeId}/topics/{topic} — Publish a cross-server message to a universe *(legacy page, use `POST /cloud/v2/universes/{universeId}:publishMessage`)*
- POST /universes/v1/universes/create — Creates an experience from a template place, owned by the caller or by a group.
- GET games.roblox.com/v1/games — Gets a list of games' detail *(legacy page)*
- GET games.roblox.com/v1/games/games-product-info — Gets a list of games' product info, used to purchase a game *(legacy page)*
- GET games.roblox.com/v1/games/recommendations/game/{universeId} — Get games recommendations based on a given universe *(legacy page)*
- GET develop.roblox.com/v1/gametemplates — Gets a page of templates that can be used to start off making games. *(legacy page)*
- GET develop.roblox.com/v1/universes/{universeId} — Gets a Roblox.Api.Develop.Models.UniverseModel. *(legacy page)*
- POST develop.roblox.com/v1/universes/{universeId}/activate — Activates a universes. *(legacy page, use `POST https://apis.roblox.com/legacy-develop/v1/universes/{universeId}/activate`)*
- GET develop.roblox.com/v1/universes/{universeId}/activation-eligibility — Returns the result of various checks for a user's eligibility to activate a given universe from private to public universeId for authenticated user *(legacy page)*
- GET develop.roblox.com/v1/universes/{universeId}/configuration — Get settings for an owned universe. *(legacy page)*
- PATCH develop.roblox.com/v1/universes/{universeId}/configuration — Update universe settings for an owned universe. *(legacy page, use `PATCH https://develop.roblox.com/v2/universes/{universeId}/configuration`)*
- GET develop.roblox.com/v1/universes/{universeId}/configuration/playtesters — Get the list of playtesters for an owned universe. *(legacy page)*
- POST develop.roblox.com/v1/universes/{universeId}/configuration/playtesters — Add playtesters to an owned universe. Existing ids are ignored (additive union). *(legacy page)*
- DELETE develop.roblox.com/v1/universes/{universeId}/configuration/playtesters — Remove playtesters from an owned universe. *(legacy page)*
- POST develop.roblox.com/v1/universes/{universeId}/configuration/playtesters/eligibility — Check whether each candidate user can currently be added as a private playtester. *(legacy page)*
- POST develop.roblox.com/v1/universes/{universeId}/deactivate — Deactivates a universe. *(legacy page, use `POST https://apis.roblox.com/legacy-develop/v1/universes/{universeId}/deactivate`)*
- GET develop.roblox.com/v1/universes/{universeId}/permissions — Returns list of granted and declined permissions related to the universe with the id universeId for authenticated user *(legacy page, use `GET https://apis.roblox.com/legacy-develop/v1/universes/{universeId}/permissions`)*
- GET economycreatorstats.roblox.com/v1/universes/{universeId}/stats — Get statistics data for a universe. *(legacy page)*
- GET develop.roblox.com/v1/universes/multiget — Gets a list of universes. *(legacy page)*
- GET develop.roblox.com/v1/universes/multiget/permissions — Returns an array of granted and declined permissions related to the universes with the ids in ids for the authenticated user. *(legacy page, use `GET https://apis.roblox.com/legacy-develop/v1/universes/multiget/permissions`)*
- GET develop.roblox.com/v1/universes/user-public-publish-eligibility — Returns the result of various checks for a user's eligibility to publish a public universe *(legacy page)*
- GET develop.roblox.com/v1/user/universes — Gets a list of universes for the authenticated user. *(legacy page)*
- GET groups.roblox.com/v2/{entityType}/{entityId}/permissions/resolved — Gets the permissions that the caller has on a group, or on an entity of the group. When you omit entityType and entityId, the entity is the group. When you omit groupId, the entity type must be universes. The caller must be authenticated. *(legacy page)*
- GET gameinternationalization.roblox.com/v2/supported-languages/games/{gameId} — Get the supported languages for a game. *(legacy page)*
- PATCH develop.roblox.com/v2/universes/{universeId}/configuration — Update universe settings for an owned universe. V2 Contains data for avatar scale and asset override. *(legacy page)*
- GET games.roblox.com/v2/users/{userId}/games — Gets games created by the specified user. *(legacy page)*

## Endpoints

### GET /cloud/v2/universes/{universeId}

Get Universe

Gets the specified universe.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universeId` | path | `string` | Yes | The universe ID. |

**Responses:**

- `200`: OK → `Universe`

**Response fields** (`Universe`)

See [Universe](#universe) in Models.

**Response example:**
```json
{
  "path": "string",
  "createTime": "2024-01-01T00:00:00Z",
  "updateTime": "2024-01-01T00:00:00Z",
  "displayName": "string",
  "description": "string",
  "user": "string",
  "group": "string",
  "visibility": "PUBLIC",
  "facebookSocialLink": {
    "title": "string",
    "uri": "string"
  },
  "twitterSocialLink": {
    "title": "string",
    "uri": "string"
  },
  "youtubeSocialLink": {
    "title": "string",
    "uri": "string"
  },
  "twitchSocialLink": {
    "title": "string",
    "uri": "string"
  },
  "discordSocialLink": {
    "title": "string",
    "uri": "string"
  },
  "robloxGroupSocialLink": {
    "title": "string",
    "uri": "string"
  },
  "guildedSocialLink": {
    "title": "string",
    "uri": "string"
  },
  "voiceChatEnabled": false,
  "ageRating": "AGE_RATING_ALL",
  "privateServerPriceRobux": 0,
  "desktopEnabled": false,
  "mobileEnabled": false,
  "tabletEnabled": false,
  "consoleEnabled": false,
  "vrEnabled": false,
  "rootPlace": "string",
  "templateRootPlace": "string"
}
```

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 1000/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud/v2/universes/{UNIVERSEID}"
```

### PATCH /cloud/v2/universes/{universeId}

Update Universe

Updates the specified universe.
            
This method is guaranteed to return all updated fields.
This method may additionally return the full resource.
            
Note: `displayName` and `description` can't be changed here. Update the root place's `displayName` and
`description` instead (`PATCH /cloud/v2/universes/{universeId}/places/{placeId}`).

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `universe:write`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universeId` | path | `string` | Yes | The universe ID. |
| `updateMask` | query | `string` | No | The list of fields to update. Updatable fields are `voiceChatEnabled`, `privateServerPriceRobux`, `desktopEnabled`, `mobileEnabled`, `tabletEnabled`, `consoleEnabled`, `vrEnabled`, and the social links (`facebookSocialLink`, `twitterSocialLink`, `youtubeSocialLink`, `twitchSocialLink`, `discordSocialLink`, `robloxGroupSocialLink`, and `guildedSocialLink`, or their `uri` and `title` subfields). Other Universe fields are accepted but not applied. Paths that aren't Universe fields return `INVALID_ARGUMENT`. |

**Request Body:** `application/json` — Type: `Universe`

See [Universe](#universe) in Models.

**Request example:**
```json
{
  "facebookSocialLink": {
    "title": "string",
    "uri": "string"
  },
  "twitterSocialLink": {
    "title": "string",
    "uri": "string"
  },
  "youtubeSocialLink": {
    "title": "string",
    "uri": "string"
  },
  "twitchSocialLink": {
    "title": "string",
    "uri": "string"
  },
  "discordSocialLink": {
    "title": "string",
    "uri": "string"
  },
  "robloxGroupSocialLink": {
    "title": "string",
    "uri": "string"
  },
  "guildedSocialLink": {
    "title": "string",
    "uri": "string"
  },
  "voiceChatEnabled": false,
  "privateServerPriceRobux": 0,
  "desktopEnabled": false,
  "mobileEnabled": false,
  "tabletEnabled": false,
  "consoleEnabled": false,
  "vrEnabled": false
}
```

**Responses:**

- `200`: OK → `Universe`

**Response fields** (`Universe`)

See [Universe](#universe) in Models.

**Response example:**
```json
{
  "path": "string",
  "createTime": "2024-01-01T00:00:00Z",
  "updateTime": "2024-01-01T00:00:00Z",
  "displayName": "string",
  "description": "string",
  "user": "string",
  "group": "string",
  "visibility": "PUBLIC",
  "facebookSocialLink": {
    "title": "string",
    "uri": "string"
  },
  "twitterSocialLink": {
    "title": "string",
    "uri": "string"
  },
  "youtubeSocialLink": {
    "title": "string",
    "uri": "string"
  },
  "twitchSocialLink": {
    "title": "string",
    "uri": "string"
  },
  "discordSocialLink": {
    "title": "string",
    "uri": "string"
  },
  "robloxGroupSocialLink": {
    "title": "string",
    "uri": "string"
  },
  "guildedSocialLink": {
    "title": "string",
    "uri": "string"
  },
  "voiceChatEnabled": false,
  "ageRating": "AGE_RATING_ALL",
  "privateServerPriceRobux": 0,
  "desktopEnabled": false,
  "mobileEnabled": false,
  "tabletEnabled": false,
  "consoleEnabled": false,
  "vrEnabled": false,
  "rootPlace": "string",
  "templateRootPlace": "string"
}
```

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 1000/minute

**Example:**
```bash
curl -X PATCH -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud/v2/universes/{UNIVERSEID}" \
  -H "Content-Type: application/json" \
  -d '{"facebookSocialLink":{"title":"string","uri":"string"},"twitterSocialLink":{"title":"string","uri":"string"},"youtubeSocialLink":{"title":"string","uri":"string"},"twitchSocialLink":{"title":"string","uri":"string"},"discordSocialLink":{"title":"string","uri":"string"},"robloxGroupSocialLink":{"title":"string","uri":"string"},"guildedSocialLink":{"title":"string","uri":"string"},"voiceChatEnabled":false,"privateServerPriceRobux":0,"desktopEnabled":false,"mobileEnabled":false,"vrEnabled":false}'
```

### GET /cloud/v2/universes/{universeId}/secrets

List Secrets

Lists all secrets defined for a universe.
Secret content is not returned for security reasons - only metadata such as ID, domain, creation and update timestamps are included.

Only the owner of the universe can list secrets. For group-owned universes, only the group owner or authorized
members can list secrets.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `universe.secret:read`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universeId` | path | `integer` | Yes | The universe ID |
| `limit` | query | `integer` | No | Number of secrets to return per page (1-500, default 10) |
| `cursor` | query | `string` | No | Pagination cursor from previous response |

**Responses:**

- `200`: OK → `SecretPaginatedList`
- `400`: Bad Request → `SecretsStoreService.ProblemDetails`
- `403`: Forbidden → `SecretsStoreService.ProblemDetails`

**Response fields** (`SecretPaginatedList`)

See [SecretPaginatedList](#secretpaginatedlist) in Models.

**Response example:**
```json
{
  "secrets": [
    {
      "id": "string",
      "secret": "string",
      "key_id": "string",
      "domain": "string",
      "create_time": "2024-01-01T00:00:00Z",
      "update_time": "2024-01-01T00:00:00Z"
    }
  ],
  "nextPageCursor": "string",
  "previousPageCursor": "string"
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 120/minute, perOauth2Authorization: 120/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud/v2/universes/{UNIVERSEID}/secrets"
```

### POST /cloud/v2/universes/{universeId}/secrets

Create Secret

Creates a new secret. A maximum of 500 secrets per universe is allowed.
            
Only the owner of the universe can create secrets. For group-owned universes, only the group owner or authorized
members can create secrets.
            
To encrypt the secret:
1. Get the public key using the Get Public Key endpoint
2. Encrypt your secret using LibSodium sealed box
3. Base64 encode the encrypted content

Include the key_id from the public key response in the request.

For an example, see the [Secrets store guide](https://create.roblox.com/docs/cloud/guides/secrets-store).

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `universe.secret:write`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universeId` | path | `integer` | Yes | The universe ID |

**Request Body:** `application/json` — Type: `Secret`

See [Secret](#secret) in Models.

**Request example:**
```json
{
  "id": "string",
  "secret": "string",
  "key_id": "string",
  "domain": "string",
  "create_time": "2024-01-01T00:00:00Z",
  "update_time": "2024-01-01T00:00:00Z"
}
```

**Responses:**

- `201`: Created → `Secret`
- `400`: Bad Request → `SecretsStoreService.ProblemDetails`
- `403`: Forbidden → `SecretsStoreService.ProblemDetails`
- `409`: Conflict → `SecretsStoreService.ProblemDetails`

**Response fields** (`Secret`)

See [Secret](#secret) in Models.

**Response example:**
```json
{
  "id": "string",
  "secret": "string",
  "key_id": "string",
  "domain": "string",
  "create_time": "2024-01-01T00:00:00Z",
  "update_time": "2024-01-01T00:00:00Z"
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 120/minute, perOauth2Authorization: 120/minute

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud/v2/universes/{UNIVERSEID}/secrets" \
  -H "Content-Type: application/json" \
  -d '{
  "id": "string",
  "secret": "string",
  "key_id": "string",
  "domain": "string",
  "create_time": "2024-01-01T00:00:00Z",
  "update_time": "2024-01-01T00:00:00Z"
}'
```

### GET /cloud/v2/universes/{universeId}/secrets/public-key

Get Public Key

Retrieves the public key for a universe. You need this key to encrypt secret content 
before sending it to Roblox.

Only the owner of the universe can retrieve the public key. For group-owned universes, only the group owner or
authorized members can retrieve the public key.

The secret id field is static and always returns "public-key".

The returned public key in the secret field is universe-specific and derived from a master key using the universe ID.
Use this key with LibSodium sealed box encryption to encrypt your secret content before 
creating or updating secrets.

Include the key_id from the public key response in the request to create or update a secret.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `universe.secret:read`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universeId` | path | `integer` | Yes | The universe ID |

**Responses:**

- `200`: OK → `Secret`
- `400`: Bad Request → `SecretsStoreService.ProblemDetails`
- `403`: Forbidden → `SecretsStoreService.ProblemDetails`

**Response fields** (`Secret`)

See [Secret](#secret) in Models.

**Response example:**
```json
{
  "id": "string",
  "secret": "string",
  "key_id": "string",
  "domain": "string",
  "create_time": "2024-01-01T00:00:00Z",
  "update_time": "2024-01-01T00:00:00Z"
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 120/minute, perOauth2Authorization: 120/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud/v2/universes/{UNIVERSEID}/secrets/public-key"
```

### PATCH /cloud/v2/universes/{universeId}/secrets/{secretId}

Update Secret

Updates an existing secret.

Only the owner of the universe can update secrets. For group-owned universes, only the group owner or authorized
members can update secrets.

Only the secret content, key_id, and domain can be updated - the secret ID cannot be changed.

To encrypt the updated secret:
1. Get the current public key using the GetPublicKey endpoint
2. Encrypt your new secret content using LibSodium sealed box
3. Base64 encode the encrypted content

Include the key_id from the public key response in the request.

For an example, see the [Secrets store guide](https://create.roblox.com/docs/cloud/guides/secrets-store).

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `universe.secret:write`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universeId` | path | `integer` | Yes | The universe ID |
| `secretId` | path | `string` | Yes | The ID of the secret to update |

**Request Body:** `application/json` — Type: `Secret`

See [Secret](#secret) in Models.

**Request example:**
```json
{
  "id": "string",
  "secret": "string",
  "key_id": "string",
  "domain": "string",
  "create_time": "2024-01-01T00:00:00Z",
  "update_time": "2024-01-01T00:00:00Z"
}
```

**Responses:**

- `200`: OK → `Secret`
- `400`: Bad Request → `SecretsStoreService.ProblemDetails`
- `403`: Forbidden → `SecretsStoreService.ProblemDetails`
- `404`: Not Found → `SecretsStoreService.ProblemDetails`

**Response fields** (`Secret`)

See [Secret](#secret) in Models.

**Response example:**
```json
{
  "id": "string",
  "secret": "string",
  "key_id": "string",
  "domain": "string",
  "create_time": "2024-01-01T00:00:00Z",
  "update_time": "2024-01-01T00:00:00Z"
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `403`: Verify your API key has the required scopes listed above. `404`: Check the ID format and the path. The resource may not exist. 

**Rate Limits:** perApiKeyOwner: 120/minute, perOauth2Authorization: 120/minute

**Example:**
```bash
curl -X PATCH -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud/v2/universes/{UNIVERSEID}/secrets/{SECRETID}" \
  -H "Content-Type: application/json" \
  -d '{
  "id": "string",
  "secret": "string",
  "key_id": "string",
  "domain": "string",
  "create_time": "2024-01-01T00:00:00Z",
  "update_time": "2024-01-01T00:00:00Z"
}'
```

### DELETE /cloud/v2/universes/{universeId}/secrets/{secretId}

Delete Secret

Permanently deletes a secret from a universe.

Only the owner of the universe can delete secrets. For group-owned universes, only the group owner or authorized
members can delete secrets.

This operation is irreversible. Make sure you no longer need the secret before deleting it.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `universe.secret:write`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universeId` | path | `integer` | Yes | The universe ID |
| `secretId` | path | `string` | Yes | The ID of the secret to delete |

**Responses:**

- `200`: OK
- `400`: Bad Request → `SecretsStoreService.ProblemDetails`
- `403`: Forbidden → `SecretsStoreService.ProblemDetails`
- `404`: Not Found → `SecretsStoreService.ProblemDetails`

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `403`: Verify your API key has the required scopes listed above. `404`: Check the ID format and the path. The resource may not exist. 

**Rate Limits:** perApiKeyOwner: 120/minute, perOauth2Authorization: 120/minute

**Example:**
```bash
curl -X DELETE -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud/v2/universes/{UNIVERSEID}/secrets/{SECRETID}"
```

### POST /cloud/v2/universes/{universeId}:publishMessage

Publish Universe Message

Publishes a message to the universe's live servers.

Servers can consume messages via
[MessagingService](https://create.roblox.com/docs/reference/engine/classes/MessagingService).

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `universe-messaging-service:publish`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universeId` | path | `string` | Yes | The universe ID. |

**Request Body:** `application/json` — Type: `Roblox_OpenCloud_Cloud_V2_PublishUniverseMessageRequest`

See [Roblox_OpenCloud_Cloud_V2_PublishUniverseMessageRequest](#roblox-opencloud-cloud-v2-publishuniversemessagerequest) in Models.

**Request example:**
```json
{
  "topic": "string",
  "message": "string"
}
```

**Responses:**

- `200`: OK → `Google_Protobuf_WellKnownTypes_Empty`

**Response fields** (`Google_Protobuf_WellKnownTypes_Empty`)

See [Google_Protobuf_WellKnownTypes_Empty](#google-protobuf-wellknowntypes-empty) in Models.

**Rate Limits:** perApiKeyOwner: 5000/minute, perOauth2Authorization: 5000/minute
**Rate Limit Note:** Messaging Service requests are subject to additional throttling limits described in the [Open Cloud guide for Messaging Service](https://create.roblox.com/docs/cloud/guides/usage-messaging#limits).

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud/v2/universes/{UNIVERSEID}:publishMessage" \
  -H "Content-Type: application/json" \
  -d '{
  "topic": "string",
  "message": "string"
}'
```

### POST /cloud/v2/universes/{universeId}:restartServers

Restart Universe Servers

Restarts active servers for a specific universe. Defaults to only
restarting servers running older versions, but can be configured to restart
all servers regardless of version. Used for releasing experience updates.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `universe:write`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universeId` | path | `string` | Yes | The universe ID. |

**Request Body:** `application/json` — Type: `RestartUniverseServersRequest`

See [RestartUniverseServersRequest](#restartuniverseserversrequest) in Models.

**Request example:**
```json
{
  "path": "string",
  "placeIds": [
    0
  ],
  "closeAllVersions": false,
  "bleedOffServers": false,
  "bleedOffDurationMinutes": 0
}
```

**Responses:**

- `200`: OK → `RestartUniverseServersResponse`

**Response fields** (`RestartUniverseServersResponse`)

See [RestartUniverseServersResponse](#restartuniverseserversresponse) in Models.

**Rate Limits:** perApiKeyOwner: 30/minute, perOauth2Authorization: 30/minute, perIp: 300/minute

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud/v2/universes/{UNIVERSEID}:restartServers" \
  -H "Content-Type: application/json" \
  -d '{
  "path": "string",
  "placeIds": [
    0
  ],
  "closeAllVersions": false,
  "bleedOffServers": false,
  "bleedOffDurationMinutes": 0
}'
```

### GET /cloud/v2/universes/{universe_id}/subscription-products/{subscription_product_id}/subscriptions/{subscription_id}

Get Subscription

Get the subscription.

The `universe.subscription-product.subscription:read` scope only allows
reading subscriptions of the user making the request. Because of this, the
subscription ID must match the user ID of the user making the request. Note
that this scope might be more relevant for OAuth 2.0 apps.

To read all subscriptions made by users for a particular universe, use the
`universe:write` scope instead.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `universe:write`, `universe.subscription-product.subscription:read`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universe_id` | path | `string` | Yes | The universe ID. |
| `subscription_product_id` | path | `string` | Yes | The subscription-product ID. |
| `subscription_id` | path | `string` | Yes | The subscription ID. |
| `view` | query | `VIEW_UNSPECIFIED \| BASIC \| FULL` | No | The view in which to retrieve the subscription.  Supports BASIC and FULL.  Defaults to BASIC.  Possible values:    \| Value \| Description \|   \| --- \| --- \|   \| VIEW_UNSPECIFIED \| The subscription view is not specified; the default will be used. \|   \| BASIC \| Includes only the `active` and `renewing` fields. \|   \| FULL \| Includes all fields. \| Valid values: `VIEW_UNSPECIFIED`, `BASIC`, `FULL` |

**Responses:**

- `200`: OK → `Roblox.Subscriptions.OpenCloud.V2.Subscription`

**Response fields** (`Roblox.Subscriptions.OpenCloud.V2.Subscription`)

See [Roblox.Subscriptions.OpenCloud.V2.Subscription](#roblox-subscriptions-opencloud-v2-subscription) in Models.

**Response example:**
```json
{
  "path": "string",
  "createTime": "2024-01-01T00:00:00Z",
  "updateTime": "2024-01-01T00:00:00Z",
  "active": false,
  "willRenew": false,
  "lastBillingTime": "2024-01-01T00:00:00Z",
  "nextRenewTime": "2024-01-01T00:00:00Z",
  "expireTime": "2024-01-01T00:00:00Z",
  "state": "SUBSCRIBED_WILL_RENEW",
  "expirationDetails": {
    "reason": "PRODUCT_INACTIVE"
  },
  "purchasePlatform": "DESKTOP",
  "paymentProvider": "STRIPE",
  "user": "string"
}
```

**Rate Limits:** perApiKeyOwner: 500/minute, perOauth2Authorization: 3/second, perIp: 5000/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud/v2/universes/{UNIVERSE_ID}/subscription-products/{SUBSCRIPTION_PRODUCT_ID}/subscriptions/{SUBSCRIPTION_ID}"
```

### GET /legacy-develop/v1/universes/multiget/permissions

Returns an array of granted and declined permissions related to the universes with the ids in ids for the authenticated user.

If a universe can not be found for a given ID (such as -1) it will be skipped.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `legacy-universe:manage`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `ids` | query | `integer[]` | Yes | The universe ids. |

**Responses:**

- `200`: OK → `Roblox.Web.WebAPI.Models.ApiArrayResponse_Roblox.Api.Develop.Models.UniverseIdPermissionsModel_`
- `400`: 8: No universe IDs sent to get. 9: Too many universe IDs sent to get, the limit is:
- `401`: 0: Authorization has been denied for this request.

**Response fields** (`Roblox.Web.WebAPI.Models.ApiArrayResponse_Roblox.Api.Develop.Models.UniverseIdPermissionsModel_`)

See [Roblox.Web.WebAPI.Models.ApiArrayResponse_Roblox.Api.Develop.Models.UniverseIdPermissionsModel_](#roblox-web-webapi-models-apiarrayresponse-roblox-api-develop-models-universeidpermissionsmodel-) in Models.

**Response example:**
```json
{
  "data": [
    {
      "universeId": 0,
      "canManage": false,
      "canCloudEdit": false
    }
  ]
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 500/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/legacy-develop/v1/universes/multiget/permissions?ids={VALUE}"
```

### POST /legacy-develop/v1/universes/{universeId}/activate

Activates a universes.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `legacy-universe:manage`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universeId` | path | `integer` | Yes | The universe id. |

**Responses:**

- `200`: OK → `Roblox.Web.WebAPI.ApiEmptyResponseModel`
- `400`: 1: The universe does not exist. 2: This universe does not have a root place.
- `401`: 0: Authorization has been denied for this request.
- `403`: 0: Token Validation Failed 3: You are not authorized to configure this universe. 6: The root place for this universe is under review and can not be activated. 7: Creator already has the maximum number of places active.

**Response fields** (`Roblox.Web.WebAPI.ApiEmptyResponseModel`)

See [Roblox.Web.WebAPI.ApiEmptyResponseModel](#roblox-web-webapi-apiemptyresponsemodel) in Models.

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 500/minute

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/legacy-develop/v1/universes/{UNIVERSEID}/activate"
```

### POST /legacy-develop/v1/universes/{universeId}/deactivate

Deactivates a universe.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `legacy-universe:manage`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universeId` | path | `integer` | Yes | The universe id. |

**Responses:**

- `200`: OK → `Roblox.Web.WebAPI.ApiEmptyResponseModel`
- `400`: 1: The universe does not exist. 2: This universe does not have a root place.
- `401`: 0: Authorization has been denied for this request.
- `403`: 0: Token Validation Failed 3: You are not authorized to configure this universe.

**Response fields** (`Roblox.Web.WebAPI.ApiEmptyResponseModel`)

See [Roblox.Web.WebAPI.ApiEmptyResponseModel](#roblox-web-webapi-apiemptyresponsemodel) in Models.

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 500/minute

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/legacy-develop/v1/universes/{UNIVERSEID}/deactivate"
```

### GET /legacy-develop/v1/universes/{universeId}/permissions

Returns list of granted and declined permissions related to the universe with the id universeId for authenticated user

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `legacy-universe:manage`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universeId` | path | `integer` | Yes | The universe id. |

**Responses:**

- `200`: OK → `Roblox.Api.Develop.Models.UniversePermissionsModel`
- `400`: 1: The universe does not exist.
- `401`: 0: Authorization has been denied for this request.

**Response fields** (`Roblox.Api.Develop.Models.UniversePermissionsModel`)

See [Roblox.Api.Develop.Models.UniversePermissionsModel](#roblox-api-develop-models-universepermissionsmodel) in Models.

**Response example:**
```json
{
  "canManage": false,
  "canCloudEdit": false
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 500/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/legacy-develop/v1/universes/{UNIVERSEID}/permissions"
```

### POST /universes/v1/universes/create

Creates an experience from a template place, owned by the caller or by a group.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `universe:write`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `groupId` | query | `integer` | No |  |

**Request Body:** `application/json` — Type: `CreateUniverseOperationRequest`

See [CreateUniverseOperationRequest](#createuniverseoperationrequest) in Models.

**Request example:**
```json
{
  "templatePlaceId": 0,
  "isPublish": false
}
```

**Responses:**

- `200`: OK → `CreateUniverseOperationResponse`

**Response fields** (`CreateUniverseOperationResponse`)

See [CreateUniverseOperationResponse](#createuniverseoperationresponse) in Models.

**Response example:**
```json
{
  "universeId": 0,
  "rootPlaceId": 0
}
```

**Rate Limits:** perApiKeyOwner: 300/minute, perOauth2Authorization: 300/minute, perIpApiKeyOverride: 300/minute, perIpOauth2Override: 300/minute

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/universes/v1/universes/create" \
  -H "Content-Type: application/json" \
  -d '{
  "templatePlaceId": 0,
  "isPublish": false
}'
```

## Models

### Universe

Represents a Roblox experience.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `path` | `string` | Output only | The resource path of the universe.              Format: `universes/{universe_id}` |
| `createTime` | `string` | Output only | The timestamp when the universe was created. |
| `updateTime` | `string` | Output only | The timestamp when the universe was last updated. |
| `displayName` | `string` | Output only | The name of the universe.              This field can be updated by updating the root place's name. |
| `description` | `string` | Output only | The description of the universe.              This field can be updated by updating the root place's description. |
| `user` | `string` | Output only | The universe is user-owned. |
| `group` | `string` | No |  *(immutable)* The universe is group-owned. |
| `visibility` | `Universe_Visibility` | Output only | Whether or not the universe is publicly accessible. |
| `facebookSocialLink` | `Universe_SocialLink` | No | The Facebook social link. |
| `twitterSocialLink` | `Universe_SocialLink` | No | The Twitter social link. |
| `youtubeSocialLink` | `Universe_SocialLink` | No | The Youtube social link. |
| `twitchSocialLink` | `Universe_SocialLink` | No | The Twitch social link. |
| `discordSocialLink` | `Universe_SocialLink` | No | The Discord social link. |
| `robloxGroupSocialLink` | `Universe_SocialLink` | No | The Roblox group social link. |
| `guildedSocialLink` | `Universe_SocialLink` | No | The Guilded social link. |
| `voiceChatEnabled` | `boolean` | No | Whether or not voice chat is enabled for users in the Experience.              Updating this value will not affect active servers. |
| `ageRating` | `Universe_AgeRating` | Output only | The age rating of this universe. |
| `privateServerPriceRobux` | `integer` | No | Represents the price in Robux of private servers.              If unset, private servers are not supported for this universe.              Can only be disabled when using a field mask.              Setting to null will disable all active private servers.              Changing the price will cancel all private server subscriptions. |
| `desktopEnabled` | `boolean` | No | Whether or not players can join the Experience via Desktop. |
| `mobileEnabled` | `boolean` | No | Whether or not players can join the Experience via Mobile. |
| `tabletEnabled` | `boolean` | No | Whether or not players can join the Experience via Tablet. |
| `consoleEnabled` | `boolean` | No | Whether or not players can join the Experience via Console. |
| `vrEnabled` | `boolean` | No | Whether or not players can join the Experience via VR. |
| `rootPlace` | `string` | Output only | The resource path of the root place of this universe Format: universes/{universe_id}/places/{place_id} |
| `templateRootPlace` | `string` | Yes |  *(immutable)* The resource path of the template place, used for CreateUniverse. The root place of the newly-created universe will be a clone of this template. A list of the valid template places can be obtained from ListTemplatePlaces. Format: universes/{universe_id}/places/{place_id} |

### SecretPaginatedList

Wrapper for the paginated collection output.
Complies with the REST conventions, containing
next/previous page, and a data field containing the actual list.
            
Needed only to simplify JSON serialization, and can technically
be AutoMapper-ed from the EaaS or any other data provider.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `secrets` | `Secret[]` | No | Gets the actual list of items to return |
| `nextPageCursor` | `string` | No | Gets the cursor where the pagination stopped after fetching `data`. `null` if there is no more data available. |
| `previousPageCursor` | `string` | No | Gets the cursor pointing at the previous page. `null` when it's the first page. |

### SecretsStoreService.ProblemDetails

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `type` | `string` | No |  |
| `title` | `string` | No |  |
| `status` | `integer` | No |  |
| `detail` | `string` | No |  |
| `instance` | `string` | No |  |

### Secret

Universe-specific secret, identified by `id`, and belonging to a specific `environment`.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | `string` | No | The user-specified secret name. Examples: "aws", "gcp", "discord".  Static when getting the public key for a universe.  Must be alphanumeric or underscore, 1-64 characters, not starting with a number. |
| `secret` | `string` | No | The binary secret content. Examples: API key content (text), private keys.  When created, the secret must be encrypted using LibSodium sealed box and encoded in base64 with the universe's public key.  Contains the public key when getting the public key for a universe. |
| `key_id` | `string` | No | Encryption key identifier. Identifies the key that was used to encrypt the secret content. |
| `domain` | `string` | No | The domain wildcard that restricts the purpose of the key.   You can restrict the URLs callable via HttpService to a specific domain, e.g. "api.example.com" or "*.myservice.org".  An empty or null domain means that the secret is a private key and cannot be transformed with addPrefix/addSuffix or sent as a header or URL.  In order to make the secret accessible for all domains, use "*" |
| `create_time` | `string` | No | Date and time when the secret was originally created. |
| `update_time` | `string` | No | Date and time when the secret was last updated |

### Roblox_OpenCloud_Cloud_V2_PublishUniverseMessageRequest

Publish a message on the specified topic.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `topic` | `string` | Yes | The topic on which to publish the message. |
| `message` | `string` | Yes | The message to publish. |

### RestartUniverseServersRequest

Restarts all of the universe's servers.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `path` | `string` | No | The path of the universe.              Format: `universes/{universe_id}` |
| `placeIds` | `integer[]` | No | The place IDs to update. If none are specified, all active places in the universe will be updated. |
| `closeAllVersions` | `boolean` | No | If true, players from servers running both old and new place versions will be restarted. If false, restarts all active servers for a specific universe if and only if a new version of the experience has been published. |
| `bleedOffServers` | `boolean` | No | If true, matchmaking to servers will stop, but servers will stay up for bleed_off_duration_minutes before shutting down. This setting gives players time to naturally migrate to the newer version. If false, servers will immediately start shutting down. |
| `bleedOffDurationMinutes` | `integer` | No | If bleed_off_servers is true, how long (in minutes) old servers are allowed to stay up before shutting them down. Valid values: 1-60 minutes. |

### Roblox.Subscriptions.OpenCloud.V2.Subscription

Represents a user's subscription to a subscription product. The
subscription ID is the same as the user ID of the user who subscribed.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `path` | `string` | No | The resource path of the subscription.  Format: `universes/{universe_id}/subscription-products/{subscription_product_id}/subscriptions/{subscription_id}` |
| `createTime` | `string` | Output only | The timestamp when the subscription was created. |
| `updateTime` | `string` | Output only | The timestamp when the subscription was last updated. |
| `active` | `boolean` | Output only | Whether the subscription is active.  This is equivalent  to whether `state` is equal to SUBSCRIBED_WILL_RENEW, SUBSCRIBED_WILL_NOT_RENEW, or SUBSCRIBED_RENEWAL_PAYMENT_PENDING. |
| `willRenew` | `boolean` | Output only | Whether the subscription will renew.  This is equivalent to whether `state` is equal to SUBSCRIBED_WILL_RENEW or SUBSCRIBED_RENEWAL_PAYMENT_PENDING. |
| `lastBillingTime` | `string` | Output only | The timestamp when the subscription was last billed. |
| `nextRenewTime` | `string` | Output only | The timestamp when the subscription will next be automatically renewed. |
| `expireTime` | `string` | Output only | The timestamp when the subscription will, or did, expire. |
| `state` | `STATE_UNSPECIFIED \| SUBSCRIBED_WILL_RENEW \| SUBSCRIBED_WILL_NOT_RENEW \| SUBSCRIBED_RENEWAL_PAYMENT_PENDING \| EXPIRED` | Output only | The state of the subscription.  Possible values:    \| Value \| Description \|   \| --- \| --- \|   \| STATE_UNSPECIFIED \| The subscription state is unspecified. \|   \| SUBSCRIBED_WILL_RENEW \| The subscription is active and will be automatically renewed at `next_renew_time`. \|   \| SUBSCRIBED_WILL_NOT_RENEW \| The subscription is active but will not be automatically renewed. \|   \| SUBSCRIBED_RENEWAL_PAYMENT_PENDING \| The subscription is active and within the renewal grace period pending payment confirmation. \|   \| EXPIRED \| The subscription has expired.  See `expiration_details` for more information. \| |
| `expirationDetails` | `Roblox.Subscriptions.OpenCloud.V2.Subscription_ExpirationDetails` | No | Information about the expiration of the subscription. |
| `purchasePlatform` | `PURCHASE_PLATFORM_UNSPECIFIED \| DESKTOP \| MOBILE` | Output only | The platform on which the subscription was purchased.  Possible values:    \| Value \| Description \|   \| --- \| --- \|   \| PURCHASE_PLATFORM_UNSPECIFIED \| The purchase platform is unspecified. \|   \| DESKTOP \| The subscription was purchased on the Roblox website. \|   \| MOBILE \| The subscription was purchased on the Roblox mobile app. \| |
| `paymentProvider` | `string enum (6 values)` | Output only | The payment provider used to purchase the subscription.  Possible values:    \| Value \| Description \|   \| --- \| --- \|   \| PAYMENT_PROVIDER_UNSPECIFIED \| The payment provider is unspecified. \|   \| STRIPE \| The subscription was purchased using Stripe. \|   \| APPLE \| The subscription was purchased using Apple. \|   \| GOOGLE \| The subscription was purchased using Google. \|   \| ROBLOX_CREDIT \| The subscription was purchased using Roblox Credit. \|   \| ROBUX \| The subscription was purchased using Robux. \| Values: PAYMENT_PROVIDER_UNSPECIFIED, STRIPE, APPLE, GOOGLE, ROBLOX_CREDIT, ROBUX |
| `user` | `string` | No |  *(immutable)* The user who subscribed to the subscription. |

### Roblox.Web.WebAPI.Models.ApiArrayResponse_Roblox.Api.Develop.Models.UniverseIdPermissionsModel_

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `data` | `Roblox.Api.Develop.Models.UniverseIdPermissionsModel[]` | No |  |

### Roblox.Api.Develop.Models.UniversePermissionsModel

A model containing information about a universe permissions

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `canManage` | `boolean` | No | Determines whether or not consumer can manage the target universe |
| `canCloudEdit` | `boolean` | No | Determines whether or not consumer can cloud the target universe This is only nullable/optional in the context of https://develop.roblox.com/docs#!/Universes/get_v1_universes_universeId_context_permissions endpoint which is consumed only internally. It should be computed and set for all other usages. |

### CreateUniverseOperationRequest

request for Roblox.UniversesApi.CreateUniverseOperation

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `templatePlaceId` | `integer` | No |  |
| `isPublish` | `boolean` | No |  |

### CreateUniverseOperationResponse

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `universeId` | `integer` | No |  |
| `rootPlaceId` | `integer` | No |  |

### Roblox.Api.Develop.Models.UniverseIdPermissionsModel

A model containing information about a universe permissions

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `universeId` | `integer` | No | The universe Id these permissions reference |
| `canManage` | `boolean` | No | Determines whether or not consumer can manage the target universe |
| `canCloudEdit` | `boolean` | No | Determines whether or not consumer can cloud the target universe This is only nullable/optional in the context of https://develop.roblox.com/docs#!/Universes/get_v1_universes_universeId_context_permissions endpoint which is consumed only internally. It should be computed and set for all other usages. |

### Roblox.Subscriptions.OpenCloud.V2.Subscription_ExpirationDetails

Information about the expiration of a subscription.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `reason` | `string enum (6 values)` | No | The reason the subscription expired.  Possible values:    \| Value \| Description \|   \| --- \| --- \|   \| EXPIRATION_REASON_UNSPECIFIED \| The expiration reason is unspecified. \|   \| PRODUCT_INACTIVE \| The subscription product is inactive. \|   \| PRODUCT_DELETED \| The subscription product is deleted. \|   \| SUBSCRIBER_CANCELLED \| The subscriber cancelled the subscription. \|   \| SUBSCRIBER_REFUNDED \| The subscriber requested a refund. \|   \| LAPSED \| The subscriber’s payment was not received. \| Values: EXPIRATION_REASON_UNSPECIFIED, PRODUCT_INACTIVE, PRODUCT_DELETED, SUBSCRIBER_CANCELLED, SUBSCRIBER_REFUNDED, LAPSED |

### Universe_Visibility

Represents whether or not the Universe is publicly accessible.

Values: `VISIBILITY_UNSPECIFIED`, `PUBLIC`, `PRIVATE`

### Universe_SocialLink

A social link that may be associated with the universe.
            
Can only be removed when using a field mask.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `title` | `string` | No | The title of the social link. |
| `uri` | `string` | No | The uri of the social link. |

### Universe_AgeRating

Supported age ratings for the universe. This field is read only.

Values: `AGE_RATING_UNSPECIFIED`, `AGE_RATING_ALL`, `AGE_RATING_9_PLUS`, `AGE_RATING_13_PLUS`, `AGE_RATING_17_PLUS`