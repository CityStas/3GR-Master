---
name: "Interactions"
last_updated: 2026-12-14T17:58:11Z
type: feature
api_base_url: "https://apis.roblox.com"
endpoints: 11
legacy_endpoints: 21
auth: [api-key, oauth2, cookie]
description: "Manage your favorites, experience notifications, and assets you voted on"
---

# Interactions

Manage your favorites, experience notifications, and assets you voted on. [List experiences opted-in for notifications for a user](#get_legacy_followings_v1_users__userId__universes), [manage favorites](#catalog_get_v1_favorites_users__userId__assets__assetId__favorite) for assets and bundles, [track](#games_get_v1_games_votes) votes on experiences, and manage player feedback for experience discovery pages: [view feedback capabilities](#GetChannelInformation_GetExperienceDiscoveryPageChannelInformation), [list](#GetReviews_GetExperienceDiscoveryPageChannelReviews) or [submit](#CreateReview_CreateExperienceDiscoveryPageChannelReview) reviews, [export feedback](#ReportDownload_GetPlayerFeedbackReport), or [report a review](#ReportReview_ReportExperienceDiscoveryPageChannelReview).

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

Every endpoint in this feature. Endpoints marked *(legacy page)* are deprecated, have a recommended replacement, are served from a legacy domain instead of the base URL, or accept only cookie authentication. They are documented on [Interactions (legacy)](/docs/cloud/reference/features/interactions-legacy.md).

- GET /legacy-followings/v1/users/{userId}/universes — Gets all the followings between a user with userId and universes
- POST /legacy-followings/v1/users/{userId}/universes/{universeId} — Creates the following between a user with userId and universe with universeId
- DELETE /legacy-followings/v1/users/{userId}/universes/{universeId} — Deletes the following between a user with userId and universe with universeId
- GET /legacy-followings/v1/users/{userId}/universes/{universeId}/status — Gets the status of a following relationship between a user and a universe.
- GET /legacy-followings/v2/users/{userId}/universes — Gets all universes followed by a user.
- POST /notifications/v1/experience-notifications/unfollow — Unfollows an experience for the authenticated user.
- GET /player-generated-reviews-service/v1/channels/experience-discovery-page/assets/{assetId} — Returns channel information for PlayerGeneratedReviewsService.Models.Channels.Types.ExperienceDiscoveryPage channel.
- GET /player-generated-reviews-service/v1/channels/experience-discovery-page/assets/{assetId}/reviews — Returns reviews for PlayerGeneratedReviewsService.Models.Channels.Types.ExperienceDiscoveryPage channel.
- POST /player-generated-reviews-service/v1/channels/experience-discovery-page/assets/{assetId}/reviews — Submit review controller for PlayerGeneratedReviewsService.Models.Channels.Types.ExperienceDiscoveryPage channel.
- GET /player-generated-reviews-service/v1/channels/experience-discovery-page/assets/{assetId}/reviews/export — Returns a csv file player to creator feedback.
- POST /player-generated-reviews-service/v1/channels/experience-discovery-page/reviews/{reviewId}/report — Creates new report for specified review for PlayerGeneratedReviewsService.Models.Channels.Types.ExperienceDiscoveryPage channel.
- GET games.roblox.com/v1/games/{universeId}/favorites — Returns if a game was marked as favorite for the authenticated user *(legacy page)*
- POST games.roblox.com/v1/games/{universeId}/favorites — Favors (or unfavors) a game for the authenticated user *(legacy page)*
- GET games.roblox.com/v1/games/{universeId}/favorites/count — Get the favorites count of a specific game. *(legacy page)*
- PATCH games.roblox.com/v1/games/{universeId}/user-votes *(legacy page)*
- GET games.roblox.com/v1/games/{universeId}/votes *(legacy page, see also `GET https://games.roblox.com/v1/games/votes`)*
- GET games.roblox.com/v1/games/{universeId}/votes/user *(legacy page)*
- GET games.roblox.com/v1/games/votes *(legacy page, see also `GET https://games.roblox.com/v1/games/{universeId}/votes`)*
- POST friends.roblox.com/v1/user/following-exists — Returns whether or not the current user is following each userId in a list of userIds *(legacy page)*
- POST friends.roblox.com/v1/users/{targetUserId}/follow — Creates the following between a user and user with targetUserId *(legacy page)*
- GET friends.roblox.com/v1/users/{targetUserId}/followers — Get all users that follow user with targetUserId in page response format *(legacy page)*
- GET friends.roblox.com/v1/users/{targetUserId}/followers/count — Get the number of following a user has *(legacy page)*
- GET friends.roblox.com/v1/users/{targetUserId}/followings — Get all users that user with targetUserId is following in page response format *(legacy page)*
- GET friends.roblox.com/v1/users/{targetUserId}/followings/count — Get the number of following a user has *(legacy page)*
- POST friends.roblox.com/v1/users/{targetUserId}/unfollow — Deletes the following between a user and user with targetUserId *(legacy page)*
- GET inventory.roblox.com/v1/users/{userId}/categories/favorites — Return favorites categories for a user *(legacy page)*
- GET followings.roblox.com/v1/users/{userId}/universes — Gets all the followings between a user with userId and universes *(legacy page, use `GET https://apis.roblox.com/legacy-followings/v1/users/{userId}/universes`)*
- POST followings.roblox.com/v1/users/{userId}/universes/{universeId} — Creates the following between a user with userId and universe with universeId *(legacy page, use `POST https://apis.roblox.com/legacy-followings/v1/users/{userId}/universes/{universeId}`)*
- DELETE followings.roblox.com/v1/users/{userId}/universes/{universeId} — Deletes the following between a user with userId and universe with universeId *(legacy page, use `DELETE https://apis.roblox.com/legacy-followings/v1/users/{userId}/universes/{universeId}`)*
- GET followings.roblox.com/v1/users/{userId}/universes/{universeId}/status — Gets the status of a following relationship between a user and a universe. *(legacy page, use `GET https://apis.roblox.com/legacy-followings/v1/users/{userId}/universes/{universeId}/status`)*
- GET games.roblox.com/v2/users/{userId}/favorite/games — Gets users favorite games. *(legacy page)*
- GET followings.roblox.com/v2/users/{userId}/universes — Gets all universes followed by a user. *(legacy page, use `GET https://apis.roblox.com/legacy-followings/v2/users/{userId}/universes`)*

## Endpoints

### GET /legacy-followings/v1/users/{userId}/universes

Gets all the followings between a user with userId and universes

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `legacy-universe.following:read`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `userId` | path | `integer` | Yes |  |

**Responses:**

- `200`: A list of user to game followings. → `Roblox.Followings.Api.Models.UserFollowingUniverseResponse[]`
- `401`: 0: Authorization has been denied for this request.
- `403`: User is not authorized for this action.

**Response fields** (`Roblox.Followings.Api.Models.UserFollowingUniverseResponse[]`)

See [Roblox.Followings.Api.Models.UserFollowingUniverseResponse](#roblox-followings-api-models-userfollowinguniverseresponse) in Models.

**Error handling:** `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 500/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/legacy-followings/v1/users/{USERID}/universes"
```

### POST /legacy-followings/v1/users/{userId}/universes/{universeId}

Creates the following between a user with userId and universe with universeId

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `legacy-universe.following:write`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `userId` | path | `integer` | Yes |  |
| `universeId` | path | `integer` | Yes |  |

**Responses:**

- `200`: The created following. → `Roblox.Followings.Api.Models.UserFollowingUniverseResponse`
- `400`: The user has reached the limit of number of followed universes.
- `401`: 0: Authorization has been denied for this request.
- `403`: User is not authorized for this action.

**Response fields** (`Roblox.Followings.Api.Models.UserFollowingUniverseResponse`)

See [Roblox.Followings.Api.Models.UserFollowingUniverseResponse](#roblox-followings-api-models-userfollowinguniverseresponse) in Models.

**Response example:**
```json
{
  "universeId": 0,
  "userId": 0
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 500/minute

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/legacy-followings/v1/users/{USERID}/universes/{UNIVERSEID}"
```

### DELETE /legacy-followings/v1/users/{userId}/universes/{universeId}

Deletes the following between a user with userId and universe with universeId

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `legacy-universe.following:write`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `userId` | path | `integer` | Yes |  |
| `universeId` | path | `integer` | Yes |  |

**Responses:**

- `200`: The deleted following. → `Roblox.Followings.Api.Models.UserFollowingUniverseResponse`
- `401`: 0: Authorization has been denied for this request.
- `403`: User is not authorized for this action.

**Response fields** (`Roblox.Followings.Api.Models.UserFollowingUniverseResponse`)

See [Roblox.Followings.Api.Models.UserFollowingUniverseResponse](#roblox-followings-api-models-userfollowinguniverseresponse) in Models.

**Response example:**
```json
{
  "universeId": 0,
  "userId": 0
}
```

**Error handling:** `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 500/minute

**Example:**
```bash
curl -X DELETE -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/legacy-followings/v1/users/{USERID}/universes/{UNIVERSEID}"
```

### GET /legacy-followings/v1/users/{userId}/universes/{universeId}/status

Gets the status of a following relationship between a user and a universe.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `legacy-universe.following:read`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `userId` | path | `integer` | Yes |  |
| `universeId` | path | `integer` | Yes |  |

**Responses:**

- `200`: The status of the following relationship. → `Roblox.Followings.Api.Models.UserFollowingUniverseStatusResponse`
- `401`: 0: Authorization has been denied for this request.
- `403`: User is not authorized for this action.

**Response fields** (`Roblox.Followings.Api.Models.UserFollowingUniverseStatusResponse`)

See [Roblox.Followings.Api.Models.UserFollowingUniverseStatusResponse](#roblox-followings-api-models-userfollowinguniversestatusresponse) in Models.

**Response example:**
```json
{
  "UniverseId": 0,
  "UserId": 0,
  "CanFollow": false,
  "IsFollowing": false,
  "FollowingCountByType": 0,
  "FollowingLimitByType": 0
}
```

**Error handling:** `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 500/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/legacy-followings/v1/users/{USERID}/universes/{UNIVERSEID}/status"
```

### GET /legacy-followings/v2/users/{userId}/universes

Gets all universes followed by a user.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `legacy-universe.following:read`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `userId` | path | `integer` | Yes | The user ID. |

**Responses:**

- `200`: Data model containing map of (universe ID => follow date). → `Roblox.Followings.Api.Models.FollowsByTypeResponse`
- `401`: 0: Authorization has been denied for this request.
- `403`: User is not authorized for this action.

**Response fields** (`Roblox.Followings.Api.Models.FollowsByTypeResponse`)

See [Roblox.Followings.Api.Models.FollowsByTypeResponse](#roblox-followings-api-models-followsbytyperesponse) in Models.

**Response example:**
```json
{
  "followerType": 0,
  "followerId": 0,
  "sourceType": 0,
  "followedSources": "..."
}
```

**Error handling:** `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 500/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/legacy-followings/v2/users/{USERID}/universes"
```

### POST /notifications/v1/experience-notifications/unfollow

Unfollows an experience for the authenticated user.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `universe.following:write`

**Request Body:** `application/json` — Type: `UnfollowExperienceNotificationRequest`

See [UnfollowExperienceNotificationRequest](#unfollowexperiencenotificationrequest) in Models.

**Request example:**
```json
{
  "universeId": 0
}
```

**Responses:**

- `200`: OK

**Rate Limits:** perApiKeyOwner: 5/second

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/notifications/v1/experience-notifications/unfollow" \
  -H "Content-Type: application/json" \
  -d '{
  "universeId": 0
}'
```

### GET /player-generated-reviews-service/v1/channels/experience-discovery-page/assets/{assetId}

Returns channel information for PlayerGeneratedReviewsService.Models.Channels.Types.ExperienceDiscoveryPage channel.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `feedback:read`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `assetId` | path | `integer` | Yes |  |

**Responses:**

- `200`: OK → `GetChannelInformationResponse`

**Response fields** (`GetChannelInformationResponse`)

See [GetChannelInformationResponse](#getchannelinformationresponse) in Models.

**Response example:**
```json
{
  "channel_id": "ExperienceDiscoveryPage",
  "asset_id": 0,
  "capabilities": {
    "can_submit_review": false,
    "can_submit_category_options": false,
    "can_submit_comment": false
  },
  "categories": [
    {
      "type": "string",
      "label": "string",
      "allows_multiple_selections": false,
      "options": "..."
    }
  ],
  "comment": {
    "label": "string",
    "placeholder_text": "string",
    "minimum_length": 0,
    "maximum_length": 0
  },
  "metadata": {
    "form_title_label": "string",
    "disclaimer_label": "string",
    "submit_button_label": "string",
    "cancel_button_label": "string"
  }
}
```

**Rate Limits:** perApiKeyOwner: 2000/minute, perIpApiKeyOverride: 2000/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/player-generated-reviews-service/v1/channels/experience-discovery-page/assets/{ASSETID}"
```

### GET /player-generated-reviews-service/v1/channels/experience-discovery-page/assets/{assetId}/reviews

Returns reviews for PlayerGeneratedReviewsService.Models.Channels.Types.ExperienceDiscoveryPage channel.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `feedback:read`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `assetId` | path | `integer` | Yes |  |
| `limit` | query | `integer` | No |  |
| `cursor` | query | `string` | No |  |
| `startTime` | query | `string` | No |  |
| `endTime` | query | `string` | No |  |
| `categoryType` | query | `ReviewCategoryType` | No | Valid values: `Undefined`, `Upvote`, `Downvote`, `InExperience` |
| `hasComment` | query | `boolean` | No |  |

**Responses:**

- `200`: OK → `ExperienceReviewListResponse`
- `400`: Bad Request → `PlayerGeneratedReviewsService.ErrorResponse`
- `401`: Unauthorized
- `403`: Forbidden → `PlayerGeneratedReviewsService.ErrorResponse`
- `500`: Internal Server Error → `PlayerGeneratedReviewsService.ErrorResponse`

**Response fields** (`ExperienceReviewListResponse`)

See [ExperienceReviewListResponse](#experiencereviewlistresponse) in Models.

**Response example:**
```json
{
  "reviews": [
    {
      "id": "string",
      "asset_id": 0,
      "asset_version": 0,
      "comment": "string",
      "category_type": "string",
      "category_option_ids": "...",
      "metadata": "...",
      "created_utc": 0
    }
  ],
  "next_cursor": "string",
  "has_more": false
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 100/minute, perIpApiKeyOverride: 1000/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/player-generated-reviews-service/v1/channels/experience-discovery-page/assets/{ASSETID}/reviews"
```

### POST /player-generated-reviews-service/v1/channels/experience-discovery-page/assets/{assetId}/reviews

Submit review controller for PlayerGeneratedReviewsService.Models.Channels.Types.ExperienceDiscoveryPage channel.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `feedback:write`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `assetId` | path | `integer` | Yes |  |

**Request Body:** `application/json` — Type: `CreateReviewRequest`

See [CreateReviewRequest](#createreviewrequest) in Models.

**Request example:**
```json
{
  "comment": "string",
  "category_type": "Undefined",
  "category_option_ids": [
    "string"
  ]
}
```

**Responses:**

- `201`: Created
- `403`: Forbidden
- `429`: Too Many Requests

**Error handling:** `403`: Verify your API key has the required scopes listed above. `429`: Retry with exponential backoff (start at 1s). 

**Rate Limits:** perApiKeyOwner: 100/minute, perIpApiKeyOverride: 1000/minute

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/player-generated-reviews-service/v1/channels/experience-discovery-page/assets/{ASSETID}/reviews" \
  -H "Content-Type: application/json" \
  -d '{
  "comment": "string",
  "category_type": "Undefined",
  "category_option_ids": [
    "string"
  ]
}'
```

### GET /player-generated-reviews-service/v1/channels/experience-discovery-page/assets/{assetId}/reviews/export

Returns a csv file player to creator feedback.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `feedback:read`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `assetId` | path | `integer` | Yes |  |
| `limit` | query | `integer` | No |  |
| `cursor` | query | `string` | No |  |
| `startTime` | query | `string` | No |  |
| `endTime` | query | `string` | No |  |
| `categoryType` | query | `ReviewCategoryType` | No | Valid values: `Undefined`, `Upvote`, `Downvote`, `InExperience` |
| `hasComment` | query | `boolean` | No |  |
| `deviceType` | query | `string[]` | No |  |
| `operatingSystemType` | query | `string[]` | No |  |

**Responses:**

- `200`: OK → `string`

**Rate Limits:** perApiKeyOwner: 10/minute, perIpApiKeyOverride: 1000/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/player-generated-reviews-service/v1/channels/experience-discovery-page/assets/{ASSETID}/reviews/export"
```

### POST /player-generated-reviews-service/v1/channels/experience-discovery-page/reviews/{reviewId}/report

Creates new report for specified review for PlayerGeneratedReviewsService.Models.Channels.Types.ExperienceDiscoveryPage channel.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `feedback:write`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `reviewId` | path | `string` | Yes |  |

**Request Body:** `application/json` — Type: `CommentReportRequest`

See [CommentReportRequest](#commentreportrequest) in Models.

**Request example:**
```json
{
  "category": "string",
  "description": "string"
}
```

**Responses:**

- `201`: Created
- `400`: Bad Request → `PlayerGeneratedReviewsService.ErrorResponse`
- `401`: Unauthorized
- `403`: Forbidden → `PlayerGeneratedReviewsService.ErrorResponse`
- `404`: Not Found → `PlayerGeneratedReviewsService.ErrorResponse`
- `500`: Internal Server Error → `PlayerGeneratedReviewsService.ErrorResponse`

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. `404`: Check the ID format and the path. The resource may not exist. 

**Rate Limits:** perApiKeyOwner: 100/minute, perIpApiKeyOverride: 1000/minute

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/player-generated-reviews-service/v1/channels/experience-discovery-page/reviews/{REVIEWID}/report" \
  -H "Content-Type: application/json" \
  -d '{
  "category": "string",
  "description": "string"
}'
```

## Models

### Roblox.Followings.Api.Models.UserFollowingUniverseResponse

Model for a user following a universe controller responses

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `universeId` | `integer` | No | The id of the universe being followed |
| `userId` | `integer` | No | The id of the user that is following |

### Roblox.Followings.Api.Models.UserFollowingUniverseStatusResponse

Model for a user following a universe  state controller responses

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `UniverseId` | `integer` | No | The id of the universe. |
| `UserId` | `integer` | No | The id of the user. |
| `CanFollow` | `boolean` | No | If the user can follow the universe. |
| `IsFollowing` | `boolean` | No | If the user is currently following the universe. |
| `FollowingCountByType` | `integer` | No | The number of followings between this user and a universe. |
| `FollowingLimitByType` | `integer` | No | The limit to the number of followings between a user and a universe for a specific user. |

### Roblox.Followings.Api.Models.FollowsByTypeResponse

Data model containing collection of all followed sources of a specific type.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `followerType` | `0 \| 1` | No | Type of the follower entity. |
| `followerId` | `integer` | No | ID of the follower entity. |
| `sourceType` | `0 \| 1` | No | Type of the source entity. |
| `followedSources` | `object` | No | Followed sources: map of (source ID => follow date) |

### UnfollowExperienceNotificationRequest

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `universeId` | `integer` | No |  |

### GetChannelInformationResponse

Represents the response model for retrieving channel information for a given user and asset.
Includes details about the channel, asset, capabilities, categories, comment, and review form metadata.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `channel_id` | `ChannelId` | Yes | ID of the channel. |
| `asset_id` | `integer` | Yes |  |
| `capabilities` | `Capabilities` | Yes | Represents the user's capabilities within a channel. Details their permissions for submitting reviews, category options, and comments. |
| `categories` | `Category[]` | No |  |
| `comment` | `Comment` | No | Represents configuration for the comment input field in the review form. Includes detail likes the label, placeholder text, and character length restrictions. |
| `metadata` | `Metadata` | No | Represents metadata for the review submission form, including disclaimers and button labels. |

### ReviewCategoryType

Values: `Undefined`, `Upvote`, `Downvote`, `InExperience`

### ExperienceReviewListResponse

Response model for experience review lists

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `reviews` | `ExperienceReview[]` | Yes | List of reviews for the current page |
| `next_cursor` | `string` | Yes | The pagination cursor |
| `has_more` | `boolean` | Yes | Whether more reviews exist |

### PlayerGeneratedReviewsService.ErrorResponse

Standard error response model.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `code` | `ReviewsError` | Yes | The error code. |
| `message` | `string` | No | The error message. |
| `detail` | `string` | No | The error detail. |

### CreateReviewRequest

Represents request model for create review endpoint

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `comment` | `string` | No | Review comment text |
| `category_type` | `ReviewCategoryType` | No | Category type (upvote, downvote, 1-star, etc.) |
| `category_option_ids` | `string[]` | No | List of category option IDs |

### CommentReportRequest

Request model for reports

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `category` | `string` | Yes | The report category |
| `description` | `string` | Yes | The report description |

### ReviewsError

Values: `Invalid`, `AlreadyExists`, `InvalidParameters`, `Forbidden`, `DoesNotExist`, `PermissionsCheckUnsuccessful`, `NotFound`, `InternalError`, `Unauthorized`, `InappropriateContent`, `TooManyRequests`, `ExportLimitExceeded`

### ExperienceReview

Response model for experience review

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | `string` | Yes | ID of the review |
| `asset_id` | `integer` | Yes | The asset id the review is for |
| `asset_version` | `integer` | Yes | The asset version the review is for |
| `comment` | `string` | Yes | The text of the comment |
| `category_type` | `string` | Yes | Category type of the comment |
| `category_option_ids` | `string[]` | Yes | List of category options of the comment |
| `metadata` | `ExperienceReviewMetadata` | Yes | Metadata associated with the review |
| `created_utc` | `integer` | Yes | The time the comment was created in UTC |

### ExperienceReviewMetadata

Response model for experience review metadata

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `operating_system_type` | `string` | Yes | Operating system type of reporting user. Example: iOS/Android/Windows/OSX/... |
| `device_type` | `string` | Yes | Device type of reporting user. Example: Phone/Tablet/Computer/.. |
| `is_new_user` | `boolean` | No | Whether the reviewer is new to the experience |
| `is_paying_user` | `boolean` | No | Whether the reviewer is a paying user |

### ChannelId

ID of the channel.

Values: `Invalid`, `ExperienceDiscoveryPage`

### Capabilities

Represents the user's capabilities within a channel.
Details their permissions for submitting reviews, category options, and comments.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `can_submit_review` | `boolean` | Yes |  |
| `can_submit_category_options` | `boolean` | No |  |
| `can_submit_comment` | `boolean` | No |  |

### Category

Represents the review categories such as upvote, downvote, and star ratings.
Each category contains a list of review options with IDs and labels.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `type` | `string` | No |  |
| `label` | `string` | No |  |
| `allows_multiple_selections` | `boolean` | No |  |
| `options` | `Option[]` | Yes |  |

### Comment

Represents configuration for the comment input field in the review form.
Includes detail likes the label, placeholder text, and character length restrictions.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `label` | `string` | No |  |
| `placeholder_text` | `string` | No |  |
| `minimum_length` | `integer` | No |  |
| `maximum_length` | `integer` | No |  |

### Metadata

Represents metadata for the review submission form, including disclaimers and button labels.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `form_title_label` | `string` | No |  |
| `disclaimer_label` | `string` | No |  |
| `submit_button_label` | `string` | No |  |
| `cancel_button_label` | `string` | No |  |

### Option

Represents a review option within a category, containing an identifier and a label.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | `string` | Yes |  |
| `label` | `string` | Yes |  |