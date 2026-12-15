---
name: "Observability"
last_updated: 2026-12-14T17:58:11Z
type: feature
api_base_url: "https://apis.roblox.com"
endpoints: 9
auth: [api-key, oauth2, cookie]
description: "Monitor and manage game servers and inspect play sessions for an experience"
---

# Observability

Monitor and manage game servers and inspect play sessions for an experience.

Common use cases include:

- Server discovery: [List active game servers](#GameServers_ListGameServers) for a specific place version and [retrieve available filter options](#GameServers_GetFilterOptions)
- Log retrieval: [Inspect logs](#GameServers_ListGameServerLogs) for a specific game server and [client session logs](#GameServers_ListClientLogs) for a specific play session
- Play sessions: [List places with recorded sessions](#Place_GetSessionPlacesWithVersions) and [query play sessions](#PlaySession_QueryPlaySessions) for an experience
- Server restarts: [Forecast the impact](#Restarts_ForecastRestart) of a restart, [launch it](#Restarts_LaunchRestart), and [monitor its status](#Restarts_ListRestartStatuses)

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

- GET /server-management/v1/universes/{universeId}/places/{placeId}/game-servers:filter-options — Gets available filter options for game servers.
- GET /server-management/v1/universes/{universeId}/places/{placeId}/game-servers/{jobId}/client-sessions/{sessionId}/logs — Lists client log entries emitted during a play session on a game server.
- GET /server-management/v1/universes/{universeId}/places/{placeId}/versions/{versionNumber}/game-servers — Lists game servers for a specific place version.
- GET /server-management/v1/universes/{universeId}/places/{placeId}/versions/{versionNumber}/game-servers/{jobId}/logs — Lists game server logs for a specific server job id
- GET /server-management/v1/universes/{universeId}/restarts — List restart statuses for a universe.
- POST /server-management/v1/universes/{universeId}/restarts — Launch a game server restart for a universe.
- GET /server-management/v1/universes/{universeId}/restarts:forecast — Forecast the impact of restarting game servers for a universe.
- GET /universe-session-metadata-service/v1/universes/{universeId}/places — Returns the places of a universe that have play sessions, each with the versions that were played.
- POST /universe-session-metadata-service/v1/universes/{universeId}/play-sessions/query — Returns the play sessions of a universe that match the supplied filters, most recently started first.

## Endpoints

### GET /server-management/v1/universes/{universeId}/places/{placeId}/game-servers/{jobId}/client-sessions/{sessionId}/logs

Lists client log entries emitted during a play session on a game server.

Requires an authenticated caller with read access to the universe. `sessionId` must be a
non-zero UUID. Results default to `message_timestamp desc` when `orderBy` is omitted.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `universe:read`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universeId` | path | `integer` | Yes | The universe that owns the play session. |
| `placeId` | path | `integer` | Yes | The place that hosted the play session. |
| `jobId` | path | `string` | Yes | The game-server job id that hosted the play session. |
| `sessionId` | path | `string` | Yes | The non-zero UUID that identifies the client play session. |
| `MaxPageSize` | query | `integer` | No | The maximum number of log entries to return. Defaults to 25 and values above 100 are capped at 100. |
| `PageToken` | query | `string` | No | An opaque token from a previous response. Preserve the other query parameters when requesting the next page. |
| `OrderBy` | query | `string` | No | Sorts by `message_timestamp` or `log_severity`. Append ` desc` for descending order. Each endpoint defines its own default when this value is omitted. |
| `Filter` | query | `string` | No | Filters log entries with CEL. Use `severity` with equality or `in`, `message_timestamp` with comparisons, or `search` with equality or inequality for case-insensitive full-text matching. |

**Responses:**

- `200`: OK → `ListClientLogsResponse`
- `400`: Bad Request → `ServerManagementService.ProblemDetails`
- `401`: Unauthorized → `ServerManagementService.ProblemDetails`
- `403`: Forbidden → `ServerManagementService.ProblemDetails`
- `500`: Internal Server Error

**Response fields** (`ListClientLogsResponse`)

See [ListClientLogsResponse](#listclientlogsresponse) in Models.

**Response example:**
```json
{
  "clientLogs": [
    {
      "messageTimestampMs": "2024-01-01T00:00:00Z",
      "universeId": 0,
      "placeId": "string",
      "placeVersion": "string",
      "sessionId": "string",
      "severity": 0,
      "message": "string",
      "stackTrace": "string",
      "messageTemplate": "string",
      "context": "string",
      "loggerFullPath": "string",
      "skippedCount": 0,
      "rateLimitedCount": 0,
      "structuredStackTrace": "..."
    }
  ],
  "nextPageToken": "string"
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 300/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/server-management/v1/universes/{UNIVERSEID}/places/{PLACEID}/game-servers/{JOBID}/client-sessions/{SESSIONID}/logs"
```

### GET /server-management/v1/universes/{universeId}/places/{placeId}/game-servers:filter-options

Gets available filter options for game servers.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `universe:read`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universeId` | path | `integer` | Yes | The universe ID |
| `placeId` | path | `integer` | Yes | The place ID |
| `Filter` | query | `FilterField` | No | The specific filter to query. If null or empty, the endpoint returns all available filters. Valid values: `EngineVersion`, `PlaceVersion`, `ALL`, `ServerRegion` |

**Responses:**

- `200`: OK → `FilterOptionsResponse`
- `400`: Bad Request → `ServerManagementService.ProblemDetails`
- `401`: Unauthorized → `ServerManagementService.ProblemDetails`
- `403`: Forbidden → `ServerManagementService.ProblemDetails`

**Response fields** (`FilterOptionsResponse`)

See [FilterOptionsResponse](#filteroptionsresponse) in Models.

**Response example:**
```json
{
  "filters": {
    "EngineVersion": {
      "field": "EngineVersion",
      "type": "String",
      "values": "..."
    },
    "PlaceVersion": {
      "field": "EngineVersion",
      "type": "String",
      "values": "..."
    },
    "ALL": {
      "field": "EngineVersion",
      "type": "String",
      "values": "..."
    },
    "ServerRegion": {
      "field": "EngineVersion",
      "type": "String",
      "values": "..."
    }
  }
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 300/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/server-management/v1/universes/{UNIVERSEID}/places/{PLACEID}/game-servers:filter-options"
```

### GET /server-management/v1/universes/{universeId}/places/{placeId}/versions/{versionNumber}/game-servers

Lists game servers for a specific place version.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `universe:read`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universeId` | path | `integer` | Yes | The universe ID |
| `placeId` | path | `integer` | Yes | The place ID |
| `versionNumber` | path | `string` | Yes | The version number |
| `MaxPageSize` | query | `integer` | No | The maximum number of game servers to return. The service might return fewer than this value. If unspecified, at most 25 game servers are returned. The maximum value is 100 and higher values are set to 100. Zero returns no game servers and only the total count, for callers that need the count without paging through rows. |
| `PageToken` | query | `string` | No | A page token, received from a previous call, to retrieve a subsequent page. When paginating, all other parameters provided to the subsequent call must match the call that provided the page token. |
| `OrderBy` | query | `string` | No | Sorting is supported only for a single field at a time. Example: "orderBy": "uptime" Defaults to ascending, but descending ordering is also supported by including the " desc" suffix. For example: "orderBy": "uptime desc". |
| `Filter` | query | `string` | No | This field may be set in order to filter the resources returned. - CEL filtering is supported on all fields. - Supported operators &&, <, <=, >, >=, ==, and `in` |

**Responses:**

- `200`: OK → `ListGameServersResponse`
- `400`: Bad Request → `ServerManagementService.ProblemDetails`
- `401`: Unauthorized → `ServerManagementService.ProblemDetails`
- `403`: Forbidden → `ServerManagementService.ProblemDetails`

**Response fields** (`ListGameServersResponse`)

See [ListGameServersResponse](#listgameserversresponse) in Models.

**Response example:**
```json
{
  "gameServers": [
    {
      "placeId": "string",
      "placeVersion": "string",
      "jobId": "string",
      "engineVersion": "string",
      "createTime": "2024-01-01T00:00:00Z",
      "uptime": "string",
      "memoryUsageBytes": 0,
      "frameRate": 0,
      "occupancy": 0,
      "maxOccupancy": 0,
      "type": 0,
      "full": false,
      "shutDown": false,
      "status": "active",
      "terminationTime": "2024-01-01T00:00:00Z",
      "playerIds": "...",
      "serverRegion": "string"
    }
  ],
  "nextPageToken": "string",
  "previousPageToken": "string",
  "totalCount": 0,
  "shutdownServersFetchError": false,
  "activeServersFetchError": false
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 300/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/server-management/v1/universes/{UNIVERSEID}/places/{PLACEID}/versions/{VERSIONNUMBER}/game-servers"
```

### GET /server-management/v1/universes/{universeId}/places/{placeId}/versions/{versionNumber}/game-servers/{jobId}/logs

Lists game server logs for a specific server job id

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `universe:read`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universeId` | path | `integer` | Yes | The universe id |
| `placeId` | path | `integer` | Yes | The place id |
| `versionNumber` | path | `string` | Yes | The version number |
| `jobId` | path | `string` | Yes | The server job id |
| `MaxPageSize` | query | `integer` | No | The maximum number of log entries to return. Defaults to 25 and values above 100 are capped at 100. |
| `PageToken` | query | `string` | No | An opaque token from a previous response. Preserve the other query parameters when requesting the next page. |
| `OrderBy` | query | `string` | No | Sorts by `message_timestamp` or `log_severity`. Append ` desc` for descending order. Each endpoint defines its own default when this value is omitted. |
| `Filter` | query | `string` | No | Filters log entries with CEL. Use `severity` with equality or `in`, `message_timestamp` with comparisons, or `search` with equality or inequality for case-insensitive full-text matching. |

**Responses:**

- `200`: OK → `ListGameServerLogsResponse`
- `400`: Bad Request → `ServerManagementService.ProblemDetails`
- `401`: Unauthorized → `ServerManagementService.ProblemDetails`
- `403`: Forbidden → `ServerManagementService.ProblemDetails`

**Response fields** (`ListGameServerLogsResponse`)

See [ListGameServerLogsResponse](#listgameserverlogsresponse) in Models.

**Response example:**
```json
{
  "gameServerLogs": [
    {
      "messageTimestampMs": "2024-01-01T00:00:00Z",
      "universeId": 0,
      "placeId": "string",
      "placeVersion": "string",
      "jobId": "string",
      "severity": 0,
      "message": "string",
      "stackTrace": "string",
      "messageTemplate": "string",
      "context": "string",
      "loggerFullPath": "string",
      "skippedCount": 0,
      "rateLimitedCount": 0,
      "structuredStackTrace": "..."
    }
  ],
  "nextPageToken": "string"
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 300/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/server-management/v1/universes/{UNIVERSEID}/places/{PLACEID}/versions/{VERSIONNUMBER}/game-servers/{JOBID}/logs"
```

### GET /server-management/v1/universes/{universeId}/restarts

List restart statuses for a universe.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `universe:read`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universeId` | path | `integer` | Yes | The universe ID |

**Responses:**

- `200`: OK → `ListRestartStatusesResponse`
- `400`: Bad Request → `ServerManagementService.ProblemDetails`
- `401`: Unauthorized → `ServerManagementService.ProblemDetails`
- `403`: Forbidden → `ServerManagementService.ProblemDetails`

**Response fields** (`ListRestartStatusesResponse`)

See [ListRestartStatusesResponse](#listrestartstatusesresponse) in Models.

**Response example:**
```json
{
  "restartStatuses": "..."
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 300/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/server-management/v1/universes/{UNIVERSEID}/restarts"
```

### POST /server-management/v1/universes/{universeId}/restarts

Launch a game server restart for a universe.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `universe:write`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universeId` | path | `integer` | Yes | The universe ID |

**Request Body:** `application/json` — Type: `LaunchRestartRequest`

See [LaunchRestartRequest](#launchrestartrequest) in Models.

**Request example:**
```json
{
  "bleedOffDurationMinutes": 0,
  "places": "...",
  "attributes": "..."
}
```

**Responses:**

- `200`: OK → `LaunchRestartResponse`
- `400`: Bad Request → `ServerManagementService.ProblemDetails`
- `401`: Unauthorized → `ServerManagementService.ProblemDetails`
- `403`: Forbidden → `ServerManagementService.ProblemDetails`

**Response fields** (`LaunchRestartResponse`)

See [LaunchRestartResponse](#launchrestartresponse) in Models.

**Response example:**
```json
{
  "id": "string",
  "playersImpacted": 0,
  "instancesImpacted": 0
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 300/minute

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/server-management/v1/universes/{UNIVERSEID}/restarts" \
  -H "Content-Type: application/json" \
  -d '{
  "bleedOffDurationMinutes": 0,
  "places": "...",
  "attributes": "..."
}'
```

### GET /server-management/v1/universes/{universeId}/restarts:forecast

Forecast the impact of restarting game servers for a universe.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `universe:read`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universeId` | path | `integer` | Yes | The universe ID |

**Responses:**

- `200`: OK → `ForecastRestartResponse`
- `400`: Bad Request → `ServerManagementService.ProblemDetails`
- `401`: Unauthorized → `ServerManagementService.ProblemDetails`
- `403`: Forbidden → `ServerManagementService.ProblemDetails`

**Response fields** (`ForecastRestartResponse`)

See [ForecastRestartResponse](#forecastrestartresponse) in Models.

**Response example:**
```json
{
  "placeForecasts": "..."
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 300/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/server-management/v1/universes/{UNIVERSEID}/restarts:forecast"
```

### GET /universe-session-metadata-service/v1/universes/{universeId}/places

Returns the places of a universe that have play sessions, each with the versions that were played.

Covers the last 30 days. Places are listed most played first, and a place with no sessions
in that window is omitted. At most 1000 places are returned. Each place includes at most
100 of its most-played versions, listed from newest to oldest.
            
`placeId` is a string. `placeName` is empty when no name is available, and
`InGameCreated` for a place created while the experience is running.
            
A `universeId` of 0 or less returns 400. A request with no authenticated user returns
401. A user who cannot edit the universe returns 403.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `universe:read`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universeId` | path | `integer` | Yes | The universe to list places for. Must be a positive number. |

**Responses:**

- `200`: OK → `GetSessionPlacesWithVersionsResponse`
- `400`: Bad Request → `ActionResult`
- `401`: Unauthorized → `ActionResult`
- `403`: Forbidden → `ActionResult`
- `500`: Internal Server Error → `ActionResult`

**Response fields** (`GetSessionPlacesWithVersionsResponse`)

See [GetSessionPlacesWithVersionsResponse](#getsessionplaceswithversionsresponse) in Models.

**Response example:**
```json
{
  "places": [
    {
      "placeId": "string",
      "placeName": "string",
      "versions": "..."
    }
  ]
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 50/minute, perOauth2Authorization: 50/minute, perIp: 1000/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/universe-session-metadata-service/v1/universes/{UNIVERSEID}/places"
```

### POST /universe-session-metadata-service/v1/universes/{universeId}/play-sessions/query

Returns the play sessions of a universe that match the supplied filters, most recently started first.

Returns at most 500 sessions. There is no paging. `totalCount` is how many sessions
match the filters. It is exact up to 10,000, and 10,000 means there are at least 10,000
matches. Narrow `startTime` and `endTime` to see older sessions. The response
does not include the player.
            
The universe comes from the path. Every filter in the body is optional. Filters are combined
with AND. A filter that lists several values matches a session that has any one of them.
Each list can contain at most 100 values. `playSessionIds` and
`customEventNames` cannot contain blank values. `funnelName` cannot be blank.
            
`startTime` and `endTime` bound session start time, inclusively. `endTime`
defaults to the current time. `startTime` defaults to 31 days before `endTime`,
but not earlier than 31 days before now. The window cannot be longer than 31 days, an
explicit `startTime` cannot be in the future or older than 31 days, and
`startTime` must be before `endTime`.
            
`playSessionIds` must be hyphenated GUIDs. `placeIds` must be positive numbers, or
`-1` for a place created while the experience is running. `placeVersions` must be
zero or positive numbers. Version `0` is the version recorded for that in-game place.
A numeric range is inclusive, either bound may be omitted, and bounds
cannot be negative. For `durationMilliseconds`, `min` must be greater than zero
and `max` must be greater than `min`. A session that is still running matches
`durationMilliseconds` on how long it has been running so far.
            
A `universeId` of 0 or less, a missing body, or a filter that breaks these rules returns
400. A request with no authenticated user returns 401. A user who cannot edit the universe
returns 403.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `universe:read`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universeId` | path | `integer` | Yes | The universe to list sessions for. Must be a positive number. |

**Request Body:** `application/json` — Type: `PlaySessionQueryRequest`

See [PlaySessionQueryRequest](#playsessionqueryrequest) in Models.

**Request example:**
```json
{
  "startTime": "2024-01-01T00:00:00Z",
  "endTime": "2024-01-01T00:00:00Z",
  "playSessionIds": [
    "string"
  ],
  "placeIds": [
    0
  ],
  "placeVersions": [
    0
  ],
  "jobIds": [
    "string"
  ],
  "platforms": [
    "Phone"
  ],
  "operatingSystems": [
    "Android"
  ],
  "exitReasons": [
    "Crashed"
  ],
  "customEventNames": [
    "string"
  ],
  "funnelName": "string",
  "largestStep": 0,
  "hasPlayerSupportRequest": false,
  "hasSessionLog": false,
  "hasMicroProfiler": false,
  "hasSceneAnalysis": false,
  "minFps": {
    "min": 0,
    "max": 0
  },
  "clientUsedMemoryMegabytes": {
    "min": 0,
    "max": 0
  },
  "clientDeviceRamMegabytes": {
    "min": 0,
    "max": 0
  },
  "durationMilliseconds": {
    "min": 0,
    "max": 0
  }
}
```

**Responses:**

- `200`: OK → `PlaySessionQueryResponse`
- `400`: Bad Request → `ActionResult`
- `401`: Unauthorized → `ActionResult`
- `403`: Forbidden → `ActionResult`
- `500`: Internal Server Error → `ActionResult`

**Response fields** (`PlaySessionQueryResponse`)

See [PlaySessionQueryResponse](#playsessionqueryresponse) in Models.

**Response example:**
```json
{
  "playSessions": [
    {
      "playSessionId": "string",
      "firstPlaySessionId": "string",
      "universeId": "string",
      "placeId": "string",
      "placeName": "string",
      "placeVersion": 0,
      "jobId": "string",
      "platform": "Phone",
      "os": "Android",
      "clientRobloxVersion": "string",
      "exitReason": "Crashed",
      "isActiveSession": false,
      "startedTime": "2024-01-01T00:00:00Z",
      "stoppedTime": "2024-01-01T00:00:00Z",
      "durationMilliseconds": 0,
      "minFps": 0,
      "minFpsTime": "2024-01-01T00:00:00Z",
      "clientUsedMemoryMegabytes": 0,
      "clientUsedMemoryPercentage": 0,
      "clientUsedMemoryTime": "2024-01-01T00:00:00Z",
      "clientDeviceRamMegabytes": 0,
      "customEventNames": "...",
      "funnelProgresses": "...",
      "playerSupportRequestIds": "...",
      "hasSessionLog": false,
      "hasMicroProfiler": false,
      "hasSceneAnalysis": false
    }
  ],
  "totalCount": 0
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 50/minute, perOauth2Authorization: 50/minute, perIp: 1000/minute

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/universe-session-metadata-service/v1/universes/{UNIVERSEID}/play-sessions/query" \
  -H "Content-Type: application/json" \
  -d '{"startTime":"2024-01-01T00:00:00Z","endTime":"2024-01-01T00:00:00Z","playSessionIds":["string"],"placeIds":[0],"placeVersions":[0],"jobIds":["string"],"platforms":["Phone"],"operatingSystems":["Android"],"exitReasons":["Crashed"],"customEventNames":["string"],"funnelName":"string","largestStep":0,"hasPlayerSupportRequest":false,"hasSessionLog":false,"hasMicroProfiler":false,"hasSceneAnalysis":false,"minFps":{"min":0,"max":0},"clientUsedMemoryMegabytes":{"min":0,"max":0}}'
```

## Models

### ListClientLogsResponse

A page of client log entries from one play session.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `clientLogs` | `ClientLog[]` | No | The client log entries in this page. |
| `nextPageToken` | `string` | No | An opaque token for the next page. Omitted when there are no more entries. |

### ServerManagementService.ProblemDetails

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `type` | `string` | No |  |
| `title` | `string` | No |  |
| `status` | `integer` | No |  |
| `detail` | `string` | No |  |
| `instance` | `string` | No |  |

### FilterField

Enum describing the different available filter fields.

Values: `EngineVersion`, `PlaceVersion`, `ALL`, `ServerRegion`

### FilterOptionsResponse

Response model for filter options endpoint.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `filters` | `object` | No | A dictionary of filter field names to their metadata and available values. |

### ListGameServersResponse

Response model for listing game servers.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `gameServers` | `GameServer[]` | No | The GameServers from the specified PlaceVersion. |
| `nextPageToken` | `string` | No | A token that you can send as a `pageToken` parameter to retrieve the next page. If this field is omitted, there are no subsequent pages. |
| `previousPageToken` | `string` | No | A token that you can send as a `pageToken` parameter to retrieve the previous page (reverse cursor). If this field is omitted, there are no prior pages. |
| `totalCount` | `integer` | No | Total matching rows across all pages. Combined active+shutdown queries return the sum of each source total when both are known; omitted when a source failed or omitted its total. |
| `shutdownServersFetchError` | `boolean` | No | True when this page includes active rows but shutdown rows could not be fetched. Results may be a partial slice of the globally ordered combined stream. |
| `activeServersFetchError` | `boolean` | No | True when this page includes shutdown rows but active rows could not be fetched. Results may be a partial slice of the globally ordered combined stream. |

### ListGameServerLogsResponse

Response model for listing game servers.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `gameServerLogs` | `GameServerLog[]` | No | The GameServers from the specified PlaceVersion. |
| `nextPageToken` | `string` | No | A token that you can send as a `pageToken` parameter to retrieve the next page. If this field is omitted, there are no subsequent pages. |

### ListRestartStatusesResponse

Response model for listing restart statuses.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `restartStatuses` | `object` | No | Restart statuses keyed by restart ID. |

### LaunchRestartRequest

Request model for launching a game restart.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `bleedOffDurationMinutes` | `integer` | No | Period in minutes before servers begin to be restarted. During this time, players will not be matchmade to servers scheduled for restart. Valid range: 1-240. |
| `places` | `object` | No | Optional mapping of place ID to specific PlaceFilter objects. If empty for a place, restart all versions of that place. If any place specifies versions, every place must. If null/omitted entirely, restart all places in the universe. |
| `attributes` | `any` | No | Optional JSON object sent to game servers when the restart is scheduled. Must be a JSON object and at most 500 bytes when serialized (UTF-8). |

### LaunchRestartResponse

Response model for launching a game restart.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | `string` | No | ID of the restart. |
| `playersImpacted` | `integer` | No | Number of players in instances that will be shut down. |
| `instancesImpacted` | `integer` | No | Number of game instances that will be closed. |

### ForecastRestartResponse

Response model for the forecast restart endpoint.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `placeForecasts` | `object` | No | Per-place forecast data keyed by place ID. Empty if no active places. |

### GetSessionPlacesWithVersionsResponse

The places of a universe that had play sessions in the last 30 days. At most 1000 places,
most played first.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `places` | `UniverseSessionMetadataService.Place[]` | No | The places, most played first. |

### PlaySessionQueryRequest

Filters applied when listing the play sessions of a universe. The universe comes from the
route, not from this body. Every filter is optional. A filter that lists several values matches
a session that has any one of them, and all filters are combined with AND.
            
There is no paging. A query returns at most 500 of the most recently started matching sessions.
`totalCount` is how many matched, exact up to 10,000, where 10,000 means at least 10,000.
Narrow the time window to see older ones.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `startTime` | `string` | No | Inclusive lower bound on session start time. When omitted, defaults to 31 days before UniverseSessionMetadataService.PlaySessions.PlaySessionQueryRequest.EndTime, but not earlier than 31 days before now. An explicit value cannot be in the future or older than 31 days, and the window it forms with UniverseSessionMetadataService.PlaySessions.PlaySessionQueryRequest.EndTime cannot be longer than 31 days. |
| `endTime` | `string` | No | Inclusive upper bound on session start time. Defaults to now. |
| `playSessionIds` | `string[]` | No | Sessions to include, by id. Each value must be a hyphenated GUID, such as `aaaaaaaa-bbbb-cccc-dddd-eeeeeeeeeeee`. At most 100 values. |
| `placeIds` | `integer[]` | No | Places to include. Each value must be a positive number, or `-1` for a place created while the experience is running. At most 100 values. |
| `placeVersions` | `integer[]` | No | Place versions to include. Each value must be zero or a positive number. Version `0` is the version recorded for a place created while the experience is running. At most 100 values. |
| `jobIds` | `string[]` | No | Game server jobs to include. A session matches when its `JobId` is any of these. Values cannot be blank. At most 100 values. |
| `platforms` | `Platform[]` | No | Client platforms to include. At most 100 values. |
| `operatingSystems` | `OperatingSystem[]` | No | Client operating systems to include. At most 100 values. |
| `exitReasons` | `ExitReason[]` | No | Exit reasons to include. At most 100 values. |
| `customEventNames` | `string[]` | No | Custom event names to include. A session matches when it carries any of these, not all of them. Values cannot be blank. At most 100 values. |
| `funnelName` | `string` | No | Funnel name to include. A session matches when it includes this funnel. Cannot be blank. At most one name. |
| `largestStep` | `integer` | No | Exact largest step UniverseSessionMetadataService.PlaySessions.PlaySessionQueryRequest.FunnelName must have reached. Requires UniverseSessionMetadataService.PlaySessions.PlaySessionQueryRequest.FunnelName. When omitted, the query matches the funnel name only. When set, it also requires a nested funnel progress entry with this name and step. |
| `hasPlayerSupportRequest` | `boolean` | No | When true, only sessions that have at least one player support request. When false, only sessions that have none. Omit to include both. |
| `hasSessionLog` | `boolean` | No | When true, only sessions that have a session log. When false, only sessions that do not. A session with no recorded value is treated as having no log. Omit to include both. |
| `hasMicroProfiler` | `boolean` | No | When true, only sessions that have a MicroProfiler capture. When false, only sessions that do not. A session with no recorded value is treated as having none. Omit to include both. |
| `hasSceneAnalysis` | `boolean` | No | When true, only sessions that have a Scene Analysis capture. When false, only sessions that do not. A session with no recorded value is treated as having none. Omit to include both. |
| `minFps` | `NumericRangeFilter` | No | Range the session's lowest observed frame rate must fall in. |
| `clientUsedMemoryMegabytes` | `NumericRangeFilter` | No | Range the session's peak client memory usage, in megabytes, must fall in. |
| `clientDeviceRamMegabytes` | `NumericRangeFilter` | No | Range the client device's total RAM, in megabytes, must fall in. |
| `durationMilliseconds` | `NumericRangeFilter` | No | Range the session's duration, in milliseconds, must fall in. Active sessions are matched on how long they have been running so far, so they can satisfy this filter too. |

### PlaySessionQueryResponse

The play sessions matching a query, most recently started first, and how many sessions matched.
At most 500 sessions are returned. UniverseSessionMetadataService.PlaySessions.PlaySessionQueryResponse.TotalCount stops at 10,000, so a total of
10,000 means there are at least 10,000 matches. A full list of 500 is the sign that older
sessions may exist inside a narrower time window.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `playSessions` | `PlaySession[]` | No | The matching play sessions, ordered by start time descending. At most 500. |
| `totalCount` | `integer` | No | How many sessions match the filters. Exact up to 10,000. A value of 10,000 means there are 10,000 or more matches. |

### PlaySession

A single play session. The response does not include the player.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `playSessionId` | `string` | No | Unique id of the play session. |
| `firstPlaySessionId` | `string` | No | Identifier of the first session in the same chain of sessions. Omitted when it was not recorded. |
| `universeId` | `string` | No | Universe the session belongs to. |
| `placeId` | `string` | No | Place the session was played in. `-1` is a place created while the experience is running. |
| `placeName` | `string` | No | Name of the place the session was played in. Null when no name is available, and `InGameCreated` for a place created while the experience is running. |
| `placeVersion` | `integer` | No | Version of the place the session was played in. |
| `jobId` | `string` | No | Identifier of the game server job the session was connected to. |
| `platform` | `Platform` | No | Platform of the client device. Null when the session has no platform, or one other than Phone, Tablet, Computer, Console, VR, TV, or Web. |
| `os` | `OperatingSystem` | No | Operating system of the client device. Null when the session has no operating system, or one other than Unknown, Android, iOS, Windows, OSX, Xbox, or PlayStation. |
| `clientRobloxVersion` | `string` | No | Roblox client version the session ran on. |
| `exitReason` | `ExitReason` | No | How the session ended: Crashed, Ended, or Active. Null when the session has no exit reason, or one outside those values. |
| `isActiveSession` | `boolean` | No | Whether the session was still running when it was last recorded. |
| `startedTime` | `string` | No | When the session started. |
| `stoppedTime` | `string` | No | When the session stopped. Unset while the session is active. |
| `durationMilliseconds` | `integer` | No | How long the session lasted, in milliseconds. For a session that is still running, this is how long it has been running when the query is answered. |
| `minFps` | `number` | No | Lowest frame rate observed during the session. |
| `minFpsTime` | `string` | No | When UniverseSessionMetadataService.PlaySessions.PlaySession.MinFps was observed. |
| `clientUsedMemoryMegabytes` | `integer` | No | Peak client memory usage observed during the session, in megabytes. |
| `clientUsedMemoryPercentage` | `number` | No | Peak client memory usage as a percentage of UniverseSessionMetadataService.PlaySessions.PlaySession.ClientDeviceRamMegabytes. |
| `clientUsedMemoryTime` | `string` | No | When UniverseSessionMetadataService.PlaySessions.PlaySession.ClientUsedMemoryMegabytes was observed. |
| `clientDeviceRamMegabytes` | `integer` | No | Total RAM of the client device, in megabytes. |
| `customEventNames` | `string[]` | No | Custom event names attached to the session. |
| `funnelProgresses` | `FunnelProgress[]` | No | Largest step reached for each funnel on the session. UniverseSessionMetadataService.PlaySessions.FunnelProgress.FunnelName and UniverseSessionMetadataService.PlaySessions.FunnelProgress.Step are always set. UniverseSessionMetadataService.PlaySessions.FunnelProgress.StepName is null when that step was stored without a name. |
| `playerSupportRequestIds` | `string[]` | No | Identifiers of player support requests filed during the session, in the form a creator uses to open the request. A request that cannot be shown for this universe is omitted. The contents of the request are not returned. |
| `hasSessionLog` | `boolean` | No | Whether the session has a session log. The log itself is not returned. False when the session has no log. |
| `hasMicroProfiler` | `boolean` | No | Whether the session has a MicroProfiler capture. The capture itself is not returned. False when the session has none. |
| `hasSceneAnalysis` | `boolean` | No | Whether the session has a Scene Analysis capture. The capture itself is not returned. False when the session has none. |

### Platform

Kind of device a session was played on. Sent and returned as one of Phone, Tablet, Computer,
Console, VR, TV, or Web.

Values: `Phone`, `Tablet`, `Computer`, `Console`, `VR`, `TV`, `Web`

### OperatingSystem

Operating system a session was played on. Sent and returned as Unknown, Android, iOS, Windows,
OSX, Xbox, or PlayStation.

Values: `Unknown`, `Android`, `iOS`, `Windows`, `OSX`, `Xbox`, `PlayStation`

### ExitReason

How a play session ended. Sent and returned as Crashed, Ended, or Active.

Values: `Crashed`, `Ended`, `Active`

### FunnelProgress

Largest step reached for one funnel during a play session.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `funnelName` | `string` | No | Funnel name. |
| `step` | `integer` | No | Largest step observed for UniverseSessionMetadataService.PlaySessions.FunnelProgress.FunnelName. |
| `stepName` | `string` | No | Name of UniverseSessionMetadataService.PlaySessions.FunnelProgress.Step. Null when the indexed entry has no step name, including sessions written before step names were stored. |

### NumericRangeFilter

An inclusive numeric range. Omit either bound to leave that side open. Neither bound may be
negative, and `min` cannot be greater than `max`.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `min` | `number` | No | Lowest accepted value, inclusive. Omit to leave this side open. |
| `max` | `number` | No | Highest accepted value, inclusive. Omit to leave this side open. |

### UniverseSessionMetadataService.Place

A place of a universe that play sessions were recorded in, together with the versions of it
that were played.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `placeId` | `string` | No | Id of the place, as a string. The play session query accepts the same id as a number in `placeIds`. |
| `placeName` | `string` | No | Name of the place. Empty when no name is available, and `InGameCreated` for a place created while the experience is running. |
| `versions` | `integer[]` | No | Up to 100 of the most-played versions of the place, listed from newest to oldest. |

### PlaceSummaryForGameRestart

Per-place forecast data for a game restart.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `playersImpacted` | `integer` | No | Number of players that would be kicked during the restart. |
| `totalPlayers` | `integer` | No | Total players currently in the place, including those not impacted. |
| `instancesImpacted` | `integer` | No | Number of instances that would be closed. |
| `totalInstances` | `integer` | No | Total instances for the place. |
| `latestPlaceVersion` | `string` | No | The most recent version of the place in any active server. |
| `publishTime` | `string` | No | Timestamp for the publication of the latest place version. |
| `isNotInUniverse` | `boolean` | No | Whether the place does not belong to the universe. True when a place moved to a different universe but still has active servers from before. |
| `playersPerVersion` | `object` | No | Player count per place version. |
| `instancesPerVersion` | `object` | No | Instance count per place version. |

### PlaceFilter

Filter for which versions of a place to restart.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `versions` | `integer[]` | No | List of placeVersions to restart. Mutually exclusive with ServerManagementService.V2.Models.PlaceFilter.ExcludeCurrentVersion. If any place in a restart request specifies versions, every place must. |
| `excludeCurrentVersion` | `boolean` | No | If true, all versions except the most recently published will be restarted. Mutually exclusive with ServerManagementService.V2.Models.PlaceFilter.Versions. |

### RestartStatus

Status of a game restart.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `universeId` | `string` | No | Universe ID. |
| `scheduledTime` | `string` | No | When the restart was launched (scheduled time). |
| `startTime` | `string` | No | When the bleed-off period ends and restarts begin. |
| `placeRestartStatuses` | `object` | No | Per-place statuses keyed by place ID. |

### PlaceRestartStatus

Per-place restart status.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `state` | `RestartState` | No | Current state of the place restart. |
| `startTime` | `string` | No | When the place restart started. |
| `endTime` | `string` | No | When the place restart ended (null if still in progress). |
| `totalPlayers` | `integer` | No | Initial total count of players to be kicked. |
| `totalInstances` | `integer` | No | Initial total count of instances to be restarted. |
| `remainingPlayers` | `integer` | No | Remaining players to be kicked. |
| `remainingInstances` | `integer` | No | Remaining instances to be closed. |
| `filter` | `PlaceFilter` | No | The filter that was applied to select which versions to restart. |
| `latestVersion` | `string` | No | Latest version at the time of the restart. |

### RestartState

The current state of a place restart.

Values: `DELAYING`, `RESTARTING`, `SUCCEEDED`

### GameServerLog

Response model for listing a game server log

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `messageTimestampMs` | `string` | Yes | The timestamp the log was received |
| `universeId` | `integer` | Yes | The universe where the log was created |
| `placeId` | `string` | Yes | The place where the log was created |
| `placeVersion` | `string` | Yes | The place version on which the log was created |
| `jobId` | `string` | Yes | The Game Server id where the log was created |
| `severity` | `LogSeverity` | Yes | The severity of the log |
| `message` | `string` | Yes | The log message |
| `stackTrace` | `string` | Yes | The stack trace of the log |
| `messageTemplate` | `string` | No | Optional message template included with structured logging |
| `context` | `string` | No | Optional message context included with structured logging |
| `loggerFullPath` | `string` | No | The full path of the logger that emitted the log entry |
| `skippedCount` | `integer` | Yes | How many duplicate versions of this message were present in the same time window as this log |
| `rateLimitedCount` | `integer` | Yes | How many more messages were present in the time window beyond our overall rate limits |
| `structuredStackTrace` | `StructuredStackFrame[]` | No | A list of ServerManagementService.V2.Models.StructuredStackFrame metadata, identifying the script that errored when combined with the ServerManagementService.V2.Models.GameServerLog.PlaceVersion |

### LogSeverity

Defines the various log severity types with values:
Output (0), Info (1), Warning (2), Error (3)

Values: `0`, `1`, `2`, `3`

### StructuredStackFrame

Part of the ServerManagementService.V2.Models.GameServerLog and ServerManagementService.V2.Models.ClientLog response objects.
Representing the metadata for a single frame in a structured stack trace.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `line` | `integer` | Yes | The line number where the error occurred. |
| `function` | `string` | No | The name of the function in which the error occurred. |
| `scriptPath` | `string` | No | The data model path to the script where the error occurred. |
| `scriptUniqueId` | `string` | No | The unique id for the script where the error occurred. Will be null for frames where the code was from ```loadScript``` or ```require(assetId)```. If ServerManagementService.V2.Models.StructuredStackFrame.IsDynamic is true, this will be a dynamic id that does not refer to a script in the studio Data Model. |
| `isDynamic` | `boolean` | No | Identifies whether the ServerManagementService.V2.Models.StructuredStackFrame.ScriptUniqueId refers to a script that exists in the Studio Data Model. If this is true, then the script that generated the error was copied at runtime. This includes Starter scripts (e.g. StarterGui, StarterPack, StarterPlayerScripts, StarterCharacterScripts). |

### GameServer

Response model for listing a Game Server

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `placeId` | `string` | Yes | The place ID this game server belongs to. |
| `placeVersion` | `string` | Yes | The place version this game server belongs to. |
| `jobId` | `string` | Yes | The unique ID for this server. |
| `engineVersion` | `string` | Yes | The RCC Version the server is running |
| `createTime` | `string` | Yes | The time this server was created. |
| `uptime` | `string` | Yes | How long this server has been running. |
| `memoryUsageBytes` | `integer` | Yes | The Memory Usage of the server in bytes. |
| `frameRate` | `number` | Yes | The Server Frame Rate. |
| `occupancy` | `integer` | Yes | The current number of users in the server. |
| `maxOccupancy` | `integer` | Yes | The maximum number of users in the server. |
| `type` | `ServerType` | Yes | The Type of Server. |
| `full` | `boolean` | Yes | Whether the server is at max occupancy. |
| `shutDown` | `boolean` | Yes | Whether the server has been shutdown. |
| `status` | `ServerStatus` | Yes | Creator-visible server status. |
| `terminationTime` | `string` | Yes | The time the server terminated. Null while ServerManagementService.V2.Models.GameServer.ShutDown is false. |
| `playerIds` | `integer[]` | Yes | The list of PlayerIds in the server |
| `serverRegion` | `string` | No | The region of the server, as nearest Airport Code (Metro) |

### ServerType

Defines the different types of servers

Values: `0`, `1`, `2`, `3`, `4`, `5`

### ServerStatus

Server status that is visible to creators.
This is derived from the shutdown reason for shutdown rows; it is always "Active" for currently live servers.

Values: `active`, `shut_down`, `restarted`, `roblox_restarted`, `crashed`, `out_of_memory`, `moderated`, `pending`, `developer_restarted`, `unspecified`

### FilterFieldInfo

Describes the metadata and available values for a single filter field.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `field` | `FilterField` | No | The technical name of the field. |
| `type` | `FilterType` | No | The data type of the filter values. |
| `values` | `any[]` | No | The list of available values for the filter. |

### FilterType

Enum describing the data type of a filter field's values.

Values: `String`, `Number`

### ClientLog

A log entry emitted by a client during a play session.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `messageTimestampMs` | `string` | Yes | The UTC timestamp when the logging system received the entry. |
| `universeId` | `integer` | Yes | The universe that contains the play session. |
| `placeId` | `string` | Yes | The place that emitted the entry. |
| `placeVersion` | `string` | Yes | The version of the place that emitted the entry. |
| `sessionId` | `string` | Yes | The UUID that identifies the client play session. |
| `severity` | `LogSeverity` | Yes | The severity: output (0), info (1), warning (2), or error (3). |
| `message` | `string` | Yes | The log message. |
| `stackTrace` | `string` | Yes | The stack trace attached to the entry. |
| `messageTemplate` | `string` | No | The optional message template from structured logging. |
| `context` | `string` | No | The optional structured logging context. |
| `loggerFullPath` | `string` | No | The full path of the logger that emitted the log entry. |
| `skippedCount` | `integer` | Yes | The number of duplicate messages coalesced into this entry. |
| `rateLimitedCount` | `integer` | Yes | The number of messages suppressed after rate limiting. |
| `structuredStackTrace` | `StructuredStackFrame[]` | No | A list of ServerManagementService.V2.Models.StructuredStackFrame metadata, identifying the script that errored when combined with the ServerManagementService.V2.Models.ClientLog.PlaceVersion |