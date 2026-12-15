---
name: "Configs"
last_updated: 2026-12-14T17:58:11Z
type: feature
api_base_url: "https://apis.roblox.com"
endpoints: 9
auth: [api-key, oauth2, cookie]
description: "Manage your in-experience config values in real time without restarting servers"
---

# Configs

Manage your in-experience config values in real time without restarting servers. See the [Configs guide](https://create.roblox.com/docs/cloud/guides/configs) for Open Cloud setup and usage.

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

- GET /creator-configs-public-api/v1/configs/universes/{universeId}/repositories/{repository} — Gets published config values without metadata.
- GET /creator-configs-public-api/v1/configs/universes/{universeId}/repositories/{repository}/draft — Gets the current draft.
- PATCH /creator-configs-public-api/v1/configs/universes/{universeId}/repositories/{repository}/draft — Partially updates the draft.
- DELETE /creator-configs-public-api/v1/configs/universes/{universeId}/repositories/{repository}/draft — Resets (deletes) the current draft.
- PUT /creator-configs-public-api/v1/configs/universes/{universeId}/repositories/{repository}/draft:overwrite — Overwrites the entire draft with the request payload.
- GET /creator-configs-public-api/v1/configs/universes/{universeId}/repositories/{repository}/full — Gets full config with metadata.
- POST /creator-configs-public-api/v1/configs/universes/{universeId}/repositories/{repository}/publish — Publishes draft changes.
- GET /creator-configs-public-api/v1/configs/universes/{universeId}/repositories/{repository}/revisions — Lists revision history.
- POST /creator-configs-public-api/v1/configs/universes/{universeId}/repositories/{repository}/revisions/{revisionId}/restore — Stages a revert to a previous revision.

## Endpoints

### GET /creator-configs-public-api/v1/configs/universes/{universeId}/repositories/{repository}

Gets published config values without metadata.

Returns the latest published config values without metadata and decorators.
This response can be used as a direct copy-and-paste to the draft update endpoints.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `universe:read`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universeId` | path | `string` | Yes |  |
| `repository` | path | `Repository` | Yes | InExperienceConfig  RecommendationServicesConfig  DataStoresConfig  ExtendedServicesConfig  LeaderboardsConfig  ExperienceUserConfig  JourneysConfig  AntiCheatConfig  DataCaptureConfig Valid values: `InExperienceConfig`, `RecommendationServicesConfig`, `DataStoresConfig`, `ExtendedServicesConfig`, `LeaderboardsConfig`, `ExperienceUserConfig`, `JourneysConfig`, `AntiCheatConfig`, `DataCaptureConfig` |

**Responses:**

- `200`: OK → `ConfigRepositoryValues`
- `400`: Bad Request → `ActionResult`
- `401`: Unauthorized → `ActionResult`
- `404`: The universe has no published configuration for this repository yet (nothing has been published, every publish was empty, or the first publish is still rolling out). The response `detail` says so; unpublished changes are returned by the draft endpoint. → `ActionResult`

**Response fields** (`ConfigRepositoryValues`)

See [ConfigRepositoryValues](#configrepositoryvalues) in Models.

**Response example:**
```json
{
  "metadata": {
    "configVersion": 0
  },
  "entries": "...",
  "conditionalRules": {
    "rules": "...",
    "rulesOrder": [
      "string"
    ]
  }
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `404`: Check the ID format and the path. The resource may not exist. 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 3000/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/creator-configs-public-api/v1/configs/universes/{UNIVERSEID}/repositories/{REPOSITORY}"
```

### GET /creator-configs-public-api/v1/configs/universes/{universeId}/repositories/{repository}/draft

Gets the current draft.

Returns the current draft changes for the configuration repository.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `universe:read`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universeId` | path | `string` | Yes |  |
| `repository` | path | `Repository` | Yes | InExperienceConfig  RecommendationServicesConfig  DataStoresConfig  ExtendedServicesConfig  LeaderboardsConfig  ExperienceUserConfig  JourneysConfig  AntiCheatConfig  DataCaptureConfig Valid values: `InExperienceConfig`, `RecommendationServicesConfig`, `DataStoresConfig`, `ExtendedServicesConfig`, `LeaderboardsConfig`, `ExperienceUserConfig`, `JourneysConfig`, `AntiCheatConfig`, `DataCaptureConfig` |

**Responses:**

- `200`: OK → `ConfigRepositoryDraft`
- `400`: Bad Request → `ActionResult`
- `401`: Unauthorized → `ActionResult`
- `404`: No draft exists for this repository in the universe. A draft is created by the first update or overwrite of the draft, or by restoring a revision, and is removed when it is published or deleted, so this is also the normal state right after a publish. The response `detail` says so. → `ActionResult`

**Response fields** (`ConfigRepositoryDraft`)

See [ConfigRepositoryDraft](#configrepositorydraft) in Models.

**Response example:**
```json
{
  "draftHash": "string",
  "entries": "...",
  "conditionalRules": {
    "rules": "...",
    "rulesOrder": [
      "string"
    ]
  }
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `404`: Check the ID format and the path. The resource may not exist. 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 3000/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/creator-configs-public-api/v1/configs/universes/{UNIVERSEID}/repositories/{REPOSITORY}/draft"
```

### PATCH /creator-configs-public-api/v1/configs/universes/{universeId}/repositories/{repository}/draft

Partially updates the draft.

Updates the draft treating the payload as a partial changeset.
If draftHash is provided, this call will fail if the hash doesn't match.
A key not included will not be changed. To indicate deletion, set key to null.
To discard a change, set key to its currently published value.
When `conditionalRules` is omitted or empty (`{}`), the CMS update omits the conditional-rules field so existing published rules remain at publish time;
send a non-empty `conditionalRules` object to merge rule changes.
Entry count and per-value size limits are enforced here via CreatorConfigsPublicApi.Utils.DraftValidationHelper; further schema validation is performed by Config Management.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `universe:write`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universeId` | path | `string` | Yes |  |
| `repository` | path | `Repository` | Yes | InExperienceConfig  RecommendationServicesConfig  DataStoresConfig  ExtendedServicesConfig  LeaderboardsConfig  ExperienceUserConfig  JourneysConfig  AntiCheatConfig  DataCaptureConfig Valid values: `InExperienceConfig`, `RecommendationServicesConfig`, `DataStoresConfig`, `ExtendedServicesConfig`, `LeaderboardsConfig`, `ExperienceUserConfig`, `JourneysConfig`, `AntiCheatConfig`, `DataCaptureConfig` |

**Request Body:** `application/json` — Type: `UpdateDraftRequest`

See [UpdateDraftRequest](#updatedraftrequest) in Models.

**Request example:**
```json
{
  "draftHash": "string",
  "entries": "...",
  "conditionalRules": {
    "rules": "...",
    "rulesOrder": [
      "string"
    ]
  }
}
```

**Responses:**

- `200`: OK → `DraftHashResponse`
- `400`: Bad Request → `ActionResult`
- `401`: Unauthorized → `ActionResult`
- `404`: Not Found → `ActionResult`

**Response fields** (`DraftHashResponse`)

See [DraftHashResponse](#drafthashresponse) in Models.

**Response example:**
```json
{
  "draftHash": "string"
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `404`: Check the ID format and the path. The resource may not exist. 

**Rate Limits:** perApiKeyOwner: 50/minute, perOauth2Authorization: 50/minute, perIp: 1000/minute

**Example:**
```bash
curl -X PATCH -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/creator-configs-public-api/v1/configs/universes/{UNIVERSEID}/repositories/{REPOSITORY}/draft" \
  -H "Content-Type: application/json" \
  -d '{
  "draftHash": "string",
  "entries": "...",
  "conditionalRules": {
    "rules": "...",
    "rulesOrder": [
      "string"
    ]
  }
}'
```

### DELETE /creator-configs-public-api/v1/configs/universes/{universeId}/repositories/{repository}/draft

Resets (deletes) the current draft.

Resets the current draft area. If draftHash is provided, this call will fail if the hash doesn't match.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `universe:write`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universeId` | path | `string` | Yes |  |
| `repository` | path | `Repository` | Yes | InExperienceConfig  RecommendationServicesConfig  DataStoresConfig  ExtendedServicesConfig  LeaderboardsConfig  ExperienceUserConfig  JourneysConfig  AntiCheatConfig  DataCaptureConfig Valid values: `InExperienceConfig`, `RecommendationServicesConfig`, `DataStoresConfig`, `ExtendedServicesConfig`, `LeaderboardsConfig`, `ExperienceUserConfig`, `JourneysConfig`, `AntiCheatConfig`, `DataCaptureConfig` |

**Request Body:** `application/json` — Type: `DeleteDraftRequest`

See [DeleteDraftRequest](#deletedraftrequest) in Models.

**Request example:**
```json
{
  "draftHash": "string"
}
```

**Responses:**

- `200`: OK → `DraftHashResponse`
- `400`: Bad Request → `ActionResult`
- `401`: Unauthorized → `ActionResult`
- `404`: No draft exists for this repository in the universe, so there is nothing to reset. The response `detail` says so. → `ActionResult`

**Response fields** (`DraftHashResponse`)

See [DraftHashResponse](#drafthashresponse) in Models.

**Response example:**
```json
{
  "draftHash": "string"
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `404`: Check the ID format and the path. The resource may not exist. 

**Rate Limits:** perApiKeyOwner: 50/minute, perOauth2Authorization: 50/minute, perIp: 1000/minute

**Example:**
```bash
curl -X DELETE -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/creator-configs-public-api/v1/configs/universes/{UNIVERSEID}/repositories/{REPOSITORY}/draft" \
  -H "Content-Type: application/json" \
  -d '{
  "draftHash": "string"
}'
```

### PUT /creator-configs-public-api/v1/configs/universes/{universeId}/repositories/{repository}/draft:overwrite

Overwrites the entire draft with the request payload.

Full overwrite of current draft. The payload is the expected final state after publish (not a merge with the draft or published config from the client’s perspective).
The service aligns that intent with CMS validation by emitting explicit deletions for published keys and conditional branches omitted from the body.
If a key is not included, it is interpreted as removed.
When `conditionalRules` is included, `conditionalRules.rules` is authoritative for rule definitions:
any conditional rule that exists on the latest published configuration but is omitted from `rules` is removed (same as sending an empty RPN rule).
When `conditionalRules` is omitted, all published conditional rules are removed; entries must not use conditional branches or `.RBX.conditional.*` keys unless you send `conditionalRules`.
If draftHash is provided, this call will fail if the hash doesn't match.
Entry count and per-value size limits are enforced here via CreatorConfigsPublicApi.Utils.DraftValidationHelper; further schema validation is performed by Config Management.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `universe:write`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universeId` | path | `string` | Yes |  |
| `repository` | path | `Repository` | Yes | InExperienceConfig  RecommendationServicesConfig  DataStoresConfig  ExtendedServicesConfig  LeaderboardsConfig  ExperienceUserConfig  JourneysConfig  AntiCheatConfig  DataCaptureConfig Valid values: `InExperienceConfig`, `RecommendationServicesConfig`, `DataStoresConfig`, `ExtendedServicesConfig`, `LeaderboardsConfig`, `ExperienceUserConfig`, `JourneysConfig`, `AntiCheatConfig`, `DataCaptureConfig` |

**Request Body:** `application/json` — Type: `UpdateDraftRequest`

See [UpdateDraftRequest](#updatedraftrequest) in Models.

**Request example:**
```json
{
  "draftHash": "string",
  "entries": "...",
  "conditionalRules": {
    "rules": "...",
    "rulesOrder": [
      "string"
    ]
  }
}
```

**Responses:**

- `200`: OK → `DraftHashResponse`
- `400`: Bad Request → `ActionResult`
- `401`: Unauthorized → `ActionResult`
- `404`: Not Found → `ActionResult`

**Response fields** (`DraftHashResponse`)

See [DraftHashResponse](#drafthashresponse) in Models.

**Response example:**
```json
{
  "draftHash": "string"
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `404`: Check the ID format and the path. The resource may not exist. 

**Rate Limits:** perApiKeyOwner: 50/minute, perOauth2Authorization: 50/minute, perIp: 1000/minute

**Example:**
```bash
curl -X PUT -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/creator-configs-public-api/v1/configs/universes/{UNIVERSEID}/repositories/{REPOSITORY}/draft:overwrite" \
  -H "Content-Type: application/json" \
  -d '{
  "draftHash": "string",
  "entries": "...",
  "conditionalRules": {
    "rules": "...",
    "rulesOrder": [
      "string"
    ]
  }
}'
```

### GET /creator-configs-public-api/v1/configs/universes/{universeId}/repositories/{repository}/full

Gets full config with metadata.

Returns the full config including metadata (version, descriptions, last modified/accessed times).

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `universe:read`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universeId` | path | `string` | Yes |  |
| `repository` | path | `Repository` | Yes | InExperienceConfig  RecommendationServicesConfig  DataStoresConfig  ExtendedServicesConfig  LeaderboardsConfig  ExperienceUserConfig  JourneysConfig  AntiCheatConfig  DataCaptureConfig Valid values: `InExperienceConfig`, `RecommendationServicesConfig`, `DataStoresConfig`, `ExtendedServicesConfig`, `LeaderboardsConfig`, `ExperienceUserConfig`, `JourneysConfig`, `AntiCheatConfig`, `DataCaptureConfig` |

**Responses:**

- `200`: OK → `ConfigRepositoryFull`
- `400`: Bad Request → `ActionResult`
- `401`: Unauthorized → `ActionResult`
- `404`: The universe has no published configuration for this repository yet (nothing has been published, every publish was empty, or the first publish is still rolling out). The response `detail` says so; unpublished changes are returned by the draft endpoint. → `ActionResult`

**Response fields** (`ConfigRepositoryFull`)

See [ConfigRepositoryFull](#configrepositoryfull) in Models.

**Response example:**
```json
{
  "entries": "...",
  "metadata": {
    "configVersion": 0
  },
  "conditionalRules": {
    "rules": "...",
    "rulesOrder": [
      "string"
    ]
  }
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `404`: Check the ID format and the path. The resource may not exist. 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 3000/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/creator-configs-public-api/v1/configs/universes/{UNIVERSEID}/repositories/{REPOSITORY}/full"
```

### POST /creator-configs-public-api/v1/configs/universes/{universeId}/repositories/{repository}/publish

Publishes draft changes.

Applies the current draft to the published config. Requires a draft hash and optional message and deployment strategy.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `universe:write`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universeId` | path | `string` | Yes |  |
| `repository` | path | `Repository` | Yes | InExperienceConfig  RecommendationServicesConfig  DataStoresConfig  ExtendedServicesConfig  LeaderboardsConfig  ExperienceUserConfig  JourneysConfig  AntiCheatConfig  DataCaptureConfig Valid values: `InExperienceConfig`, `RecommendationServicesConfig`, `DataStoresConfig`, `ExtendedServicesConfig`, `LeaderboardsConfig`, `ExperienceUserConfig`, `JourneysConfig`, `AntiCheatConfig`, `DataCaptureConfig` |

**Request Body:** `application/json` — Type: `PublishDraftRequest`

See [PublishDraftRequest](#publishdraftrequest) in Models.

**Request example:**
```json
{
  "draftHash": "string",
  "message": "string",
  "deploymentStrategy": "GradualRollout"
}
```

**Responses:**

- `200`: OK → `PublishDraftResponse`
- `400`: Bad Request → `ActionResult`
- `401`: Unauthorized → `ActionResult`
- `404`: No draft exists for this repository in the universe, so there is nothing to publish. Update or overwrite the draft first. The response `detail` says so. → `ActionResult`

**Response fields** (`PublishDraftResponse`)

See [PublishDraftResponse](#publishdraftresponse) in Models.

**Response example:**
```json
{
  "configVersion": 0
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `404`: Check the ID format and the path. The resource may not exist. 

**Rate Limits:** perApiKeyOwner: 10/minute, perOauth2Authorization: 10/minute, perIp: 500/minute

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/creator-configs-public-api/v1/configs/universes/{UNIVERSEID}/repositories/{REPOSITORY}/publish" \
  -H "Content-Type: application/json" \
  -d '{
  "draftHash": "string",
  "message": "string",
  "deploymentStrategy": "GradualRollout"
}'
```

### GET /creator-configs-public-api/v1/configs/universes/{universeId}/repositories/{repository}/revisions

Lists revision history.

Returns the list of previous revisions to the repository. Supports optional start/end time and pagination.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `universe:read`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universeId` | path | `string` | Yes |  |
| `repository` | path | `Repository` | Yes | InExperienceConfig  RecommendationServicesConfig  DataStoresConfig  ExtendedServicesConfig  LeaderboardsConfig  ExperienceUserConfig  JourneysConfig  AntiCheatConfig  DataCaptureConfig Valid values: `InExperienceConfig`, `RecommendationServicesConfig`, `DataStoresConfig`, `ExtendedServicesConfig`, `LeaderboardsConfig`, `ExperienceUserConfig`, `JourneysConfig`, `AntiCheatConfig`, `DataCaptureConfig` |
| `startTime` | query | `string` | No | Optional start time for filtering revisions. |
| `endTime` | query | `string` | No | Optional end time for filtering revisions. |
| `MaxPageSize` | query | `integer` | No | Maximum page size. |
| `Skip` | query | `integer` | No | Number of items to skip. |
| `SearchKey` | query | `string` | No | Search key to filter by. |
| `SortOrder` | query | `string` | No | Sort order (e.g., "SORT_ORDER_DESCENDING", "SORT_ORDER_ASCENDING"). |
| `SortKey` | query | `string` | No | Sort key (e.g., "SORT_KEY_LAST_MODIFIED_TIME"). |

**Responses:**

- `200`: OK → `ListRevisionsResponse`
- `400`: Bad Request → `ActionResult`
- `401`: Unauthorized → `ActionResult`
- `404`: Not Found → `ActionResult`

**Response fields** (`ListRevisionsResponse`)

See [ListRevisionsResponse](#listrevisionsresponse) in Models.

**Response example:**
```json
{
  "revisions": [
    {
      "revisionId": "string",
      "version": 0,
      "time": "2024-01-01T00:00:00Z",
      "publishedBy": "string",
      "message": "string",
      "deploymentResult": "string",
      "autoRestoreToVersion": 0,
      "changes": "...",
      "conditionalRulesChanges": "..."
    }
  ]
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `404`: Check the ID format and the path. The resource may not exist. 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 3000/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/creator-configs-public-api/v1/configs/universes/{UNIVERSEID}/repositories/{REPOSITORY}/revisions"
```

### POST /creator-configs-public-api/v1/configs/universes/{universeId}/repositories/{repository}/revisions/{revisionId}/restore

Stages a revert to a previous revision.

Attempts to restore configs to the provided revision. This will clear the staging and stage a revert commit.
You must call publish for the revert to take effect.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `universe:write`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universeId` | path | `string` | Yes |  |
| `repository` | path | `Repository` | Yes | InExperienceConfig  RecommendationServicesConfig  DataStoresConfig  ExtendedServicesConfig  LeaderboardsConfig  ExperienceUserConfig  JourneysConfig  AntiCheatConfig  DataCaptureConfig Valid values: `InExperienceConfig`, `RecommendationServicesConfig`, `DataStoresConfig`, `ExtendedServicesConfig`, `LeaderboardsConfig`, `ExperienceUserConfig`, `JourneysConfig`, `AntiCheatConfig`, `DataCaptureConfig` |
| `revisionId` | path | `string` | Yes |  |

**Responses:**

- `200`: OK → `DraftHashResponse`
- `400`: Bad Request → `ActionResult`
- `401`: Unauthorized → `ActionResult`
- `404`: Not Found → `ActionResult`

**Response fields** (`DraftHashResponse`)

See [DraftHashResponse](#drafthashresponse) in Models.

**Response example:**
```json
{
  "draftHash": "string"
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `404`: Check the ID format and the path. The resource may not exist. 

**Rate Limits:** perApiKeyOwner: 10/minute, perOauth2Authorization: 10/minute, perIp: 500/minute

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/creator-configs-public-api/v1/configs/universes/{UNIVERSEID}/repositories/{REPOSITORY}/revisions/{REVISIONID}/restore"
```

## Models

### Repository

Public API repository identifier. Only values exposed by the public API are included;
internal repository types are not exposed to allow development and testing before enabling.

InExperienceConfig

RecommendationServicesConfig

DataStoresConfig

ExtendedServicesConfig

LeaderboardsConfig

ExperienceUserConfig

JourneysConfig

AntiCheatConfig

DataCaptureConfig

Values: `InExperienceConfig`, `RecommendationServicesConfig`, `DataStoresConfig`, `ExtendedServicesConfig`, `LeaderboardsConfig`, `ExperienceUserConfig`, `JourneysConfig`, `AntiCheatConfig`, `DataCaptureConfig`

### ConfigRepositoryValues

A representation of a configuration repository with just the values (no metadata or decorators).
This response can be used as a direct copy-and-paste to the draft update endpoints.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `metadata` | `ConfigRepositoryMetadata` | No | Metadata about the configuration repository. |
| `entries` | `object` | No | The configuration entries (key-value pairs) in the repository. |
| `conditionalRules` | `ConditionalRulesPayload` | No | Conditional RPN rules and evaluation order, when any exist. |

### ConfigRepositoryDraft

A representation of the current draft changes for a configuration repository.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `draftHash` | `string` | No | The hash of the draft for concurrency control. |
| `entries` | `object` | No | The configuration entries in the draft (key to value and optional description). |
| `conditionalRules` | `ConditionalRulesPayload` | No | Conditional rules staged on the draft, when any exist. |

### UpdateDraftRequest

Request model for draft updates: PATCH uses a partial merge; PUT `draft:overwrite` treats the body as the full intended configuration after publish.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `draftHash` | `string` | No | The previous draft hash for concurrency control. If provided, the update will fail if it doesn't match. |
| `entries` | `object` | No | On PATCH, keys not included are unchanged; set a key to null to delete a branch or entry per merge rules. On PUT `draft:overwrite`, this map is the authoritative final entry set: any key present on the latest published configuration but omitted here is removed, and any conditional branch omitted for a key that remains is removed. |
| `conditionalRules` | `ConditionalRulesPayload` | No | Optional conditional rules. On PATCH, merges with the current draft rules when this payload is non-empty (any rule id or `rulesOrder` entry). Omit the property or send an empty object `{}` to leave rules unchanged (draft rules, or latest published rules if the draft has none yet). On PUT `draft:overwrite`, when this property is present, CreatorConfigsPublicApi.Models.ConditionalRulesPayload.Rules is the full intended rule set after publish: rules that exist on the latest published configuration but are omitted are removed. When omitted on overwrite, all published conditional rules are cleared (entries must not reference conditionals unless you provide this object). |

### DraftHashResponse

Response model containing the draft hash.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `draftHash` | `string` | No | The hash of the draft for concurrency control. |

### DeleteDraftRequest

Request model for deleting/resetting a draft.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `draftHash` | `string` | No | The previous draft hash for concurrency control. If provided, the delete will fail if it doesn't match. |

### ConfigRepositoryFull

A full representation of a configuration repository, including all entries and their metadata.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `entries` | `object` | No | The configuration entries (key-value with metadata such as description, last modified/accessed times). |
| `metadata` | `ConfigRepositoryMetadata` | No | Metadata about the configuration repository. |
| `conditionalRules` | `ConditionalRulesPayload` | No | Conditional RPN rules and evaluation order, when any exist. |

### PublishDraftRequest

Request model for publishing a draft.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `draftHash` | `string` | No | The draft hash for concurrency control. If provided, the publish will fail if it doesn't match. |
| `message` | `string` | No | The message describing the changes being published. |
| `deploymentStrategy` | `DeploymentStrategy` | No | The deployment strategy to use when publishing.  Invalid  GradualRollout  Immediate |

### PublishDraftResponse

Response model for publishing a draft.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `configVersion` | `integer` | No | The configuration version after publishing. |

### ListRevisionsResponse

Response model for listing revisions.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `revisions` | `RevisionResponse[]` | No | The list of revisions. |

### RevisionResponse

Response model for a revision.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `revisionId` | `string` | No | The revision ID. |
| `version` | `integer` | No | The version number. |
| `time` | `string` | No | The time the revision was created/updated. |
| `publishedBy` | `string` | No | The user ID who published this revision. |
| `message` | `string` | No | The message describing the changes. |
| `deploymentResult` | `string` | No | The deployment result status. |
| `autoRestoreToVersion` | `integer` | No | The version to auto-restore to, or -1 if not applicable. |
| `changes` | `object` | No | The changes in this revision, keyed by entry key. |
| `conditionalRulesChanges` | `ConditionalRulesChangesPayload` | No | Optional delta for conditional rules when this revision touched rules or evaluation order. |

### RevisionChange

Represents a change in a revision, showing before and after values.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `before` | `any` | No | The value before the change. Null if the key was added. |
| `after` | `any` | No | The value after the change. Null if the key was deleted. |

### ConditionalRulesChangesPayload

Minimal delta for conditional rules on a revision (optional extension on list revisions).

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `rulesOrder` | `RulesOrderDeltaPayload` | No |  |
| `rules` | `object` | No |  |

### RulesOrderDeltaPayload

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `before` | `string[]` | No |  |
| `after` | `string[]` | No |  |

### RuleDeltaPayload

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `before` | `any` | No |  |
| `after` | `any` | No |  |

### DeploymentStrategy

Deployment strategy for publishing configurations.

Invalid

GradualRollout

Immediate

Values: `Invalid`, `GradualRollout`, `Immediate`

### ConfigValueFull

A full representation of a configuration value, including its metadata.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `variants` | `ConfigVariantDto[]` | No | Non-default branches (e.g. conditional), when present. |
| `value` | `any` | No | The value of the configuration entry. |
| `description` | `string` | No | A description of the configuration entry. |
| `lastModifiedTime` | `string` | No | The time when the configuration entry was last modified. |
| `lastAccessedTime` | `string` | No | The time when the configuration entry was last accessed. |

### ConfigRepositoryMetadata

Metadata about the configuration repository.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `configVersion` | `integer` | No | The version of the configuration repository. |

### ConditionalRulesPayload

Public JSON shape for conditional rules (`rules` + `rulesOrder`), aligned with CMS `ConditionalRules`.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `rules` | `object` | No | RPN rules keyed by condition id. On `draft:overwrite`, omitting a rule id that exists on published removes that rule; JSON `null` tombstones; `{ "tokens": [] }` is an explicit empty rule. |
| `rulesOrder` | `string[]` | No | Evaluation order (condition ids). |

### ConditionalRuleDefinition

JSON shape of an RPN conditional rule in public API requests.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `tokens` | `RpnTokenDto[]` | No | Postfix RPN token sequence. |

### RpnTokenDto

One RPN token: either a logical/comparison ConditionalRuleOperator or an operand object.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `operator` | `ConditionalRuleOperator` | No | OPERATOR_AND  OPERATOR_OR  OPERATOR_NOT  OPERATOR_EQ  OPERATOR_NE  OPERATOR_GT  OPERATOR_LT  OPERATOR_GTE  OPERATOR_LTE  OPERATOR_IN  OPERATOR_NIN |
| `operand` | `RpnOperandDto` | No | RPN operand: attribute reference or literal value. |

### ConditionalRuleOperator

RPN token operator values for public HTTP JSON, aligned with
`roblox.creatorexperienceconfig.conditionrules.v1.Operator` numeric values `1`–`11`.
The proto `OPERATOR_INVALID` (`0`) is not exposed here; unknown or invalid operators are rejected at deserialization.
JSON uses proto symbolic names (`OPERATOR_AND`, …) via Google.Protobuf.Reflection.OriginalNameAttribute.

OPERATOR_AND

OPERATOR_OR

OPERATOR_NOT

OPERATOR_EQ

OPERATOR_NE

OPERATOR_GT

OPERATOR_LT

OPERATOR_GTE

OPERATOR_LTE

OPERATOR_IN

OPERATOR_NIN

Values: `OPERATOR_AND`, `OPERATOR_OR`, `OPERATOR_NOT`, `OPERATOR_EQ`, `OPERATOR_NE`, `OPERATOR_GT`, `OPERATOR_LT`, `OPERATOR_GTE`, `OPERATOR_LTE`, `OPERATOR_IN`, `OPERATOR_NIN`

### RpnOperandDto

RPN operand: attribute reference or literal value.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `attributeReference` | `string` | No |  |
| `literalValue` | `LiteralValueDto` | No | Literal constant for an RPN operand. |

### LiteralValueDto

Literal constant for an RPN operand.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `booleanValue` | `boolean` | No |  |
| `integerValue` | `integer` | No |  |
| `doubleValue` | `number` | No |  |
| `stringValue` | `string` | No |  |

### ConfigVariantDto

A non-default branch on a config entry (public API discriminated variant).

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `type` | `ConfigVariantType` | No | Variant discriminator (e.g. conditional branch).  conditional |
| `variantTypeId` | `string` | No | Identifier for this variant within CreatorConfigsPublicApi.Models.ConfigVariantDto.Type (e.g. conditional rule id for CreatorConfigsPublicApi.Models.ConfigVariantType.Conditional). |
| `value` | `any` | No |  |

### ConfigVariantType

Discriminator for entries in CreatorConfigsPublicApi.Models.ConfigVariantDto variant lists (full config and revision snapshots).

conditional

Values: `conditional`

### ConfigDraftEntry

A draft entry containing a value and optional description.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `value` | `any` | No | The value of the configuration entry. |
| `description` | `string` | No | A description of the configuration entry. |