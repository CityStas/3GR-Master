---
name: "Notifications"
last_updated: 2026-12-14T17:58:11Z
type: feature
api_base_url: "https://apis.roblox.com"
endpoints: 7
legacy_endpoints: 11
auth: [api-key, oauth2, cookie]
description: "Send personalized notifications to re-engage players and keep them informed about your experience"
---

# Notifications

Send personalized notifications to re-engage players and keep them informed about your experience. Each user can receive one notification per day from a given experience. See the [Experience Notifications Guide](/docs/en-us/cloud/guides/experience-notifications.md).

Common use cases include:

- Experience notifications: [Send targeted notifications](#Cloud_CreateUserNotification) to users about in-game events, rewards, or updates
- Notification configuration: [Create](#NotificationsDeveloperConfiguration_CreateNotificationString), [list](#NotificationsDeveloperConfiguration_ExperienceNotificationsList), [retrieve](#NotificationsDeveloperConfiguration_ExperienceNotification), [update](#NotificationsDeveloperConfiguration_UpdateNotificationString), and [archive](#NotificationsDeveloperConfiguration_ArchiveNotificationString) message templates
- Notification analytics: [Review aggregated experience notification analytics](#NotificationsAggregatedAnalytics_ExperienceNotification) to measure notification performance
- Personalized messages: Customize notifications with dynamic parameters like usernames and scores
- **Launch Data Integration**: Include launch data to route users to specific locations when they join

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

Every endpoint in this feature. Endpoints marked *(legacy page)* are deprecated, have a recommended replacement, are served from a legacy domain instead of the base URL, or accept only cookie authentication. They are documented on [Notifications (legacy)](/docs/cloud/reference/features/notifications-legacy.md).

- POST /cloud/v2/users/{user_id}/notifications — Create User Notification
- POST /notifications/v1/developer-configuration/archive-notification — Archives a notification string.
- POST /notifications/v1/developer-configuration/create-notification — Creates a notification string for an experience.
- GET /notifications/v1/developer-configuration/experience-notification — Gets a notification string by ID.
- GET /notifications/v1/developer-configuration/experience-notifications-list — Lists the notification strings for an experience.
- POST /notifications/v1/developer-configuration/update-notification — Updates the name or content of a notification string.
- POST /notifications/v1/report-notification — Reports a notification and removes it from the authenticated user's notification stream.
- POST notifications.roblox.com/v2/push-notifications/deregister-all-devices — De-register all devices to disable push notifications *(legacy page)*
- POST notifications.roblox.com/v2/push-notifications/deregister-current-device — De-register current device to disable push notifications *(legacy page)*
- POST notifications.roblox.com/v2/push-notifications/deregister-current-device-ios-pushkit — De-register current device to disable pushkit notifications *(legacy page)*
- POST notifications.roblox.com/v2/push-notifications/register-android-native — Register Android Native for push notifications *(legacy page)*
- POST notifications.roblox.com/v2/push-notifications/register-ios-native — Registers IOS device for push notifications *(legacy page)*
- POST notifications.roblox.com/v2/push-notifications/register-ios-pushkit — Registers IOS device for pushkit notifications *(legacy page)*
- POST notifications.roblox.com/v2/stream-notifications/clear-unread — Clears the unread Notification stream count *(legacy page)*
- GET notifications.roblox.com/v2/stream-notifications/get-latest-game-updates — Get the latest non aggregated Game Updates sent to the logged in user *(legacy page)*
- GET notifications.roblox.com/v2/stream-notifications/get-recent — Gets the recent entries from the notification stream *(legacy page)*
- POST notifications.roblox.com/v2/stream-notifications/page — Gets a page of entries from the authenticated user's notification stream *(legacy page)*
- GET notifications.roblox.com/v2/stream-notifications/unread-count — Gets the count of unread Notification stream entries *(legacy page)*

## Endpoints

### POST /cloud/v2/users/{user_id}/notifications

Create User Notification

Sends a notification to a user.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `user.user-notification:write`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `user_id` | path | `string` | Yes | The user ID. |

**Request Body:** `application/json` — Type: `UserNotification`

See [UserNotification](#usernotification) in Models.

**Request example:**
```json
{
  "path": "string",
  "source": {
    "universe": "string"
  },
  "payload": {
    "type": "MOMENT",
    "messageId": "string",
    "parameters": "...",
    "joinExperience": {
      "launchData": "string"
    },
    "analyticsData": {
      "category": "string"
    }
  }
}
```

**Responses:**

- `200`: OK → `UserNotification`

**Response fields** (`UserNotification`)

See [UserNotification](#usernotification) in Models.

**Response example:**
```json
{
  "path": "string",
  "id": "string",
  "source": {
    "universe": "string"
  },
  "payload": {
    "type": "MOMENT",
    "messageId": "string",
    "parameters": "...",
    "joinExperience": {
      "launchData": "string"
    },
    "analyticsData": {
      "category": "string"
    }
  }
}
```

**Rate Limits:** perApiKeyOwner: 4000/second, perOauth2Authorization: 4000/second

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud/v2/users/{USER_ID}/notifications" \
  -H "Content-Type: application/json" \
  -d '{
  "path": "string",
  "source": {
    "universe": "string"
  },
  "payload": {
    "type": "MOMENT",
    "messageId": "string",
    "parameters": "...",
    "joinExperience": {
      "launchData": "string"
    },
    "analyticsData": {
      "category": "string"
    }
  }
}'
```

### POST /notifications/v1/developer-configuration/archive-notification

Archives a notification string.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `universe.notification-string:write`

**Request Body:** `application/json` — Type: `ArchiveNotificationStringRequest`

See [ArchiveNotificationStringRequest](#archivenotificationstringrequest) in Models.

**Request example:**
```json
{
  "id": "string"
}
```

**Responses:**

- `200`: OK

**Rate Limits:** perApiKeyOwner: 100/minute

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/notifications/v1/developer-configuration/archive-notification" \
  -H "Content-Type: application/json" \
  -d '{
  "id": "string"
}'
```

### POST /notifications/v1/developer-configuration/create-notification

Creates a notification string for an experience.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `universe.notification-string:write`

**Request Body:** `application/json` — Type: `CreateNotificationStringRequest`

See [CreateNotificationStringRequest](#createnotificationstringrequest) in Models.

**Request example:**
```json
{
  "name": "string",
  "content": "string",
  "universeId": 0
}
```

**Responses:**

- `200`: OK → `CreateNotificationStringResponse`

**Response fields** (`CreateNotificationStringResponse`)

See [CreateNotificationStringResponse](#createnotificationstringresponse) in Models.

**Response example:**
```json
{
  "id": "string"
}
```

**Rate Limits:** perApiKeyOwner: 100/minute

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/notifications/v1/developer-configuration/create-notification" \
  -H "Content-Type: application/json" \
  -d '{
  "name": "string",
  "content": "string",
  "universeId": 0
}'
```

### GET /notifications/v1/developer-configuration/experience-notification

Gets a notification string by ID.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `universe.notification-string:read`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `Id` | query | `string` | No | The ID of the notification string. |

**Responses:**

- `200`: OK → `ConfigureExperienceNotificationResponse`

**Response fields** (`ConfigureExperienceNotificationResponse`)

See [ConfigureExperienceNotificationResponse](#configureexperiencenotificationresponse) in Models.

**Response example:**
```json
{
  "id": "string",
  "name": "string",
  "content": "string"
}
```

**Rate Limits:** perApiKeyOwner: 1200/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/notifications/v1/developer-configuration/experience-notification"
```

### GET /notifications/v1/developer-configuration/experience-notifications-list

Lists the notification strings for an experience.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `universe.notification-string:read`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `UniverseId` | query | `integer` | No | The universe ID of the experience. |
| `Count` | query | `integer` | No | The number of notification strings to return, from 1 to 100. |
| `Cursor` | query | `string` | No | The cursor from a previous response, for fetching the next or previous page. |
| `Previous` | query | `boolean` | No | Whether to fetch the page before the cursor instead of the page after it. |
| `ReverseOrder` | query | `boolean` | No | Whether to return notification strings in reverse order. |

**Responses:**

- `200`: OK → `ConfigureExperienceNotificationsListResponse`

**Response fields** (`ConfigureExperienceNotificationsListResponse`)

See [ConfigureExperienceNotificationsListResponse](#configureexperiencenotificationslistresponse) in Models.

**Response example:**
```json
{
  "notificationStringConfigs": [
    {
      "id": "string",
      "name": "string",
      "content": "string"
    }
  ],
  "previousPageCursor": "string",
  "nextPageCursor": "string"
}
```

**Rate Limits:** perApiKeyOwner: 200/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/notifications/v1/developer-configuration/experience-notifications-list"
```

### POST /notifications/v1/developer-configuration/update-notification

Updates the name or content of a notification string.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `universe.notification-string:write`

**Request Body:** `application/json` — Type: `UpdateNotificationStringRequest`

See [UpdateNotificationStringRequest](#updatenotificationstringrequest) in Models.

**Request example:**
```json
{
  "id": "string",
  "name": "string",
  "content": "string"
}
```

**Responses:**

- `200`: OK

**Rate Limits:** perApiKeyOwner: 100/minute

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/notifications/v1/developer-configuration/update-notification" \
  -H "Content-Type: application/json" \
  -d '{
  "id": "string",
  "name": "string",
  "content": "string"
}'
```

### POST /notifications/v1/report-notification

Reports a notification and removes it from the authenticated user's notification stream.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `notification-report:write`

**Request Body:** `application/json` — Type: `ReportNotificationRequest`

See [ReportNotificationRequest](#reportnotificationrequest) in Models.

**Request example:**
```json
{
  "notificationId": "string"
}
```

**Responses:**

- `200`: OK

**Rate Limits:** perApiKeyOwner: 100/minute

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/notifications/v1/report-notification" \
  -H "Content-Type: application/json" \
  -d '{
  "notificationId": "string"
}'
```

## Models

### UserNotification

Represents a notification sent to a user.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `path` | `string` | No | The resource path of the user notification.  Format: `users/{user_id}/notifications/{user_notification_id}` |
| `id` | `string` | Output only | A unique UUID of the user notification. |
| `source` | `UserNotification_Source` | No | The source of the notification. |
| `payload` | `UserNotification_Payload` | No | The notification payload. |

### ArchiveNotificationStringRequest

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | `string` | No |  |

### CreateNotificationStringRequest

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `name` | `string` | Yes |  |
| `content` | `string` | Yes |  |
| `universeId` | `integer` | Yes |  |

### CreateNotificationStringResponse

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | `string` | No |  |

### ConfigureExperienceNotificationResponse

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | `string` | No |  |
| `name` | `string` | No |  |
| `content` | `string` | No |  |

### ConfigureExperienceNotificationsListResponse

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `notificationStringConfigs` | `ConfigureExperienceNotificationResponse[]` | No |  |
| `previousPageCursor` | `string` | No |  |
| `nextPageCursor` | `string` | No |  |

### UpdateNotificationStringRequest

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | `string` | Yes |  |
| `name` | `string` | No |  |
| `content` | `string` | No |  |

### ReportNotificationRequest

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `notificationId` | `string` | No |  |

### UserNotification_Source

The source of the notification.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `universe` | `string` | No | The universe from which the user notification is sent. |

### UserNotification_Payload

Details about the notification.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `type` | `TYPE_UNSPECIFIED \| MOMENT` | No | The type of notification.  Possible values:    \| Value \| Description \|   \| --- \| --- \|   \| TYPE_UNSPECIFIED \| The default value. This value is unused. \|   \| MOMENT \| A notification type representing a moment. \| |
| `messageId` | `string` | No | An ID that represents a customizable notification message template that you create in Creator Dashboard.  The message can contain customizable parameters that you can specify values for. For example, `Your {egg_name} just hatched` has an `egg_name` parameter. See the `parameters` field for more information. |
| `parameters` | `object` | No | A map of parameters used to render a notification message template.  For example, given a template of `Your {egg_name} just hatched.` with parameters of `[{"egg_name": {"string_value": "royal egg"}}]`, the rendered notification message is: `Your royal egg just hatched.` |
| `joinExperience` | `UserNotification_Payload_JoinExperience` | No | Call-to-action that represents joining an experience. |
| `analyticsData` | `UserNotification_Payload_AnalyticsData` | No | Data for how analytics are reported. |

### UserNotification_Payload_ParameterValue

A parameter value that a template uses to render a notification message.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `stringValue` | `string` | No | A string value. Set either `stringValue` or `int64Value`, not both. |
| `int64Value` | `integer` | No | An int64 value. Set either `stringValue` or `int64Value`, not both. |

### UserNotification_Payload_JoinExperience

A call-to-action that represents joining an experience.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `launchData` | `string` | No | Arbitrary data that is available to an experience when a user joins the experience with the notification.  This value is limited to a maximum of 200 bytes. |

### UserNotification_Payload_AnalyticsData

Data for how analytics are reported.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `category` | `string` | No | Category of the notification, used to group analytics data.  For example, "Golden egg hatched", "Bronze egg hatched", "Volcano eruptions". |