---
name: "Metadata"
last_updated: 2026-12-14T17:58:11Z
type: feature
api_base_url: "https://apis.roblox.com"
endpoints: 3
legacy_endpoints: 17
auth: [api-key, oauth2, cookie]
description: "Retrieve configuration metadata and system information from various Roblox services, including settings, quotas, and limits"
---

# Metadata

Retrieve configuration metadata and system information from various Roblox services, including settings, quotas, and limits.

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

Every endpoint in this feature. Endpoints marked *(legacy page)* are deprecated, have a recommended replacement, are served from a legacy domain instead of the base URL, or accept only cookie authentication. They are documented on [Metadata (legacy)](/docs/cloud/reference/features/metadata-legacy.md).

- GET /cloud-authentication/v1/scopes — Gets the current scope-centric (v2) configuration, mainly for the UI.
- GET /doc-site/v2/feeds — Returns mixed content feeds for a surface.
- GET /oauth/v1/scopes
- GET gameinternationalization.roblox.com/v1/autolocalization/metadata — Metadata for AutoLocalization Configuration *(deprecated, legacy page, use `GET https://apis.roblox.com/legacy-localization-tables/v1/autolocalization/metadata`)*
- GET clientsettings.roblox.com/v1/client-version/{binaryType} — Get client version information for specific binary type *(legacy page, use `GET https://clientsettings.roblox.com/v2/client-version/{binaryType}`)*
- GET clientsettings.roblox.com/v1/installer-cdns — Get information about which CDNs to use for installation. *(legacy page)*
- GET clientsettings.roblox.com/v1/mobile-client-version — Get mobile client version information based on app version parameter *(legacy page)*
- GET games.roblox.com/v1/vip-servers/{id} — Get necessary data to generate webpage for a private server *(legacy page)*
- GET clientsettings.roblox.com/v2/android-binaries/{version}/channels/{channelName} — Retrieve the Android binary information for a given version and channel name. *(legacy page)*
- GET clientsettings.roblox.com/v2/beta-program-channel-version — Get the channel and current version guid of a beta program the currently logged in user may use, whether or not they are opted in to it. Only desktop Studio and Player binary types (MacStudio, WindowsStudio64, MacPlayer, WindowsPlayer) are supported for now. *(legacy page)*
- GET clientsettings.roblox.com/v2/client-version/{binaryType} — Get client version information for specific binary type *(legacy page)*
- GET clientsettings.roblox.com/v2/client-version/{binaryType}/channel/{channelName} — Get client version information for specific binary type *(legacy page)*
- GET clientsettings.roblox.com/v2/compression-dictionaries — Returns a listing of all known compression dictionaries, including their SHA256 and creation date. This will be sorted by creation date, with the most recent dictionaries first. *(legacy page)*
- GET clientsettings.roblox.com/v2/compression-dictionaries/{dictionarySha256} — Returns the specified compression dictionary as a file download. *(legacy page)*
- GET clientsettings.roblox.com/v2/ota-version/{binaryType} — Get OTA information for a specific binary type with a given version on some channel. When a named channel has no OTA config for that version, the version is ignored and the channel's config is returned. Returns empty list if no updates are found or channel/application with the given version does not exist in CVS. *(legacy page)*
- GET notifications.roblox.com/v2/push-notifications/chrome-manifest — Get Chrome Manifest to link GCM project to Chrome Browser *(legacy page)*
- GET notifications.roblox.com/v2/push-notifications/get-current-device-destination — Gets the current device destination *(legacy page)*
- GET notifications.roblox.com/v2/push-notifications/metadata — Gets the corresponding metadata for the specified notification *(legacy page)*
- GET notifications.roblox.com/v2/stream-notifications/metadata — Get Notification Stream metadata. *(legacy page)*
- GET clientsettings.roblox.com/v2/user-channel — Get channel name for currently logged in user *(legacy page)*

## Endpoints

### GET /cloud-authentication/v1/scopes

Gets the current scope-centric (v2) configuration, mainly for the UI.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `scope:read`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `groupId.value` | query | `integer` | No |  |
| `locale` | query | `string` | No |  |

**Responses:**

- `200`: OK → `GetScopesResponse`
- `default`: Error → `Status`

**Response fields** (`GetScopesResponse`)

