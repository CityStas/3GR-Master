---
name: "Matchmaking"
last_updated: 2026-12-14T17:58:11Z
type: feature
api_base_url: "https://apis.roblox.com"
endpoints: 25
legacy_endpoints: 8
auth: [api-key, oauth2, cookie]
description: "Configure and manage matchmaking for your experiences"
---

# Matchmaking

Configure and manage matchmaking for your experiences. Matchmaking APIs help you create fair, balanced matches by considering player skill, preferences, and latency.

Common use cases include:

- Player attributes: [Define](#post_matchmaking_api_v1_matchmaking_player_attribute) and [manage](#patch_matchmaking_api_v1_matchmaking_player_attribute__attributeId_) custom player attributes for matching (skill level, preferences, etc.)
- Scoring configuration: [Create](#post_matchmaking_api_v1_matchmaking_scoring_configuration) and [tune](#patch_matchmaking_api_v1_matchmaking_scoring_configuration__scoringConfigurationId_) scoring configurations that determine match quality
- Instance control: [Shut down game instances](#post_matchmaking_api_v1_game_instances_shutdown) for maintenance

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

Every endpoint in this feature. Endpoints marked *(legacy page)* are deprecated, have a recommended replacement, are served from a legacy domain instead of the base URL, or accept only cookie authentication. They are documented on [Matchmaking (legacy)](/docs/cloud/reference/features/matchmaking-legacy.md).

- GET /matchmaking-api/v1/client-status — Get the client-status
- POST /matchmaking-api/v1/client-status — Set the client-status
- POST /matchmaking-api/v1/game-instances/forecast-update — Forecast the outcome of launching an update *(legacy page, use `GET /server-management/v1/universes/{universeId}/restarts:forecast`)*
- GET /matchmaking-api/v1/game-instances/get-update-status — Get the rollout status of an update *(legacy page, use `GET /server-management/v1/universes/{universeId}/restarts`)*
- POST /matchmaking-api/v1/game-instances/launch-update — Launch a game update *(legacy page, use `POST /server-management/v1/universes/{universeId}/restarts`)*
- POST /matchmaking-api/v1/game-instances/shutdown — Shutdown game instances.
- POST /matchmaking-api/v1/matchmaking/player-attribute — Create a PlayerAttributeDefinition.
- PATCH /matchmaking-api/v1/matchmaking/player-attribute/{attributeId} — Update the PlayerAttributeDefinition specified by attributeId.
- DELETE /matchmaking-api/v1/matchmaking/player-attribute/{attributeId} — Delete the PlayerAttributeDefinition specified by attributeId.
- GET /matchmaking-api/v1/matchmaking/player-attributes/{universeId} — List all PlayerAttributeDefinitions of a universe.
- POST /matchmaking-api/v1/matchmaking/scoring-configuration — Creates a matchmaking scoring configuration.
- GET /matchmaking-api/v1/matchmaking/scoring-configuration/{scoringConfigurationId} — Updates a matchmaking scoring configuration.
- PATCH /matchmaking-api/v1/matchmaking/scoring-configuration/{scoringConfigurationId} — Updates a matchmaking scoring configuration.
- DELETE /matchmaking-api/v1/matchmaking/scoring-configuration/{scoringConfigurationId} — Deletes a matchmaking scoring configuration.
- POST /matchmaking-api/v1/matchmaking/scoring-configuration/{scoringConfigurationId}/signals — Creates a matchmaking scoring configuration signal.
- PATCH /matchmaking-api/v1/matchmaking/scoring-configuration/{scoringConfigurationId}/signals/{signalName} — Updates a matchmaking scoring configuration signal.
- DELETE /matchmaking-api/v1/matchmaking/scoring-configuration/{scoringConfigurationId}/signals/{signalName} — Deletes a matchmaking scoring configuration custom signal.
- GET /matchmaking-api/v1/matchmaking/scoring-configuration/default-weights — Gets the default weights for matchmaking scoring signals.
- GET /matchmaking-api/v1/matchmaking/scoring-configuration/generate-mock-servers — Generates mock servers with random matchmaking signal values.
- POST /matchmaking-api/v1/matchmaking/scoring-configuration/place — Sets a matchmaking scoring configuration for a place.
- DELETE /matchmaking-api/v1/matchmaking/scoring-configuration/place/{placeId} — Removes the matchmaking scoring configuration for a place.
- GET /matchmaking-api/v1/matchmaking/scoring-configurations/{universeId} — List all matchmaking scoring configurations for a universe.
- GET /matchmaking-api/v1/matchmaking/scoring-configurations/{universeId}/places — List all places with a matchmaking scoring configuration for a universe.
- POST /matchmaking-api/v1/matchmaking/server-attribute — Create a ServerAttributeDefinition.
- PATCH /matchmaking-api/v1/matchmaking/server-attribute/{attributeId} — Update the ServerAttributeDefinition specified by attributeId.
- DELETE /matchmaking-api/v1/matchmaking/server-attribute/{attributeId} — Delete the ServerAttributeDefinition specified by attributeId.
- GET /matchmaking-api/v1/matchmaking/server-attributes/{universeId} — List all ServerAttributeDefinitions of a universe.
- GET /matchmaking-api/v1/matchmaking/universe/{universeId}/feature-flags — Gets feature flags for a customized matchmaking for a given universe.
- GET /matchmaking-api/v1/matchmaking/universe/{universeId}/start-place — Gets the start place override for a universe. *(legacy page)*
- POST /matchmaking-api/v1/matchmaking/universe/{universeId}/start-place — Sets (creates or updates) the start place override for a universe. *(legacy page)*
- PATCH /matchmaking-api/v1/matchmaking/universe/{universeId}/start-place — Turns the start place override for a universe on or off. A new override starts turned off. *(legacy page)*
- DELETE /matchmaking-api/v1/matchmaking/universe/{universeId}/start-place — Deletes the start place override for a universe. *(legacy page)*
- GET /matchmaking-api/v1/matchmaking/universe/{universeId}/start-place/test — Tests a user's saved start place in a universe against the place checks gamejoin makes. *(legacy page)*

## Endpoints

### GET /matchmaking-api/v1/client-status

Get the client-status

**Auth:** 

**Request Body:** `application/json` — Type: `ClientStatusGetRequest`

See [ClientStatusGetRequest](#clientstatusgetrequest) in Models.

**Request example:**
```json
{
  "browserTrackerId": 0
}
```

**Responses:**

- `200`: OK

**Example:**
```bash
curl -H "Authorization: Bearer $ROBLOX_ACCESS_TOKEN" \
  "https://apis.roblox.com/matchmaking-api/v1/client-status" \
  -H "Content-Type: application/json" \
  -d '{
  "browserTrackerId": 0
}'
```

### POST /matchmaking-api/v1/client-status

Set the client-status

**Auth:** 

**Request Body:** `application/json` — Type: `ClientStatusSetRequest`

See [ClientStatusSetRequest](#clientstatussetrequest) in Models.

**Request example:**
```json
{
  "status": "string",
  "browserTrackerId": 0
}
```

**Responses:**

- `200`: OK

**Example:**
```bash
curl -X POST -H "Authorization: Bearer $ROBLOX_ACCESS_TOKEN" \
  "https://apis.roblox.com/matchmaking-api/v1/client-status" \
  -H "Content-Type: application/json" \
  -d '{
  "status": "string",
  "browserTrackerId": 0
}'
```

### POST /matchmaking-api/v1/game-instances/shutdown

Shutdown game instances.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `universe:write`

**Request Body:** `application/json` — Type: `ShutdownGameInstancesRequest`

See [ShutdownGameInstancesRequest](#shutdowngameinstancesrequest) in Models.

**Request example:**
```json
{
  "placeId": 0,
  "privateServerId": 0,
  "gameId": "string"
}
```

**Responses:**

- `200`: OK → `ShutdownGameInstancesResponse`

**Response fields** (`ShutdownGameInstancesResponse`)

See [ShutdownGameInstancesResponse](#shutdowngameinstancesresponse) in Models.

**Response example:**
```json
{
  "placeId": 0,
  "privateServerId": 0,
  "gameId": "string"
}
```

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIpApiKeyOverride: 100/minute, perIpOauth2Override: 100/minute

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/matchmaking-api/v1/game-instances/shutdown" \
  -H "Content-Type: application/json" \
  -d '{
  "placeId": 0,
  "privateServerId": 0,
  "gameId": "string"
}'
```

### POST /matchmaking-api/v1/matchmaking/player-attribute

Create a PlayerAttributeDefinition.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `universe.matchmaking-configuration:write`

**Request Body:** `application/json` — Type: `CreateMatchmakingPlayerAttributeDefinitionRequest`

See [CreateMatchmakingPlayerAttributeDefinitionRequest](#creatematchmakingplayerattributedefinitionrequest) in Models.

**Request example:**
```json
{
  "universeId": 0,
  "name": "string",
  "dataType": "Bool",
  "defaultValue": {
    "boolValue": false,
    "numericValue": 0,
    "stringValue": "string",
    "type": "Bool"
  },
  "attributeValueLocation": {
    "locationCase": "DataStoreLocation",
    "dataStoreLocation": {
      "dataStoreName": "string",
      "scope": "string",
      "keyTemplate": "string",
      "valuePath": "string"
    }
  }
}
```

**Responses:**

- `200`: OK → `CreateMatchmakingPlayerAttributeDefinitionResponse`

**Response fields** (`CreateMatchmakingPlayerAttributeDefinitionResponse`)

See [CreateMatchmakingPlayerAttributeDefinitionResponse](#creatematchmakingplayerattributedefinitionresponse) in Models.

**Response example:**
```json
{
  "playerAttributeDefinition": {
    "id": "string",
    "universeId": 0,
    "name": "string",
    "dataType": "Bool",
    "defaultValue": {
      "boolValue": false,
      "numericValue": 0,
      "stringValue": "string",
      "type": "Bool"
    },
    "attributeValueLocation": {
      "locationCase": "DataStoreLocation",
      "dataStoreLocation": "..."
    },
    "createdTime": "2024-01-01T00:00:00Z",
    "updatedTime": "2024-01-01T00:00:00Z"
  }
}
```

**Rate Limits:** perApiKeyOwner: 100/minute, perIpApiKeyOverride: 100/minute

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/matchmaking-api/v1/matchmaking/player-attribute" \
  -H "Content-Type: application/json" \
  -d '{"universeId":0,"name":"string","dataType":"Bool","defaultValue":{"boolValue":false,"numericValue":0,"stringValue":"string","type":"Bool"},"attributeValueLocation":{"locationCase":"DataStoreLocation","dataStoreLocation":{"dataStoreName":"string","scope":"string","keyTemplate":"string","valuePath":"string"}}}'
```

### PATCH /matchmaking-api/v1/matchmaking/player-attribute/{attributeId}

Update the PlayerAttributeDefinition specified by attributeId.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `universe.matchmaking-configuration:write`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `attributeId` | path | `string` | Yes |  |

**Request Body:** `application/json` — Type: `UpdateMatchmakingPlayerAttributeDefinitionRequest`

See [UpdateMatchmakingPlayerAttributeDefinitionRequest](#updatematchmakingplayerattributedefinitionrequest) in Models.

**Request example:**
```json
{
  "attributeId": "string",
  "defaultValue": {
    "boolValue": false,
    "numericValue": 0,
    "stringValue": "string",
    "type": "Bool"
  },
  "attributeValueLocation": {
    "locationCase": "DataStoreLocation",
    "dataStoreLocation": {
      "dataStoreName": "string",
      "scope": "string",
      "keyTemplate": "string",
      "valuePath": "string"
    }
  }
}
```

**Responses:**

- `200`: OK → `UpdateMatchmakingPlayerAttributeDefinitionResponse`

**Response fields** (`UpdateMatchmakingPlayerAttributeDefinitionResponse`)

See [UpdateMatchmakingPlayerAttributeDefinitionResponse](#updatematchmakingplayerattributedefinitionresponse) in Models.

**Response example:**
```json
{
  "playerAttributeDefinition": {
    "id": "string",
    "universeId": 0,
    "name": "string",
    "dataType": "Bool",
    "defaultValue": {
      "boolValue": false,
      "numericValue": 0,
      "stringValue": "string",
      "type": "Bool"
    },
    "attributeValueLocation": {
      "locationCase": "DataStoreLocation",
      "dataStoreLocation": "..."
    },
    "createdTime": "2024-01-01T00:00:00Z",
    "updatedTime": "2024-01-01T00:00:00Z"
  }
}
```

**Rate Limits:** perApiKeyOwner: 100/minute, perIpApiKeyOverride: 100/minute

**Example:**
```bash
curl -X PATCH -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/matchmaking-api/v1/matchmaking/player-attribute/{ATTRIBUTEID}" \
  -H "Content-Type: application/json" \
  -d '{"attributeId":"string","defaultValue":{"boolValue":false,"numericValue":0,"stringValue":"string","type":"Bool"},"attributeValueLocation":{"locationCase":"DataStoreLocation","dataStoreLocation":{"dataStoreName":"string","scope":"string","keyTemplate":"string","valuePath":"string"}}}'
```

### DELETE /matchmaking-api/v1/matchmaking/player-attribute/{attributeId}

Delete the PlayerAttributeDefinition specified by attributeId.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `universe.matchmaking-configuration:write`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `attributeId` | path | `string` | Yes |  |

**Responses:**

- `200`: OK → `DeleteMatchmakingPlayerAttributeDefinitionResponse`

**Response fields** (`DeleteMatchmakingPlayerAttributeDefinitionResponse`)

See [DeleteMatchmakingPlayerAttributeDefinitionResponse](#deletematchmakingplayerattributedefinitionresponse) in Models.

**Rate Limits:** perApiKeyOwner: 100/minute, perIpApiKeyOverride: 100/minute

**Example:**
```bash
curl -X DELETE -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/matchmaking-api/v1/matchmaking/player-attribute/{ATTRIBUTEID}"
```

### GET /matchmaking-api/v1/matchmaking/player-attributes/{universeId}

List all PlayerAttributeDefinitions of a universe.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `universe.matchmaking-configuration:read`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universeId` | path | `integer` | Yes |  |

**Responses:**

- `200`: OK → `ListMatchmakingPlayerAttributeDefinitionsResponse`

**Response fields** (`ListMatchmakingPlayerAttributeDefinitionsResponse`)

See [ListMatchmakingPlayerAttributeDefinitionsResponse](#listmatchmakingplayerattributedefinitionsresponse) in Models.

**Response example:**
```json
{
  "playerAttributeSchema": [
    {
      "id": "string",
      "universeId": 0,
      "name": "string",
      "dataType": "Bool",
      "defaultValue": "...",
      "attributeValueLocation": "...",
      "createdTime": "2024-01-01T00:00:00Z",
      "updatedTime": "2024-01-01T00:00:00Z"
    }
  ]
}
```

**Rate Limits:** perApiKeyOwner: 100/minute, perIpApiKeyOverride: 100/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/matchmaking-api/v1/matchmaking/player-attributes/{UNIVERSEID}"
```

### POST /matchmaking-api/v1/matchmaking/scoring-configuration

Creates a matchmaking scoring configuration.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `universe.matchmaking-configuration:write`

**Request Body:** `application/json` — Type: `CreateMatchmakingScoringConfigurationRequest`

See [CreateMatchmakingScoringConfigurationRequest](#creatematchmakingscoringconfigurationrequest) in Models.

**Request example:**
```json
{
  "universeId": 0,
  "name": "string",
  "matchmakingSignalWeights": {
    "Invalid": 0,
    "Occupancy": 0,
    "Age": 0,
    "Language": 0,
    "Latency": 0,
    "PreferredPlayers": 0,
    "VoiceChat": 0,
    "DeviceType": 0,
    "PlayHistory": 0,
    "TextChat": 0
  },
  "customSignalWeights": "...",
  "template": "NotApplicable"
}
```

**Responses:**

- `200`: OK → `CreateMatchmakingScoringConfigurationResponse`

**Response fields** (`CreateMatchmakingScoringConfigurationResponse`)

See [CreateMatchmakingScoringConfigurationResponse](#creatematchmakingscoringconfigurationresponse) in Models.

**Response example:**
```json
{
  "scoringConfiguration": {
    "id": "string",
    "name": "string",
    "signalWeights": {
      "Invalid": "...",
      "Occupancy": "...",
      "Age": "...",
      "Language": "...",
      "Latency": "...",
      "PreferredPlayers": "...",
      "VoiceChat": "...",
      "DeviceType": "...",
      "PlayHistory": "...",
      "TextChat": "..."
    },
    "customSignals": "...",
    "createdTime": "2024-01-01T00:00:00Z",
    "updatedTime": "2024-01-01T00:00:00Z"
  }
}
```

**Rate Limits:** perApiKeyOwner: 100/minute, perIpApiKeyOverride: 100/minute

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/matchmaking-api/v1/matchmaking/scoring-configuration" \
  -H "Content-Type: application/json" \
  -d '{"universeId":0,"name":"string","matchmakingSignalWeights":{"Invalid":0,"Occupancy":0,"Age":0,"Language":0,"Latency":0,"PreferredPlayers":0,"VoiceChat":0,"DeviceType":0,"PlayHistory":0,"TextChat":0},"customSignalWeights":"...","template":"NotApplicable"}'
```

### GET /matchmaking-api/v1/matchmaking/scoring-configuration/default-weights

Gets the default weights for matchmaking scoring signals.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `universe.matchmaking-configuration:read`

**Responses:**

- `200`: OK → `GetMatchmakingScoringDefaultWeightsResponse`

**Response fields** (`GetMatchmakingScoringDefaultWeightsResponse`)

See [GetMatchmakingScoringDefaultWeightsResponse](#getmatchmakingscoringdefaultweightsresponse) in Models.

**Response example:**
```json
{
  "weights": {
    "Invalid": 0,
    "Occupancy": 0,
    "Age": 0,
    "Language": 0,
    "Latency": 0,
    "PreferredPlayers": 0,
    "VoiceChat": 0,
    "DeviceType": 0,
    "PlayHistory": 0,
    "TextChat": 0
  }
}
```

**Rate Limits:** perApiKeyOwner: 100/minute, perIpApiKeyOverride: 100/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/matchmaking-api/v1/matchmaking/scoring-configuration/default-weights"
```

### GET /matchmaking-api/v1/matchmaking/scoring-configuration/generate-mock-servers

Generates mock servers with random matchmaking signal values.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `universe.matchmaking-configuration:read`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `count` | query | `integer` | No | The number of mock servers to generate, from 1 to 100. |
| `capacity` | query | `integer` | No | The capacity of each mock server, from 1 to 1000. |
| `playerAge` | query | `integer` | No | The joining player's age. Must be 0 or greater. |
| `playerPlayHistory` | query | `number` | No | The joining player's play history. Must be 0 or greater. |
| `isPlayerVoiceChatEnabled` | query | `boolean` | No | Whether the joining player has voice chat enabled. |

**Responses:**

- `200`: OK → `GenerateMockServerSignalValuesResponse`

**Response fields** (`GenerateMockServerSignalValuesResponse`)

See [GenerateMockServerSignalValuesResponse](#generatemockserversignalvaluesresponse) in Models.

**Response example:**
```json
{
  "exampleGameSignalValues": [
    {
      "capacity": 0,
      "occupancy": 0,
      "hasPreferredPlayers": false,
      "playerAge": 0,
      "serverAveragePlayerAge": 0,
      "commonLanguagePlayers": 0,
      "latency": 0,
      "commonDevicePlayers": 0,
      "playerPlayHistory": 0,
      "serverAveragePlayHistory": 0,
      "commonVoicePlayers": 0,
      "commonTextChatPlayers": 0
    }
  ]
}
```

**Rate Limits:** perApiKeyOwner: 100/minute, perIpApiKeyOverride: 100/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/matchmaking-api/v1/matchmaking/scoring-configuration/generate-mock-servers"
```

### POST /matchmaking-api/v1/matchmaking/scoring-configuration/place

Sets a matchmaking scoring configuration for a place.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `universe.matchmaking-configuration:write`

**Request Body:** `application/json` — Type: `SetPlaceMatchmakingScoringConfigurationRequest`

See [SetPlaceMatchmakingScoringConfigurationRequest](#setplacematchmakingscoringconfigurationrequest) in Models.

**Request example:**
```json
{
  "placeId": 0,
  "scoringConfigurationId": "string"
}
```

**Responses:**

- `200`: OK → `SetMatchmakingScoringConfigurationResponse`

**Response fields** (`SetMatchmakingScoringConfigurationResponse`)

See [SetMatchmakingScoringConfigurationResponse](#setmatchmakingscoringconfigurationresponse) in Models.

**Response example:**
```json
{
  "scoringConfiguration": {
    "id": "string",
    "name": "string",
    "signalWeights": {
      "Invalid": "...",
      "Occupancy": "...",
      "Age": "...",
      "Language": "...",
      "Latency": "...",
      "PreferredPlayers": "...",
      "VoiceChat": "...",
      "DeviceType": "...",
      "PlayHistory": "...",
      "TextChat": "..."
    },
    "customSignals": "...",
    "createdTime": "2024-01-01T00:00:00Z",
    "updatedTime": "2024-01-01T00:00:00Z"
  }
}
```

**Rate Limits:** perApiKeyOwner: 100/minute, perIpApiKeyOverride: 100/minute

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/matchmaking-api/v1/matchmaking/scoring-configuration/place" \
  -H "Content-Type: application/json" \
  -d '{
  "placeId": 0,
  "scoringConfigurationId": "string"
}'
```

### DELETE /matchmaking-api/v1/matchmaking/scoring-configuration/place/{placeId}

Removes the matchmaking scoring configuration for a place.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `universe.matchmaking-configuration:write`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `placeId` | path | `integer` | Yes |  |

**Responses:**

- `200`: OK → `RemovePlaceMatchmakingScoringConfigurationResponse`

**Response fields** (`RemovePlaceMatchmakingScoringConfigurationResponse`)

See [RemovePlaceMatchmakingScoringConfigurationResponse](#removeplacematchmakingscoringconfigurationresponse) in Models.

**Rate Limits:** perApiKeyOwner: 100/minute, perIpApiKeyOverride: 100/minute

**Example:**
```bash
curl -X DELETE -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/matchmaking-api/v1/matchmaking/scoring-configuration/place/{PLACEID}"
```

### GET /matchmaking-api/v1/matchmaking/scoring-configuration/{scoringConfigurationId}

Updates a matchmaking scoring configuration.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `universe.matchmaking-configuration:read`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `scoringConfigurationId` | path | `string` | Yes |  |

**Responses:**

- `200`: OK → `GetMatchmakingScoringConfigurationResponse`

**Response fields** (`GetMatchmakingScoringConfigurationResponse`)

See [GetMatchmakingScoringConfigurationResponse](#getmatchmakingscoringconfigurationresponse) in Models.

**Response example:**
```json
{
  "scoringConfiguration": {
    "id": "string",
    "name": "string",
    "signalWeights": {
      "Invalid": "...",
      "Occupancy": "...",
      "Age": "...",
      "Language": "...",
      "Latency": "...",
      "PreferredPlayers": "...",
      "VoiceChat": "...",
      "DeviceType": "...",
      "PlayHistory": "...",
      "TextChat": "..."
    },
    "customSignals": "...",
    "createdTime": "2024-01-01T00:00:00Z",
    "updatedTime": "2024-01-01T00:00:00Z"
  }
}
```

**Rate Limits:** perApiKeyOwner: 100/minute, perIpApiKeyOverride: 100/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/matchmaking-api/v1/matchmaking/scoring-configuration/{SCORINGCONFIGURATIONID}"
```

### PATCH /matchmaking-api/v1/matchmaking/scoring-configuration/{scoringConfigurationId}

Updates a matchmaking scoring configuration.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `universe.matchmaking-configuration:write`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `scoringConfigurationId` | path | `string` | Yes |  |

**Request Body:** `application/json` — Type: `UpdateMatchmakingScoringConfigurationRequest`

See [UpdateMatchmakingScoringConfigurationRequest](#updatematchmakingscoringconfigurationrequest) in Models.

**Request example:**
```json
{
  "scoringConfigurationId": "string",
  "name": "string",
  "matchmakingSignalWeights": {
    "Invalid": 0,
    "Occupancy": 0,
    "Age": 0,
    "Language": 0,
    "Latency": 0,
    "PreferredPlayers": 0,
    "VoiceChat": 0,
    "DeviceType": 0,
    "PlayHistory": 0,
    "TextChat": 0
  },
  "customSignalWeights": "..."
}
```

**Responses:**

- `200`: OK → `UpdateMatchmakingScoringConfigurationResponse`

**Response fields** (`UpdateMatchmakingScoringConfigurationResponse`)

See [UpdateMatchmakingScoringConfigurationResponse](#updatematchmakingscoringconfigurationresponse) in Models.

**Response example:**
```json
{
  "scoringConfiguration": {
    "id": "string",
    "name": "string",
    "signalWeights": {
      "Invalid": "...",
      "Occupancy": "...",
      "Age": "...",
      "Language": "...",
      "Latency": "...",
      "PreferredPlayers": "...",
      "VoiceChat": "...",
      "DeviceType": "...",
      "PlayHistory": "...",
      "TextChat": "..."
    },
    "customSignals": "...",
    "createdTime": "2024-01-01T00:00:00Z",
    "updatedTime": "2024-01-01T00:00:00Z"
  }
}
```

**Rate Limits:** perApiKeyOwner: 100/minute, perIpApiKeyOverride: 100/minute

**Example:**
```bash
curl -X PATCH -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/matchmaking-api/v1/matchmaking/scoring-configuration/{SCORINGCONFIGURATIONID}" \
  -H "Content-Type: application/json" \
  -d '{"scoringConfigurationId":"string","name":"string","matchmakingSignalWeights":{"Invalid":0,"Occupancy":0,"Age":0,"Language":0,"Latency":0,"PreferredPlayers":0,"VoiceChat":0,"DeviceType":0,"PlayHistory":0,"TextChat":0},"customSignalWeights":"..."}'
```

### DELETE /matchmaking-api/v1/matchmaking/scoring-configuration/{scoringConfigurationId}

Deletes a matchmaking scoring configuration.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `universe.matchmaking-configuration:write`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `scoringConfigurationId` | path | `string` | Yes |  |

**Responses:**

- `200`: OK → `DeleteMatchmakingScoringConfigurationResponse`

**Response fields** (`DeleteMatchmakingScoringConfigurationResponse`)

See [DeleteMatchmakingScoringConfigurationResponse](#deletematchmakingscoringconfigurationresponse) in Models.

**Rate Limits:** perApiKeyOwner: 100/minute, perIpApiKeyOverride: 100/minute

**Example:**
```bash
curl -X DELETE -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/matchmaking-api/v1/matchmaking/scoring-configuration/{SCORINGCONFIGURATIONID}"
```

### POST /matchmaking-api/v1/matchmaking/scoring-configuration/{scoringConfigurationId}/signals

Creates a matchmaking scoring configuration signal.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `universe.matchmaking-configuration:write`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `scoringConfigurationId` | path | `string` | Yes |  |

**Request Body:** `application/json` — Type: `CreateCustomMatchmakingSignalRequest`

See [CreateCustomMatchmakingSignalRequest](#createcustommatchmakingsignalrequest) in Models.

**Request example:**
```json
{
  "scoringConfigurationId": "string",
  "signalConfiguration": {
    "name": "string",
    "weight": 0,
    "customSignalType": "PlayerCategorical",
    "playerCategoricalSignalConfiguration": {
      "playerAttribute": "...",
      "curveType": "PositiveLinear"
    },
    "serverCategoricalSignalConfiguration": {
      "serverAttribute": "...",
      "comparisonType": "EqualityToPlayer",
      "playerAttribute": "...",
      "constantValue": "string"
    },
    "serverNumericalSignalConfiguration": {
      "serverAttribute": "...",
      "comparisonType": "AbsoluteDifferentToPlayer",
      "maxRelevantDifference": 0,
      "constantValue": 0,
      "playerAttribute": "..."
    },
    "playerNumericalSignalConfiguration": {
      "playerAttribute": "...",
      "aggregation": "...",
      "comparisonType": "AbsoluteDifferentToPlayer",
      "maxRelevantDifference": 0,
      "constantValue": 0
    },
    "description": "string"
  }
}
```

**Responses:**

- `200`: OK → `CreateCustomMatchmakingSignalResponse`

**Response fields** (`CreateCustomMatchmakingSignalResponse`)

See [CreateCustomMatchmakingSignalResponse](#createcustommatchmakingsignalresponse) in Models.

**Response example:**
```json
{
  "scoringConfiguration": {
    "id": "string",
    "name": "string",
    "signalWeights": {
      "Invalid": "...",
      "Occupancy": "...",
      "Age": "...",
      "Language": "...",
      "Latency": "...",
      "PreferredPlayers": "...",
      "VoiceChat": "...",
      "DeviceType": "...",
      "PlayHistory": "...",
      "TextChat": "..."
    },
    "customSignals": "...",
    "createdTime": "2024-01-01T00:00:00Z",
    "updatedTime": "2024-01-01T00:00:00Z"
  }
}
```

**Rate Limits:** perApiKeyOwner: 100/minute, perIpApiKeyOverride: 100/minute

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/matchmaking-api/v1/matchmaking/scoring-configuration/{SCORINGCONFIGURATIONID}/signals" \
  -H "Content-Type: application/json" \
  -d '{"scoringConfigurationId":"string"}'
```

### PATCH /matchmaking-api/v1/matchmaking/scoring-configuration/{scoringConfigurationId}/signals/{signalName}

Updates a matchmaking scoring configuration signal.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `universe.matchmaking-configuration:write`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `scoringConfigurationId` | path | `string` | Yes |  |
| `signalName` | path | `string` | Yes |  |

**Request Body:** `application/json` — Type: `UpdateCustomMatchmakingSignalRequest`

See [UpdateCustomMatchmakingSignalRequest](#updatecustommatchmakingsignalrequest) in Models.

**Request example:**
```json
{
  "scoringConfigurationId": "string",
  "signalConfiguration": {
    "name": "string",
    "weight": 0,
    "customSignalType": "PlayerCategorical",
    "playerCategoricalSignalConfiguration": {
      "playerAttribute": "...",
      "curveType": "PositiveLinear"
    },
    "serverCategoricalSignalConfiguration": {
      "serverAttribute": "...",
      "comparisonType": "EqualityToPlayer",
      "playerAttribute": "...",
      "constantValue": "string"
    },
    "serverNumericalSignalConfiguration": {
      "serverAttribute": "...",
      "comparisonType": "AbsoluteDifferentToPlayer",
      "maxRelevantDifference": 0,
      "constantValue": 0,
      "playerAttribute": "..."
    },
    "playerNumericalSignalConfiguration": {
      "playerAttribute": "...",
      "aggregation": "...",
      "comparisonType": "AbsoluteDifferentToPlayer",
      "maxRelevantDifference": 0,
      "constantValue": 0
    },
    "description": "string"
  }
}
```

**Responses:**

- `200`: OK → `UpdateCustomMatchmakingSignalResponse`

**Response fields** (`UpdateCustomMatchmakingSignalResponse`)

See [UpdateCustomMatchmakingSignalResponse](#updatecustommatchmakingsignalresponse) in Models.

**Response example:**
```json
{
  "scoringConfiguration": {
    "id": "string",
    "name": "string",
    "signalWeights": {
      "Invalid": "...",
      "Occupancy": "...",
      "Age": "...",
      "Language": "...",
      "Latency": "...",
      "PreferredPlayers": "...",
      "VoiceChat": "...",
      "DeviceType": "...",
      "PlayHistory": "...",
      "TextChat": "..."
    },
    "customSignals": "...",
    "createdTime": "2024-01-01T00:00:00Z",
    "updatedTime": "2024-01-01T00:00:00Z"
  }
}
```

**Rate Limits:** perApiKeyOwner: 100/minute, perIpApiKeyOverride: 100/minute

**Example:**
```bash
curl -X PATCH -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/matchmaking-api/v1/matchmaking/scoring-configuration/{SCORINGCONFIGURATIONID}/signals/{SIGNALNAME}" \
  -H "Content-Type: application/json" \
  -d '{"scoringConfigurationId":"string"}'
```

### DELETE /matchmaking-api/v1/matchmaking/scoring-configuration/{scoringConfigurationId}/signals/{signalName}

Deletes a matchmaking scoring configuration custom signal.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `universe.matchmaking-configuration:write`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `scoringConfigurationId` | path | `string` | Yes |  |
| `signalName` | path | `string` | Yes |  |

**Responses:**

- `200`: OK → `DeleteCustomMatchmakingSignalResponse`

**Response fields** (`DeleteCustomMatchmakingSignalResponse`)

See [DeleteCustomMatchmakingSignalResponse](#deletecustommatchmakingsignalresponse) in Models.

**Response example:**
```json
{
  "scoringConfiguration": {
    "id": "string",
    "name": "string",
    "signalWeights": {
      "Invalid": "...",
      "Occupancy": "...",
      "Age": "...",
      "Language": "...",
      "Latency": "...",
      "PreferredPlayers": "...",
      "VoiceChat": "...",
      "DeviceType": "...",
      "PlayHistory": "...",
      "TextChat": "..."
    },
    "customSignals": "...",
    "createdTime": "2024-01-01T00:00:00Z",
    "updatedTime": "2024-01-01T00:00:00Z"
  }
}
```

**Rate Limits:** perApiKeyOwner: 100/minute, perIpApiKeyOverride: 100/minute

**Example:**
```bash
curl -X DELETE -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/matchmaking-api/v1/matchmaking/scoring-configuration/{SCORINGCONFIGURATIONID}/signals/{SIGNALNAME}"
```

### GET /matchmaking-api/v1/matchmaking/scoring-configurations/{universeId}

List all matchmaking scoring configurations for a universe.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `universe.matchmaking-configuration:read`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universeId` | path | `integer` | Yes |  |

**Responses:**

- `200`: OK → `ListMatchmakingScoringConfigurationsResponse`

**Response fields** (`ListMatchmakingScoringConfigurationsResponse`)

See [ListMatchmakingScoringConfigurationsResponse](#listmatchmakingscoringconfigurationsresponse) in Models.

**Response example:**
```json
{
  "scoringConfigurations": [
    {
      "id": "string",
      "name": "string",
      "signalWeights": "...",
      "customSignals": "...",
      "createdTime": "2024-01-01T00:00:00Z",
      "updatedTime": "2024-01-01T00:00:00Z"
    }
  ]
}
```

**Rate Limits:** perApiKeyOwner: 100/minute, perIpApiKeyOverride: 100/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/matchmaking-api/v1/matchmaking/scoring-configurations/{UNIVERSEID}"
```

### GET /matchmaking-api/v1/matchmaking/scoring-configurations/{universeId}/places

List all places with a matchmaking scoring configuration for a universe.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `universe.matchmaking-configuration:read`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universeId` | path | `integer` | Yes |  |

**Responses:**

- `200`: OK → `ListPlaceMatchmakingScoringConfigurationsResponse`

**Response fields** (`ListPlaceMatchmakingScoringConfigurationsResponse`)

See [ListPlaceMatchmakingScoringConfigurationsResponse](#listplacematchmakingscoringconfigurationsresponse) in Models.

**Response example:**
```json
{
  "placeScoringConfigurations": "..."
}
```

**Rate Limits:** perApiKeyOwner: 100/minute, perIpApiKeyOverride: 100/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/matchmaking-api/v1/matchmaking/scoring-configurations/{UNIVERSEID}/places"
```

### POST /matchmaking-api/v1/matchmaking/server-attribute

Create a ServerAttributeDefinition.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `universe.matchmaking-configuration:write`

**Request Body:** `application/json` — Type: `CreateMatchmakingServerAttributeDefinitionRequest`

See [CreateMatchmakingServerAttributeDefinitionRequest](#creatematchmakingserverattributedefinitionrequest) in Models.

**Request example:**
```json
{
  "universeId": 0,
  "name": "string",
  "dataType": "Bool",
  "defaultValue": {
    "sourceCase": "Constant",
    "constant": {
      "boolValue": false,
      "numericValue": 0,
      "stringValue": "string",
      "type": "Bool"
    },
    "playerAttributeReference": {
      "id": "string"
    }
  }
}
```

**Responses:**

- `200`: OK → `CreateMatchmakingServerAttributeDefinitionResponse`

**Response fields** (`CreateMatchmakingServerAttributeDefinitionResponse`)

See [CreateMatchmakingServerAttributeDefinitionResponse](#creatematchmakingserverattributedefinitionresponse) in Models.

**Response example:**
```json
{
  "playerAttributeDefinition": {
    "id": "string",
    "universeId": 0,
    "name": "string",
    "dataType": "Bool",
    "defaultValue": {
      "sourceCase": "Constant",
      "constant": "...",
      "playerAttributeReference": "..."
    },
    "createdTime": "2024-01-01T00:00:00Z",
    "updatedTime": "2024-01-01T00:00:00Z"
  }
}
```

**Rate Limits:** perApiKeyOwner: 100/minute, perIpApiKeyOverride: 100/minute

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/matchmaking-api/v1/matchmaking/server-attribute" \
  -H "Content-Type: application/json" \
  -d '{"universeId":0,"name":"string","dataType":"Bool","defaultValue":{"sourceCase":"Constant","constant":{"boolValue":false,"numericValue":0,"stringValue":"string","type":"Bool"},"playerAttributeReference":{"id":"string"}}}'
```

### PATCH /matchmaking-api/v1/matchmaking/server-attribute/{attributeId}

Update the ServerAttributeDefinition specified by attributeId.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `universe.matchmaking-configuration:write`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `attributeId` | path | `string` | Yes |  |

**Request Body:** `application/json` — Type: `UpdateMatchmakingServerAttributeDefinitionRequest`

See [UpdateMatchmakingServerAttributeDefinitionRequest](#updatematchmakingserverattributedefinitionrequest) in Models.

**Request example:**
```json
{
  "attributeId": "string",
  "defaultValue": {
    "sourceCase": "Constant",
    "constant": {
      "boolValue": false,
      "numericValue": 0,
      "stringValue": "string",
      "type": "Bool"
    },
    "playerAttributeReference": {
      "id": "string"
    }
  }
}
```

**Responses:**

- `200`: OK → `UpdateMatchmakingServerAttributeDefinitionResponse`

**Response fields** (`UpdateMatchmakingServerAttributeDefinitionResponse`)

See [UpdateMatchmakingServerAttributeDefinitionResponse](#updatematchmakingserverattributedefinitionresponse) in Models.

**Response example:**
```json
{
  "playerAttributeDefinition": {
    "id": "string",
    "universeId": 0,
    "name": "string",
    "dataType": "Bool",
    "defaultValue": {
      "sourceCase": "Constant",
      "constant": "...",
      "playerAttributeReference": "..."
    },
    "createdTime": "2024-01-01T00:00:00Z",
    "updatedTime": "2024-01-01T00:00:00Z"
  }
}
```

**Rate Limits:** perApiKeyOwner: 100/minute, perIpApiKeyOverride: 100/minute

**Example:**
```bash
curl -X PATCH -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/matchmaking-api/v1/matchmaking/server-attribute/{ATTRIBUTEID}" \
  -H "Content-Type: application/json" \
  -d '{
  "attributeId": "string",
  "defaultValue": {
    "sourceCase": "Constant",
    "constant": {
      "boolValue": false,
      "numericValue": 0,
      "stringValue": "string",
      "type": "Bool"
    },
    "playerAttributeReference": {
      "id": "string"
    }
  }
}'
```

### DELETE /matchmaking-api/v1/matchmaking/server-attribute/{attributeId}

Delete the ServerAttributeDefinition specified by attributeId.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `universe.matchmaking-configuration:write`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `attributeId` | path | `string` | Yes |  |

**Responses:**

- `200`: OK → `DeleteMatchmakingServerAttributeDefinitionResponse`

**Response fields** (`DeleteMatchmakingServerAttributeDefinitionResponse`)

See [DeleteMatchmakingServerAttributeDefinitionResponse](#deletematchmakingserverattributedefinitionresponse) in Models.

**Rate Limits:** perApiKeyOwner: 100/minute, perIpApiKeyOverride: 100/minute

**Example:**
```bash
curl -X DELETE -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/matchmaking-api/v1/matchmaking/server-attribute/{ATTRIBUTEID}"
```

### GET /matchmaking-api/v1/matchmaking/server-attributes/{universeId}

List all ServerAttributeDefinitions of a universe.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `universe.matchmaking-configuration:read`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universeId` | path | `integer` | Yes |  |

**Responses:**

- `200`: OK → `ListMatchmakingServerAttributeDefinitionsResponse`

**Response fields** (`ListMatchmakingServerAttributeDefinitionsResponse`)

See [ListMatchmakingServerAttributeDefinitionsResponse](#listmatchmakingserverattributedefinitionsresponse) in Models.

**Response example:**
```json
{
  "serverAttributeSchema": [
    {
      "id": "string",
      "universeId": 0,
      "name": "string",
      "dataType": "Bool",
      "defaultValue": "...",
      "createdTime": "2024-01-01T00:00:00Z",
      "updatedTime": "2024-01-01T00:00:00Z"
    }
  ]
}
```

**Rate Limits:** perApiKeyOwner: 100/minute, perIpApiKeyOverride: 100/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/matchmaking-api/v1/matchmaking/server-attributes/{UNIVERSEID}"
```

### GET /matchmaking-api/v1/matchmaking/universe/{universeId}/feature-flags

Gets feature flags for a customized matchmaking for a given universe.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `universe.matchmaking-configuration:read`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universeId` | path | `integer` | Yes |  |

**Responses:**

- `200`: OK → `GetMatchmakingCustomizationFeatureFlagsResponse`

**Response fields** (`GetMatchmakingCustomizationFeatureFlagsResponse`)

See [GetMatchmakingCustomizationFeatureFlagsResponse](#getmatchmakingcustomizationfeatureflagsresponse) in Models.

**Response example:**
```json
{
  "featureFlags": {
    "isMatchmakingCustomizationAllowed": false,
    "isMatchmakingCustomizationExperimentsAllowed": false,
    "isMatchmakingTextChatSignalEnabled": false
  }
}
```

**Rate Limits:** perApiKeyOwner: 100/minute, perIpApiKeyOverride: 100/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/matchmaking-api/v1/matchmaking/universe/{UNIVERSEID}/feature-flags"
```

## Models

### ClientStatusGetRequest

Get Client Status request.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `browserTrackerId` | `integer` | No | The client's browser tracker id. |

### ClientStatusSetRequest

Set Client Status request.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `status` | `string` | No | The client's status to send. |
| `browserTrackerId` | `integer` | No | The client's browser tracker id. |

### ShutdownGameInstancesRequest

Shutdown Game Instance request.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `placeId` | `integer` | No | The place ID to shut down. |
| `privateServerId` | `integer` | No | The private server ID. |
| `gameId` | `string` | No | The game ID. |

### ShutdownGameInstancesResponse

Shutdown Game Instance response.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `placeId` | `integer` | No | The place ID to shut down. |
| `privateServerId` | `integer` | No | The private server ID. |
| `gameId` | `string` | No | The game ID. |

### CreateMatchmakingPlayerAttributeDefinitionRequest

Request to create a new MatchmakingPlayerAttributeDefinition.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `universeId` | `integer` | No | UniverseId for the new PlayerAttributeDefinition. |
| `name` | `string` | No | Name of the new rule. |
| `dataType` | `MatchmakingAttributeDataType` | No |  |
| `defaultValue` | `MatchmakingAttributeValue` | No |  |
| `attributeValueLocation` | `MatchmakingAttributeValueLocation` | No |  |

### CreateMatchmakingPlayerAttributeDefinitionResponse

The response for creating a matchmaking player attribute definition.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `playerAttributeDefinition` | `MatchmakingPlayerAttributeDefinition` | Yes |  |

### UpdateMatchmakingPlayerAttributeDefinitionRequest

Request model for updating a PlayerAttributeDefinition.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `attributeId` | `string` | No | Id of the attribute to update. |
| `defaultValue` | `MatchmakingAttributeValue` | No |  |
| `attributeValueLocation` | `MatchmakingAttributeValueLocation` | No |  |

### UpdateMatchmakingPlayerAttributeDefinitionResponse

The response for updating a matchmaking player attribute definition.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `playerAttributeDefinition` | `MatchmakingPlayerAttributeDefinition` | Yes |  |

### ListMatchmakingPlayerAttributeDefinitionsResponse

The response for listing matchmaking player attribute definitions.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `playerAttributeSchema` | `MatchmakingPlayerAttributeDefinition[]` | No | All PlayerAttributeDefinitions for a universe. |

### CreateMatchmakingScoringConfigurationRequest

Request to create a matchmaking scoring configuration.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `universeId` | `integer` | No | UniverseId for the new matchmaking scoring configuraiton. |
| `name` | `string` | No | Name of the scoring configuration. |
| `matchmakingSignalWeights` | `object` | No | The desired set of weights for each matchmaking signal. |
| `customSignalWeights` | `object` | No | The desired set of weights for custom signals. It is a map from custom signal name to its weight. |
| `template` | `MatchmakingScoringConfigurationTemplate` | No |  |

### CreateMatchmakingScoringConfigurationResponse

Response to create a matchmaking scoring configuration.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `scoringConfiguration` | `MatchmakingScoringConfiguration` | Yes |  |

### GetMatchmakingScoringDefaultWeightsResponse

Response containing the weights of the current default matchmaking scoring weights

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `weights` | `object` | Yes | The weights of the current default matchmaking scoring weights. |

### GenerateMockServerSignalValuesResponse

Response for generating mock server signal values.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `exampleGameSignalValues` | `MockServerSignalValues[]` | No | The mock server signal values. |

### SetPlaceMatchmakingScoringConfigurationRequest

Request to set the matchmaking scoring configuration for a place.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `placeId` | `integer` | No | The place ID of the desired scoring configuration to set. |
| `scoringConfigurationId` | `string` | No | The ID of the scoring configuration. |

### SetMatchmakingScoringConfigurationResponse

Response to set the matchmaking scoring configuration.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `scoringConfiguration` | `MatchmakingScoringConfiguration` | Yes |  |

### GetMatchmakingScoringConfigurationResponse

Response to get the matchmaking scoring configuration.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `scoringConfiguration` | `MatchmakingScoringConfiguration` | Yes |  |

### UpdateMatchmakingScoringConfigurationRequest

Request to update a custom matchmaking signal.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `scoringConfigurationId` | `string` | No | The ID of the scoring configuration to be updated. |
| `name` | `string` | No | Name of the scoring configuration. |
| `matchmakingSignalWeights` | `object` | No | The desired set of weights for each matchmaking signal. |
| `customSignalWeights` | `object` | No | The desired set of weights for custom signals. It is a map from custom signal name to its weight. |

### UpdateMatchmakingScoringConfigurationResponse

Response to update a matchmaking scoring configuration.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `scoringConfiguration` | `MatchmakingScoringConfiguration` | Yes |  |

### CreateCustomMatchmakingSignalRequest

Request to create a custom matchmaking signal.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `scoringConfigurationId` | `string` | No | The ID of the scoring configuration that has the signal to be created. |
| `signalConfiguration` | `CustomSignalConfiguration` | No |  |

### CreateCustomMatchmakingSignalResponse

Response to create a custom matchmaking signal.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `scoringConfiguration` | `MatchmakingScoringConfiguration` | Yes |  |

### UpdateCustomMatchmakingSignalRequest

Request to update a custom matchmaking signal.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `scoringConfigurationId` | `string` | No | The ID of the scoring configuration. |
| `signalConfiguration` | `CustomSignalConfiguration` | No |  |

### UpdateCustomMatchmakingSignalResponse

Response to update a custom matchmaking signal.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `scoringConfiguration` | `MatchmakingScoringConfiguration` | Yes |  |

### DeleteCustomMatchmakingSignalResponse

Response to delete a custom matchmaking signal.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `scoringConfiguration` | `MatchmakingScoringConfiguration` | Yes |  |

### ListMatchmakingScoringConfigurationsResponse

Response to list matchmaking scoring configurations in a universe.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `scoringConfigurations` | `MatchmakingScoringConfiguration[]` | Yes | The scoring configurations. |

### ListPlaceMatchmakingScoringConfigurationsResponse

Response to list all places with scoring configuration in a universe.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `placeScoringConfigurations` | `object` | Yes | The scoring configurations for places. |

### CreateMatchmakingServerAttributeDefinitionRequest

Request to create a new ServerAttributeDefinition.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `universeId` | `integer` | No | UniverseId for the new PlayerAttributeDefinition. |
| `name` | `string` | No | Name of the new rule. |
| `dataType` | `MatchmakingAttributeDataType` | No |  |
| `defaultValue` | `MatchmakingServerAttributeDefaultValue` | No |  |

### CreateMatchmakingServerAttributeDefinitionResponse

The response for creating a matchmaking server attribute definition.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `playerAttributeDefinition` | `MatchmakingServerAttributeDefinition` | Yes |  |

### UpdateMatchmakingServerAttributeDefinitionRequest

Request model to update an exising ServerAttributeDefinition.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `attributeId` | `string` | No | Id of the attribute to update. |
| `defaultValue` | `MatchmakingServerAttributeDefaultValue` | No |  |

### UpdateMatchmakingServerAttributeDefinitionResponse

The response for updating a matchmaking server attribute definition.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `playerAttributeDefinition` | `MatchmakingServerAttributeDefinition` | Yes |  |

### ListMatchmakingServerAttributeDefinitionsResponse

The response for listing matchmaking server attribute definitions.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `serverAttributeSchema` | `MatchmakingServerAttributeDefinition[]` | No | All ServerAttributeDefinitions for a universe. |

### GetMatchmakingCustomizationFeatureFlagsResponse

Response to get matchmaking customization feature flags.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `featureFlags` | `MatchmakingCustomizationFeatureFlags` | Yes |  |

### MatchmakingCustomizationFeatureFlags

Matchmaking object for universe feature flags controlling matchmaking customization.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `isMatchmakingCustomizationAllowed` | `boolean` | Yes | If matchmaking customization is allowed for this universe |
| `isMatchmakingCustomizationExperimentsAllowed` | `boolean` | Yes | If matchmaking customization experiments are allowed for this universe |
| `isMatchmakingTextChatSignalEnabled` | `boolean` | Yes | Whether text chat signal is enabled for Custom Matchmaking. |

### MatchmakingServerAttributeDefinition

Describes a player attribute definition for matchmaking.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | `string` | Yes | The id of the attribute. |
| `universeId` | `integer` | No | The universe id of the attribute. |
| `name` | `string` | Yes | The name of the attribute. |
| `dataType` | `MatchmakingAttributeDataType` | No |  |
| `defaultValue` | `MatchmakingServerAttributeDefaultValue` | No |  |
| `createdTime` | `string` | No | The aggregation function of the attribute. |
| `updatedTime` | `string` | No | The time the attribute was last updated. |

### MatchmakingAttributeDataType

Data type of a matchmaking attribute. Can be a bool, number, or string.

Values: `Invalid`, `Bool`, `Number`, `String`

### MatchmakingServerAttributeDefaultValue

Describes how the server attribute value should be derived

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `sourceCase` | `MatchmakingServerAttributeDefaultValueSourceCase` | No |  |
| `constant` | `MatchmakingAttributeValue` | No |  |
| `playerAttributeReference` | `MatchmakingAttributeReference` | No |  |

### MatchmakingServerAttributeDefaultValueSourceCase

The storage solution used for this MatchmakingPlayerAttributeDefinition.

Values: `Invalid`, `Constant`, `PlayerAttributeReference`

### MatchmakingAttributeValue

Matchmaking attribute value object for matchmaking rules.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `boolValue` | `boolean` | No | Bool value of the attribute. One of BoolValue, NumericValue, or StringValue must be set. |
| `numericValue` | `number` | No | Double value of the attribute. One of BoolValue, NumericValue, or StringValue must be set. |
| `stringValue` | `string` | No | String value of the attribute. One of BoolValue, NumericValue, or StringValue must be set. |
| `type` | `MatchmakingAttributeValueType` | No |  |

### MatchmakingAttributeReference

Matchmaking attribute reference object for matchmaking rules.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | `string` | No | The id of the attribute. |

### MatchmakingAttributeValueType

Matchmaking attribute value type.

Values: `Invalid`, `Bool`, `Number`, `String`

### MatchmakingScoringConfiguration

The custom scoring configuration for matchmaking.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | `string` | Yes | The id of the scoring configuration. |
| `name` | `string` | Yes | The name of the scoring configuration. It needs to be unique within a universe. |
| `signalWeights` | `object` | Yes | The signal weights for the scoring configuration. |
| `customSignals` | `object` | Yes | The custom signals part of this place's scoring configuration. |
| `createdTime` | `string` | Yes | The scoring configuration's created time. |
| `updatedTime` | `string` | Yes | The scoring configuration's updated time. |

### MatchmakingSignalWeightConfiguration

The signal weight configuration for matchmaking.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `weight` | `number` | Yes | Weight of signal. |
| `signalType` | `MatchmakingSignalType` | Yes |  |

### CustomSignalConfiguration

The custom signal configuration using a developer created attribute.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `name` | `string` | No | The name of the signal. |
| `weight` | `number` | No | The weight of the signal. |
| `customSignalType` | `CustomSignalType` | No |  |
| `playerCategoricalSignalConfiguration` | `PlayerCategoricalSignalConfiguration` | No |  |
| `serverCategoricalSignalConfiguration` | `ServerCategoricalSignalConfiguration` | No |  |
| `serverNumericalSignalConfiguration` | `ServerNumericalSignalConfiguration` | No |  |
| `playerNumericalSignalConfiguration` | `PlayerNumericalSignalConfiguration` | No |  |
| `description` | `string` | No | A text description of the custom signal. |

### CustomSignalType

The custom signal type.

Values: `Invalid`, `PlayerCategorical`, `ServerCategorical`, `ServerNumerical`, `PlayerNumerical`

### PlayerCategoricalSignalConfiguration

The player categorical signal configuration.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `playerAttribute` | `MatchmakingAttributeReference` | No |  |
| `curveType` | `MatchmakingSignalCurveType` | No |  |

### ServerCategoricalSignalConfiguration

The server categorical signal configuration.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `serverAttribute` | `MatchmakingAttributeReference` | No |  |
| `comparisonType` | `MatchmakingCategoricalAttributeComparisonType` | No |  |
| `playerAttribute` | `MatchmakingAttributeReference` | No |  |
| `constantValue` | `string` | No | The constant value for this signal to be compared to. |

### ServerNumericalSignalConfiguration

The server numerical signal configuration.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `serverAttribute` | `MatchmakingAttributeReference` | No |  |
| `comparisonType` | `MatchmakingNumericalAttributeComparisonType` | No |  |
| `maxRelevantDifference` | `number` | No | The maximum relevant difference for this signal. |
| `constantValue` | `number` | No | The constant value for this signal to be compared to. |
| `playerAttribute` | `MatchmakingAttributeReference` | No |  |

### PlayerNumericalSignalConfiguration

The player numerical signal configuration.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `playerAttribute` | `MatchmakingAttributeReference` | No |  |
| `aggregation` | `MatchmakingAttributeAggregation` | No |  |
| `comparisonType` | `MatchmakingNumericalAttributeComparisonType` | No |  |
| `maxRelevantDifference` | `number` | No | The maximum relevant difference for this signal. |
| `constantValue` | `number` | No | The constant value for this signal to be compared to. |

### MatchmakingAttributeAggregation

Matchmaking attribute aggregation object for matchmaking rules.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `aggregationFunction` | `AttributeAggregationFunction` | No |  |

### MatchmakingNumericalAttributeComparisonType

The numerical attribute comparison type for matchmaking.

Values: `Invalid`, `AbsoluteDifferentToPlayer`, `AbsoluteDifferentToConstant`

### AttributeAggregationFunction

Matchmaking attribute aggregation function type.

Values: `Invalid`, `Average`, `Median`, `Sum`

### MatchmakingCategoricalAttributeComparisonType

The categorical attribute comparison type for matchmaking.

Values: `Invalid`, `EqualityToPlayer`, `EqualityToConstant`

### MatchmakingSignalCurveType

The signal curve type for matchmaking.

Values: `Invalid`, `PositiveLinear`, `NegativeLinear`

### MatchmakingSignalType

The default signal types matchmaking uses.

Values: `Invalid`, `Occupancy`, `Age`, `Language`, `Latency`, `PreferredPlayers`, `VoiceChat`, `DeviceType`, `PlayHistory`, `TextChat`

### MockServerSignalValues

Mock server signal values.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `capacity` | `integer` | No | The capacity of the mock server. |
| `occupancy` | `integer` | No | The occupancy of the mock server. |
| `hasPreferredPlayers` | `boolean` | No | If the game has preferred players. |
| `playerAge` | `integer` | No | The joining player's age. |
| `serverAveragePlayerAge` | `integer` | No | The server's age for the mock server. |
| `commonLanguagePlayers` | `integer` | No | The number of player's in the mock server that have a common language. |
| `latency` | `integer` | No | The latency of the mock server. |
| `commonDevicePlayers` | `integer` | No | The number of player's in the mock server that have a common device. |
| `playerPlayHistory` | `number` | No | The joining player's play history. The value is a log10 transformation of the player's playtime in minutes during last 28 days. |
| `serverAveragePlayHistory` | `number` | No | The server's play history for the mock server. |
| `commonVoicePlayers` | `integer` | No | The number of player's in the mock server that have voice chat enabled. |
| `commonTextChatPlayers` | `integer` | No | The number of player's in the mock server that can commonly text chat with the joining player. |

### MatchmakingScoringConfigurationTemplate

A predefined template used for creating matchmaking scoring configuration.

Values: `NotApplicable`, `UseDefault`

### MatchmakingPlayerAttributeDefinition

Describes a player attribute definition for matchmaking.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | `string` | Yes | The id of the attribute. |
| `universeId` | `integer` | No | The universe id of the attribute. |
| `name` | `string` | Yes | The name of the attribute. |
| `dataType` | `MatchmakingAttributeDataType` | No |  |
| `defaultValue` | `MatchmakingAttributeValue` | No |  |
| `attributeValueLocation` | `MatchmakingAttributeValueLocation` | Yes |  |
| `createdTime` | `string` | No | The aggregation function of the attribute. |
| `updatedTime` | `string` | No | The time the attribute was last updated. |

### MatchmakingAttributeValueLocation

Describes where an attribute value exists.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `locationCase` | `MatchmakingAttributeValueLocationCase` | No |  |
| `dataStoreLocation` | `DataStoreLocation` | No |  |

### MatchmakingAttributeValueLocationCase

The storage solution used for this MatchmakingPlayerAttributeDefinition.

Values: `Invalid`, `DataStoreLocation`

### DataStoreLocation

Describes where an attribute value exists in DataStore.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `dataStoreName` | `string` | No | The DataStore name. |
| `scope` | `string` | No | The scope of the key in DataStore. |
| `keyTemplate` | `string` | No | The key of a DataStore value, with {UserId} replaced by the player's actual ID when fetching values. |
| `valuePath` | `string` | No | A JSON path to a value if it lives in a JSON object. |