See [GetScopesResponse](#getscopesresponse) in Models.

**Response example:**
```json
{
  "scopes": [
    {
      "scopeType": "string",
      "operation": "string",
      "targetType": "string",
      "translationKey": "string",
      "riskLevel": "RISK_LEVEL_LOW",
      "groupAllowed": false,
      "firstPartyOauthOnly": false,
      "description": "string",
      "displaySection": "string"
    }
  ],
  "scopeTypes": [
    {
      "name": "string",
      "translationKey": "string",
      "product": "string"
    }
  ],
  "targetTypes": [
    {
      "name": "string",
      "requiredParts": "...",
      "optionalParts": "...",
      "translationKey": "string"
    }
  ],
  "targetParts": [
    {
      "name": "string",
      "type": "VALUE_TYPE_INT64",
      "constraints": "...",
      "translationKey": "string"
    }
  ],
  "operations": [
    {
      "name": "string",
      "translationKey": "string"
    }
  ],
  "products": [
    {
      "name": "string",
      "translationKey": "string"
    }
  ]
}
```

**Rate Limits:** perApiKeyOwner: 100/minute, perIpApiKeyOverride: 5000/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud-authentication/v1/scopes"
```

### GET /doc-site/v2/feeds

Returns mixed content feeds for a surface.

Supports pagination and optional feed type filters for the doc site.

**Auth:** API Key (`x-api-key` header)

**Scopes:** `creator-hub:read`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `surfaceType` | query | `string` | No |  |
| `feedTypes` | query | `string` | No |  |
| `perPage` | query | `integer` | No |  |
| `page` | query | `integer` | No |  |

**Responses:**

- `200`: OK → `GetFeedsResponse`
- `400`: Bad Request

**Response fields** (`GetFeedsResponse`)

See [GetFeedsResponse](#getfeedsresponse) in Models.

**Response example:**
```json
{
  "feedItems": [
    {
      "feedType": "string",
      "id": "string",
      "title": "string",
      "titleKey": "string",
      "description": "string",
      "descriptionKey": "string",
      "order": 0,
      "thumbnails": "...",
      "url": "string",
      "placeId": "string",
      "universeId": "string",
      "duration": "string",
      "difficulty": "string",
      "categories": "...",
      "badge": "string",
      "authorAvatarUrl": "string",
      "authorName": "string",
      "authorUserId": "string",
      "createdAtUtcTime": "string",
      "startedAtUtcTime": "string",
      "endedAtUtcTime": "string",
      "likeCount": 0,
      "commentCount": 0
    }
  ],
  "meta": {
    "currentPage": 0,
    "lastPage": 0,
    "perPage": 0,
    "total": 0
  }
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. 

**Rate Limits:** perApiKeyOwner: 1000/minute, perIpApiKeyOverride: 1000/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/doc-site/v2/feeds"
```

### GET /oauth/v1/scopes

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `scope:read`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `locale` | query | `string` | No |  |

**Responses:**

- `200`: OK → `ApplicationAuthorizationsApi.Models.Response.ScopesConfigurationResponse`
- `429`: Too Many Requests → `ApplicationAuthorizationsApi.Models.Response.ErrorResponse`

**Response fields** (`ApplicationAuthorizationsApi.Models.Response.ScopesConfigurationResponse`)

See [ApplicationAuthorizationsApi.Models.Response.ScopesConfigurationResponse](#applicationauthorizationsapi-models-response-scopesconfigurationresponse) in Models.

**Response example:**
```json
{
  "scopes": [
    {
      "scopeType": "string",
      "operation": "string",
      "targetType": "string",
      "translationKey": "string",
      "description": "string",
      "riskLevel": "string",
      "groupAllowed": false,
      "firstPartyOAuthOnly": false,
      "categories": "..."
    }
  ],
  "scopeTypes": [
    {
      "name": "string",
      "translationKey": "string",
      "product": "string"
    }
  ],
  "targetTypes": [
    {
      "name": "string",
      "requiredParts": "...",
      "optionalParts": "...",
      "translationKey": "string"
    }
  ],
  "targetParts": [
    {
      "name": "string",
      "type": "string",
      "constraints": "...",
      "translationKey": "string"
    }
  ],
  "products": [
    {
      "name": "string",
      "translationKey": "string"
    }
  ],
  "operations": [
    {
      "name": "string",
      "translationKey": "string"
    }
  ],
  "oidcScopes": [
    "string"
  ]
}
```

**Error handling:** `429`: Retry with exponential backoff (start at 1s). 

**Rate Limits:** perApiKeyOwner: 1000/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/oauth/v1/scopes"
```

## Models

### GetScopesResponse

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `scopes` | `Roblox_Opencloud_Scopeconfiguration_V2_Scope[]` | No |  |
| `scopeTypes` | `Roblox_Opencloud_Scopeconfiguration_V2_ScopeType[]` | No |  |
| `targetTypes` | `Roblox_Opencloud_Scopeconfiguration_V2_TargetType[]` | No |  |
| `targetParts` | `Roblox_Opencloud_Scopeconfiguration_V2_TargetPart[]` | No |  |
| `operations` | `Roblox_Opencloud_Scopeconfiguration_V2_Operation[]` | No |  |
| `products` | `Roblox_Opencloud_Scopeconfiguration_V2_Product[]` | No |  |

### Status

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `code` | `integer` | No |  |
| `message` | `string` | No |  |
| `details` | `GoogleProtobufAny[]` | No |  |

### GetFeedsResponse

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `feedItems` | `MixedContentFeedItem[]` | No |  |
| `meta` | `PaginationMeta` | No |  |

### ApplicationAuthorizationsApi.Models.Response.ScopesConfigurationResponse

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `scopes` | `ApplicationAuthorizationsApi.Models.Response.ScopeConfigurationEntry[]` | Yes |  |
| `scopeTypes` | `ApplicationAuthorizationsApi.Models.Response.ScopeTypeConfigurationEntry[]` | Yes |  |
| `targetTypes` | `ApplicationAuthorizationsApi.Models.Response.TargetTypeConfigurationEntry[]` | Yes |  |
| `targetParts` | `ApplicationAuthorizationsApi.Models.Response.TargetPartConfigurationEntry[]` | Yes |  |
| `products` | `ApplicationAuthorizationsApi.Models.Response.ProductConfigurationEntry[]` | Yes |  |
| `operations` | `ApplicationAuthorizationsApi.Models.Response.OperationConfigurationEntry[]` | Yes |  |
| `oidcScopes` | `string[]` | Yes |  |

### ApplicationAuthorizationsApi.Models.Response.ErrorResponse

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `code` | `ApplicationAuthorizationsApi.Models.Enum.ErrorCode` | Yes |  |
| `message` | `string` | No |  |
| `field` | `string` | No |  |

### ApplicationAuthorizationsApi.Models.Enum.ErrorCode

Values: `InternalError`, `NotAuthenticated`, `MissingArgument`, `DuplicateValuesArgument`, `InvalidArgument`, `InvalidRequest`, `ArgumentExceedsLimit`, `AuthorizationUnauthorizedAccess`, `AuthorizationNotFound`, `ApplicationUnauthorizedAccess`, `ApplicationNotFound`, `TargetUnauthorizedAccess`, `TargetNotFound`, `ApplicationNameTaken`, `TextInappropriate`, `InvalidScope`, `MalformedRedirectUri`, `IllegalSchemeRedirectUri`, `RedirectUriMismatch`, `ScopeMismatch`, `AccessDenied`, `SettingsChangeRequired`, `LuobuCreatorMobileBindingMissing`, `AgeCheckRequired`, `EmailVerificationRequired`, `InvalidPromptValue`, `InvalidResponseTypeValue`, `IllegalPrompt`, `InteractionRequired`, `LoginRequired`, `AccountSelectionRequired`, `ConsentRequired`, `GroupNotFound`, `Conflict`, `UnauthorizedAccess`, `ActiveApplicationLimitExceeded`, `AuthorizationLimitExceeded`, `InvalidImageFile`, `ApplicationStatusConflict`, `InvalidOrigin`, `InvalidVerificationToken`, `PublishLimitExceeded`, `ApplicationModerated`, `ReviewSubmissionRequired`

### ApplicationAuthorizationsApi.Models.Response.ScopeConfigurationEntry

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `scopeType` | `string` | Yes |  |
| `operation` | `string` | Yes |  |
| `targetType` | `string` | No |  |
| `translationKey` | `string` | No |  |
| `description` | `string` | No |  |
| `riskLevel` | `string` | No |  |
| `groupAllowed` | `boolean` | No |  |
| `firstPartyOAuthOnly` | `boolean` | No |  |
| `categories` | `string[]` | No |  |

### ApplicationAuthorizationsApi.Models.Response.ScopeTypeConfigurationEntry

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `name` | `string` | Yes |  |
| `translationKey` | `string` | No |  |
| `product` | `string` | No |  |

### ApplicationAuthorizationsApi.Models.Response.TargetTypeConfigurationEntry

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `name` | `string` | Yes |  |
| `requiredParts` | `string[]` | No |  |
| `optionalParts` | `string[]` | No |  |
| `translationKey` | `string` | No |  |

### ApplicationAuthorizationsApi.Models.Response.TargetPartConfigurationEntry

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `name` | `string` | Yes |  |
| `type` | `string` | No |  |
| `constraints` | `string[]` | No |  |
| `translationKey` | `string` | No |  |

### ApplicationAuthorizationsApi.Models.Response.ProductConfigurationEntry

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `name` | `string` | Yes |  |
| `translationKey` | `string` | No |  |

### ApplicationAuthorizationsApi.Models.Response.OperationConfigurationEntry

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `name` | `string` | Yes |  |
| `translationKey` | `string` | No |  |

### MixedContentFeedItem

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `feedType` | `string` | No |  |
| `id` | `string` | No |  |
| `title` | `string` | No |  |
| `titleKey` | `string` | No |  |
| `description` | `string` | No |  |
| `descriptionKey` | `string` | No |  |
| `order` | `integer` | No |  |
| `thumbnails` | `object` | No |  |
| `url` | `string` | No |  |
| `placeId` | `string` | No |  |
| `universeId` | `string` | No |  |
| `duration` | `string` | No |  |
| `difficulty` | `string` | No |  |
| `categories` | `string[]` | No |  |
| `badge` | `string` | No |  |
| `authorAvatarUrl` | `string` | No |  |
| `authorName` | `string` | No |  |
| `authorUserId` | `string` | No |  |
| `createdAtUtcTime` | `string` | No |  |
| `startedAtUtcTime` | `string` | No |  |
| `endedAtUtcTime` | `string` | No |  |
| `likeCount` | `integer` | No |  |
| `commentCount` | `integer` | No |  |

### PaginationMeta

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `currentPage` | `integer` | No |  |
| `lastPage` | `integer` | No |  |
| `perPage` | `integer` | No |  |
| `total` | `integer` | No |  |

### Thumbnail

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `url` | `string` | No |  |

### GoogleProtobufAny

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `@type` | `string` | Yes |  |

### Roblox_Opencloud_Scopeconfiguration_V2_Scope

The primary unit of the v2 configuration, identified by (scope_type, operation).

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `scopeType` | `string` | No |  |
| `operation` | `string` | No |  |
| `targetType` | `string` | No |  |
| `translationKey` | `string` | No | Scope-specific description translation key (replaces the legacy operation override description key). |
| `riskLevel` | `Roblox_Opencloud_Scopeconfiguration_V2_RiskLevel` | No | Risk level associated with a scope. Consumed by the front end. |
| `groupAllowed` | `boolean` | No | Whether this scope is allowed on group-owned API keys. |
| `firstPartyOauthOnly` | `boolean` | No | Whether this scope may only be granted via first-party OAuth access. When true and the scope supports OAuth2, OAuth consumers must reject the scope unless the requesting client is a first-party client. |
| `description` | `string` | No | Localized scope description for the requested locale, falling back to English. Unset when unavailable. |
| `displaySection` | `string` | No | UI section this scope is listed under in permission dialogs. Unset when the scope has none. |

### Roblox_Opencloud_Scopeconfiguration_V2_ScopeType

The configuration of a scope type. In v2 this carries only display + grouping data.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `name` | `string` | No |  |
| `translationKey` | `string` | No |  |
| `product` | `string` | No |  |

### Roblox_Opencloud_Scopeconfiguration_V2_TargetType

The configuration of a target type. Referenced by Scopes' target_type.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `name` | `string` | No |  |
| `requiredParts` | `string[]` | No |  |
| `optionalParts` | `string[]` | No |  |
| `translationKey` | `string` | No |  |

### Roblox_Opencloud_Scopeconfiguration_V2_TargetPart

The configuration of a target part. Referenced by TargetTypes.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `name` | `string` | No |  |
| `type` | `Roblox_Opencloud_Scopeconfiguration_V2_TargetPart_Types_ValueType` | No | Data type of a target part value. |
| `constraints` | `string[]` | No |  |
| `translationKey` | `string` | No |  |

### Roblox_Opencloud_Scopeconfiguration_V2_Operation

The configuration of a global operation. The generic display label only; per-scope description/risk live on Scope.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `name` | `string` | No |  |
| `translationKey` | `string` | No |  |

### Roblox_Opencloud_Scopeconfiguration_V2_Product

Information about a product.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `name` | `string` | No |  |
| `translationKey` | `string` | No |  |

### Roblox_Opencloud_Scopeconfiguration_V2_TargetPart_Types_ValueType

Data type of a target part value.

Values: `VALUE_TYPE_INVALID`, `VALUE_TYPE_INT64`, `VALUE_TYPE_STRING`

### Roblox_Opencloud_Scopeconfiguration_V2_RiskLevel

Risk level associated with a scope. Consumed by the front end.

Values: `RISK_LEVEL_INVALID`, `RISK_LEVEL_LOW`, `RISK_LEVEL_MODERATE`, `RISK_LEVEL_HIGH`