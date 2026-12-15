---
name: "Groups"
last_updated: 2026-12-14T17:58:11Z
type: feature
api_base_url: "https://apis.roblox.com"
endpoints: 28
legacy_endpoints: 50
auth: [api-key, oauth2, cookie]
description: "Manage Roblox groups including memberships, roles, and group settings"
---

# Groups

Manage Roblox groups including memberships, roles, and group settings.

Common use cases include:

- Membership management: [Accept](#Cloud_AcceptGroupJoinRequest) or [decline](#Cloud_DeclineGroupJoinRequest) join requests and [manage member roles](#Cloud_UpdateGroupMembership)
- Role configuration: [Create](#groups_post_v1_groups__groupId__rolesets_create), [update](#groups_patch_v1_groups__groupId__rolesets__rolesetId_), and [delete](#groups_delete_v1_groups__groupId__rolesets__rolesetId_) group roles with custom permissions
- Audit logging: [Review group activity](#get_legacy_groups_v1_groups__groupId__audit_log) through audit logs
- Ownership transfer: [List permissible target groups](#User_ListPermissibleGroupsForExperienceTransfer), [check group eligibility](#Transfer_GetGroupEligibility), [get the latest transfer](#Transfer_GetLatestTransferForResource), [list invalid targets](#Transfer_ListInvalidTargetsForResource), and [cancel](#Transfer_CancelTransfer) or [reject](#Transfer_RejectTransfer) a transfer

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

Every endpoint in this feature. Endpoints marked *(legacy page)* are deprecated, have a recommended replacement, are served from a legacy domain instead of the base URL, or accept only cookie authentication. They are documented on [Groups (legacy)](/docs/cloud/reference/features/groups-legacy.md).

- POST /cloud-authentication/v1/canUseApiKeys — Checks whether the current user can create and use API keys under the group.
- GET /cloud/v2/groups/{group_id} — Get Group
- GET /cloud/v2/groups/{group_id}/forum-categories — List Group Forum Categories
- GET /cloud/v2/groups/{group_id}/forum-categories/{forum_category_id}/posts — List Group Forum Posts
- GET /cloud/v2/groups/{group_id}/forum-categories/{forum_category_id}/posts/{post_id}/comments — List Group Forum Comments
- GET /cloud/v2/groups/{group_id}/join-requests — List Group Join Requests
- POST /cloud/v2/groups/{group_id}/join-requests/{join_request_id}:accept — Accept Group Join Request
- POST /cloud/v2/groups/{group_id}/join-requests/{join_request_id}:decline — Decline Group Join Request
- GET /cloud/v2/groups/{group_id}/memberships — List Group Memberships
- PATCH /cloud/v2/groups/{group_id}/memberships/{membership_id} — Update Group Membership
- POST /cloud/v2/groups/{group_id}/memberships/{membership_id}:assignRole — Assign Role Group Membership
- POST /cloud/v2/groups/{group_id}/memberships/{membership_id}:unassignRole — Unassign Role Group Membership
- GET /cloud/v2/groups/{group_id}/roles — List Group Roles
- GET /cloud/v2/groups/{group_id}/roles/{role_id} — Get Group Role
- GET /legacy-develop/v1/user/groups/canmanage — Gets a list of Groups that a user can manage.
- GET /legacy-groups/v1/groups/{groupId}/audit-log — Gets a page of the audit log of a group. The caller needs permission to view the audit log of the group. Callers get an error when the group is locked. A limit above 500 gets an error. When no action type is set, the page does not include join and leave actions. The number of entries on a page can differ from the limit.
- PATCH /legacy-groups/v1/groups/{groupId}/description — Changes the description of a group. Only the group owner or a user with permission to change the group description can call it. The new description goes through text filtering. The change is recorded in the audit log of the group. Callers get an error when the group is locked, or when policy does not allow content for the group.
- PATCH /legacy-groups/v1/groups/{groupId}/notification-preference — Updates the group's settings
- GET /legacy-groups/v1/groups/{groupId}/settings — Gets the settings of a group. Only members of the group can call it. Callers get an error when the group is locked.
- PATCH /legacy-groups/v1/groups/{groupId}/settings — Updates the group's settings
- POST /legacy-groups/v1/groups/policies — Gets group policy info used for compliance.
- GET /legacy-groups/v1/user/groups/pending — Gets groups that the authenticated user has requested to join
- POST /ownership-transfer/v1/transfers/cancel
- POST /ownership-transfer/v1/transfers/invalidTargets — Returns a list of creators that should be excluded as possible targets for a transfer for the given resource due to having been denied too recently
- POST /ownership-transfer/v1/transfers/reject
- POST /ownership-transfer/v1/transfers/resource
- GET /ownership-transfer/v1/transfers/resource/group/{groupId}/eligibility
- GET /ownership-transfer/v1/users/permissibleGroups — List of group ids that this user has granular publish for
- GET economy.roblox.com/v1/groups/{groupId}/addfunds/allowed — Checks whether the authenticated user can add funds to the specified group. *(legacy page)*
- GET economy.roblox.com/v1/groups/{groupId}/addfunds/latest — Gets the add funds rate limit for the specified group, and the date funds were last added if it is still within that limit. *(legacy page)*
- GET groups.roblox.com/v1/groups/{groupId}/announcements — Lists the published announcements of a group, newest first, one page at a time. The page size can be 10 or 25. Other page sizes return 400. The sortOrder parameter has no effect. To get specific announcements, pass up to 25 IDs in announcementIds. The response is then one page with only those announcements. IDs that do not exist, belong to another group, or are drafts are left out. The caller must have permission to view the group's announcements. A caller who is not signed in has the guest role of the group. If announcement history is not available for the group, the list is empty, but lookup by announcementIds still works. Returns 405 when announcements are not available for the group. *(legacy page)*
- PATCH groups.roblox.com/v1/groups/{groupId}/announcements/{announcementId} — Edits an announcement or a draft that the caller wrote. Only the author can edit. Other callers get 403, and so does an ID from another group. The caller must still be able to post announcements in the group. Fields that are not set do not change. An ID that does not exist returns 400. The title of a published announcement cannot change. The text filter checks new text again. A new image must be an Image asset that the caller created. Any other image fails the request with 500. This is a known issue. While moderation reviews a new image, readers still see the old image. Returns 405 when announcements are not available for the group. *(legacy page)*
- DELETE groups.roblox.com/v1/groups/{groupId}/announcements/{announcementId} — Deletes a published announcement from a group. Any caller who can post announcements in the group can delete any announcement in it, not only their own. A poll on the announcement is deleted too. Drafts cannot be deleted. An ID that does not exist or is a draft returns 400. An ID from another group returns 403. Deleting is recorded in the group's audit log. Returns 405 when announcements are not available for the group. *(legacy page)*
- POST groups.roblox.com/v1/groups/{groupId}/announcements/drafts — Creates an announcement draft in a group. Publish the draft to make it visible. The caller must be able to post announcements in the group. Each user can have one unpublished draft per group, and a limited number across all groups. Drafts cannot be deleted. To post again, edit and publish the existing draft. The text filter checks the title and the text. An optional image must be an Image asset that the caller created. Upload it with the Assets API first. Any other image fails the request with 500. This is a known issue. A draft cannot be published until moderation approves its image. Returns 405 when announcements are not available for the group. *(legacy page)*
- POST groups.roblox.com/v1/groups/{groupId}/announcements/drafts/{draftId}/publish — Publishes a draft that the caller wrote, so that callers who can view the group's announcements can see it. The caller must be able to post announcements in the group. The text filter checks the text again. A draft cannot be published until moderation approves its image. Try again after the image is approved. Other callers' drafts return 403. An ID that does not exist or is not a draft returns 400. By default, members who turned on announcement notifications get a notification. Publishing is recorded in the group's audit log. Returns 405 when announcements are not available for the group. *(legacy page)*
- GET groups.roblox.com/v1/groups/{groupId}/audit-log — Gets a page of the audit log of a group. The caller needs permission to view the audit log of the group. Callers get an error when the group is locked. A limit above 500 gets an error. When no action type is set, the page does not include join and leave actions. The number of entries on a page can differ from the limit. *(legacy page, use `GET https://apis.roblox.com/legacy-groups/v1/groups/{groupId}/audit-log`)*
- GET economy.roblox.com/v1/groups/{groupId}/currency — Gets currency for the specified group. *(legacy page)*
- PATCH groups.roblox.com/v1/groups/{groupId}/description — Changes the description of a group. Only the group owner or a user with permission to change the group description can call it. The new description goes through text filtering. The change is recorded in the audit log of the group. Callers get an error when the group is locked, or when policy does not allow content for the group. *(legacy page, use `PATCH https://apis.roblox.com/legacy-groups/v1/groups/{groupId}/description`)*
- GET groups.roblox.com/v1/groups/{groupId}/features — Gets the freeze status of each feature of a group. Also gets whether the group is locked. The caller must have permission to manage the features of the group. *(legacy page)*
- GET groups.roblox.com/v1/groups/{groupId}/payouts/latest — Gets the latest one-time payout for each requested user. *(legacy page)*
- GET groups.roblox.com/v1/groups/{groupId}/payouts/suggested — Gets suggested one-time payouts for eligible collaborators. *(legacy page)*
- GET groups.roblox.com/v1/groups/{groupId}/payouts/universes — Gets payout-visible universes for a group. *(legacy page)*
- GET economy.roblox.com/v1/groups/{groupId}/revenue/summary/{timeFrame} — Gets recent Robux revenue summary for a group. *(legacy page)*
- GET groups.roblox.com/v1/groups/{groupId}/roles — Gets the roles of a group. Each role includes its member count. Private roles are absent unless the caller asks for them and can view private roles in the group. Role descriptions are returned only when the caller can change member ranks in the group. Callers get an error when the group does not exist. A locked group still returns its roles. *(legacy page, use `GET https://apis.roblox.com/cloud/v2/groups/{group_id}/roles`)*
- DELETE groups.roblox.com/v1/groups/{groupId}/roles/{roleId}/users/{userId} — Removes one role from a member of a group. The member stays in the group and keeps their other roles. To remove a member from the group, use a different endpoint. Only the group owner or a user with permission to change member ranks can call it. Unless the caller is the owner, the role must be below the highest role of the caller in the role list. The base Member role and the Guest role cannot be removed. If the member does not have the role, the call succeeds and changes nothing. Callers get an error when the group is locked, or when another role change for the member is in progress. *(legacy page)*
- PATCH groups.roblox.com/v1/groups/{groupId}/rolesets/{rolesetId} — Updates a role in a group. Only the group owner or a user with permission to edit roles can call it. Unless the caller is the owner, the role must be below the highest role of the caller in the role list. Send all fields on every call: name and rank are required, even when they do not change. The rank is updated first, then the other fields. If the call fails, get the role again: the rank may already be updated. The Guest role cannot be updated, and the rank of the base Member role cannot change. The name goes through text filtering. Callers get an error when the group is locked. *(legacy page)*
- DELETE groups.roblox.com/v1/groups/{groupId}/rolesets/{rolesetId} — Deletes a role from a group. Only the group owner or a user with permission to delete roles can call it. Unless the caller is the owner, the role must be below the highest role of the caller in the role list. The Guest and base Member roles cannot be deleted. In older groups, the owner role cannot be deleted either. Callers get an error when the group would have too few roles left, or when the group is locked. If another role delete in the group is in progress, the role may not be deleted, and the call still succeeds. Get the roles of the group to confirm. A 504 response does not mean that the delete failed. Get the roles of the group before you retry. *(legacy page)*
- POST groups.roblox.com/v1/groups/{groupId}/rolesets/create — Creates a role in a group. Only the group owner or a user with permission to create roles can call it. The new role goes directly above the base Member role in the role list. In older groups that still have an auto-assigned role, it goes above that role. Its rank can be from 1 to 255. Some older groups keep 255 for the owner role. Role names must be unique in the group. The name goes through text filtering. Creating a role is free. Callers get an error when the group is locked, when the group has the maximum number of roles, or when another role in the group is being created or moved at the same time. *(legacy page)*
- GET groups.roblox.com/v1/groups/{groupId}/settings — Gets the settings of a group. Only members of the group can call it. Callers get an error when the group is locked. *(legacy page, use `GET https://apis.roblox.com/legacy-groups/v1/groups/{groupId}/settings`)*
- GET economy.roblox.com/v1/groups/{groupId}/snapshot-robux — Gets the robux amount at old dev-ex rate for the specified group. The response field RobuxAt35 is the amount of robux a group has at the dev ex rate of $3.50 per 1000 robux. *(legacy page)*
- GET groups.roblox.com/v1/groups/{groupId}/social-links — Gets the social links of a group. Callers who are not eligible to view social links get an error. Callers get an error where local policy does not allow external links. *(legacy page, use `GET https://apis.roblox.com/cloud/v2/groups/{group_id}`)*
- POST groups.roblox.com/v1/groups/{groupId}/social-links — Creates a social link on a group. The caller must own the group or have permission to configure the social links of the group. Callers who are not eligible to create social links get an error. A group has a maximum number of social links. The text filter checks the title. A moderated title gets an error. *(legacy page)*
- PATCH groups.roblox.com/v1/groups/{groupId}/social-links/{socialLinkId} — Updates a social link on a group. The request replaces the type, URL, and title of the link. The caller must own the group or have permission to configure the social links of the group. Callers who are not eligible to create social links get an error. The social link must belong to the group. The text filter checks the title. A moderated title gets an error. A group can have only one social link of each type. *(legacy page)*
- DELETE groups.roblox.com/v1/groups/{groupId}/social-links/{socialLinkId} — Deletes a social link from a group. The caller must own the group or have permission to configure the social links of the group. Callers who are not eligible to manage social links get an error. The social link must belong to the group. If the social link does not exist, the call succeeds and changes nothing. *(legacy page)*
- GET develop.roblox.com/v1/groups/{groupId}/universes — Gets a list of universes for the given group. *(legacy page)*
- GET economy.roblox.com/v1/groups/{groupId}/users-payout-eligibility — Gets the group payout eligibility for a group of users. *(legacy page)*
- GET thumbnails.roblox.com/v1/groups/icons — Fetches thumbnail URLs for a list of groups. Ids that do not correspond to groups will be filtered out. *(legacy page)*
- GET groups.roblox.com/v1/roles — Gets roles by their IDs. You can request up to 100 roles. The response omits IDs that are not valid or do not exist. The response omits private roles unless the caller asks for them and can view private roles in the group of the role. The response does not include role descriptions or member counts. *(legacy page)*
- GET groups.roblox.com/v1/universes/{universeId}/payouts — Gets recurring payouts for a group-owned universe. *(legacy page)*
- GET develop.roblox.com/v1/user/groups/canmanage — Gets a list of Groups that a user can manage. *(legacy page, use `GET https://apis.roblox.com/legacy-develop/v1/user/groups/canmanage`)*
- PATCH games.roblox.com/v1/vip-servers/{id}/permissions — Update friend/clan access and allowed friends list for a private server *(legacy page)*
- GET groups.roblox.com/v2/groups — Gets groups by their IDs. You can request up to 100 groups. The response omits groups that do not exist. The response includes locked groups. The response does not include member counts. *(legacy page)*
- GET groups.roblox.com/v2/groups/{entityId}/permissions/resolved — Gets the permissions that the caller has on a group, or on an entity of the group. When you omit entityType and entityId, the entity is the group. When you omit groupId, the entity type must be universes. The caller must be authenticated. *(legacy page)*
- GET groups.roblox.com/v2/groups/{groupId}/{entityType}/{entityId}/permissions/resolved — Gets the permissions that the caller has on a group, or on an entity of the group. When you omit entityType and entityId, the entity is the group. When you omit groupId, the entity type must be universes. The caller must be authenticated. *(legacy page)*
- GET groups.roblox.com/v2/groups/{groupId}/{entityType}/permissions/resolved — Gets the roles of a group and the permissions that the caller has on each role. The caller must be authenticated. The response includes the private roles that the caller can view. All roles are on one page, and the response has no page cursors. *(legacy page)*
- GET games.roblox.com/v2/groups/{groupId}/games — Gets experiences created by the specified group id. *(legacy page, use `GET https://games.roblox.com/v2/groups/{groupId}/gamesV2`)*
- GET games.roblox.com/v2/groups/{groupId}/gamesV2 — Gets experiences created by the specified group id. *(legacy page)*
- GET groups.roblox.com/v2/groups/{groupId}/invitations — List open invitations to a group *(legacy page)*
- GET groups.roblox.com/v2/groups/{groupId}/invitations/{invitationId} — Get an invitation to a group *(legacy page)*
- PATCH groups.roblox.com/v2/groups/{groupId}/invitations/{invitationId} — Accept or decline an invitation to a group (recipient) *(legacy page)*
- DELETE groups.roblox.com/v2/groups/{groupId}/invitations/{invitationId} — Revoke an invitation to a group (member manager) *(legacy page)*
- GET groups.roblox.com/v2/groups/{groupId}/permissions/resolved — Gets the permissions that the caller has on a group, or on an entity of the group. When you omit entityType and entityId, the entity is the group. When you omit groupId, the entity type must be universes. The caller must be authenticated. *(legacy page)*
- GET groups.roblox.com/v2/groups/{groupId}/roles/{roleId}/invitations — List open invitations to a group that grant a role *(legacy page)*
- GET groups.roblox.com/v2/groups/{groupId}/roles/{roleId}/permissions — Gets the permissions of a role on a group, or on an experience or forum category of the group. When you omit entityType and entityId, the entity is the group. The group owner can call it. Other callers must have permission to view role permissions, and their highest role must rank above the target role. Callers who can view and edit role permissions can also view the permissions of their own highest role. *(legacy page)*
- GET groups.roblox.com/v2/groups/{groupId}/roles/{roleId}/permissions/{entityType}/{entityId} — Gets the permissions of a role on a group, or on an experience or forum category of the group. When you omit entityType and entityId, the entity is the group. The group owner can call it. Other callers must have permission to view role permissions, and their highest role must rank above the target role. Callers who can view and edit role permissions can also view the permissions of their own highest role. *(legacy page)*
- GET economy.roblox.com/v2/groups/{groupId}/transactions — Fetches the transaction history for a group. *(legacy page)*
- GET groups.roblox.com/v2/groups/{groupId}/users/{userId}/invitation — Get the open invitation to a group for a user *(legacy page)*
- GET groups.roblox.com/v2/groups/{groupId}/users/search — Searches the members of a group by name. The caller must be authenticated. When the member list of the group is not public, the caller must be a member of the group. *(legacy page)*

## Endpoints

### POST /cloud-authentication/v1/canUseApiKeys

Checks whether the current user can create and use API keys under the group.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `group.permission:read`

**Request Body:** `application/json` — Type: `CanUseApiKeysRequest`

See [CanUseApiKeysRequest](#canuseapikeysrequest) in Models.

**Request example:**
```json
{
  "groupId": 0
}
```

**Responses:**

- `200`: OK → `CanUseApiKeysResponse`
- `default`: Error → `Status`

**Response fields** (`CanUseApiKeysResponse`)

See [CanUseApiKeysResponse](#canuseapikeysresponse) in Models.

**Response example:**
```json
{
  "canUseApiKeys": false
}
```

**Rate Limits:** perApiKeyOwner: 100/minute, perIpApiKeyOverride: 5000/minute

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud-authentication/v1/canUseApiKeys" \
  -H "Content-Type: application/json" \
  -d '{
  "groupId": 0
}'
```

### GET /cloud/v2/groups/{group_id}

Get Group

Gets the specified group.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `group_id` | path | `string` | Yes | The group ID. |

**Responses:**

- `200`: OK → `Group`

**Response fields** (`Group`)

See [Group](#group) in Models.

**Response example:**
```json
{
  "path": "string",
  "createTime": "2024-01-01T00:00:00Z",
  "updateTime": "2024-01-01T00:00:00Z",
  "id": "string",
  "displayName": "string",
  "description": "string",
  "owner": "string",
  "memberCount": 0,
  "publicEntryAllowed": false,
  "locked": false,
  "verified": false
}
```

**Rate Limits:** perApiKeyOwner: 150/minute, perOauth2Authorization: 30/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud/v2/groups/{GROUP_ID}"
```

### GET /cloud/v2/groups/{group_id}/forum-categories

List Group Forum Categories

Lists forum categories in the group. Supports filtering.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `group-forum:read`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `group_id` | path | `string` | Yes | The group ID. |
| `maxPageSize` | query | `integer` | No | The maximum number of group forum categories to return. The service might return fewer than this value. If unspecified, at most 10 group forum categories are returned. The maximum value is 10 and higher values are set to 10. |
| `pageToken` | query | `string` | No | A page token, received from a previous call, to retrieve a subsequent page.  When paginating, all other parameters provided to the subsequent call must match the call that provided the page token. |
| `filter` | query | `string` | No | This field may be set in order to filter the resources returned.  Filtering conforms to Common Expression Language (CEL). Only the boolean field `archived` and `==` operator are supported. If `archived=false`, archived categories are not returned. The default value is `false`. Example: `"filter=archived==true"` |

**Responses:**

- `200`: OK → `ListGroupForumCategoriesResponse`

**Response fields** (`ListGroupForumCategoriesResponse`)

See [ListGroupForumCategoriesResponse](#listgroupforumcategoriesresponse) in Models.

**Response example:**
```json
{
  "groupForumCategories": [
    {
      "path": "string",
      "createTime": "2024-01-01T00:00:00Z",
      "updateTime": "2024-01-01T00:00:00Z",
      "groupForumCategoryId": "string",
      "displayName": "string",
      "creator": "string",
      "archiveTime": "2024-01-01T00:00:00Z",
      "archiver": "string"
    }
  ],
  "nextPageToken": "string"
}
```

**Rate Limits:** perApiKeyOwner: 150/minute, perOauth2Authorization: 30/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud/v2/groups/{GROUP_ID}/forum-categories"
```

### GET /cloud/v2/groups/{group_id}/forum-categories/{forum_category_id}/posts

List Group Forum Posts

Lists forum posts in the group's forum category. Supports filtering.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `group-forum:read`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `group_id` | path | `string` | Yes | The group ID. |
| `forum_category_id` | path | `string` | Yes | The forum-category ID. |
| `maxPageSize` | query | `integer` | No | The maximum number of group forum posts to return. The service might return fewer than this value. If unspecified, at most 10 group forum posts are returned. The maximum value is 100 and higher values are set to 100. |
| `pageToken` | query | `string` | No | A page token, received from a previous call, to retrieve a subsequent page.  When paginating, all other parameters provided to the subsequent call must match the call that provided the page token. |
| `filter` | query | `string` | No | This field may be set in order to filter the resources returned.  Filtering conforms to Common Expression Language (CEL). Only the query `filter=pinned==true` is supported, where only pinned posts are returned. `filter=pinned==false`is not supported. |
| `view` | query | `VIEW_UNSPECIFIED \| FULL \| FULL_WITH_FIRST_COMMENT` | No | The view in which to retrieve the group forum post.  Supports FULL and FULL_WITH_FIRST_COMMENT.  Defaults to FULL.  Possible values:    \| Value \| Description \|   \| --- \| --- \|   \| VIEW_UNSPECIFIED \| The group forum post view is not specified; the default will be used. \|   \| FULL \| Includes all fields but does not dereference `first_comment`. Only the `path` field is populated. \|   \| FULL_WITH_FIRST_COMMENT \| Includes all fields and also fully populates `first_comment`. The default view. \| Valid values: `VIEW_UNSPECIFIED`, `FULL`, `FULL_WITH_FIRST_COMMENT` |

**Responses:**

- `200`: OK → `ListGroupForumPostsResponse`

**Response fields** (`ListGroupForumPostsResponse`)

See [ListGroupForumPostsResponse](#listgroupforumpostsresponse) in Models.

**Response example:**
```json
{
  "groupForumPosts": [
    {
      "path": "string",
      "createTime": "2024-01-01T00:00:00Z",
      "updateTime": "2024-01-01T00:00:00Z",
      "pinned": false,
      "locked": false,
      "groupForumPostId": "string",
      "title": "string",
      "firstComment": "...",
      "author": "string",
      "archiveTime": "2024-01-01T00:00:00Z",
      "archiver": "string",
      "commentCount": 0
    }
  ],
  "nextPageToken": "string"
}
```

**Rate Limits:** perApiKeyOwner: 150/minute, perOauth2Authorization: 30/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud/v2/groups/{GROUP_ID}/forum-categories/{FORUM_CATEGORY_ID}/posts"
```

### GET /cloud/v2/groups/{group_id}/forum-categories/{forum_category_id}/posts/{post_id}/comments

List Group Forum Comments

Lists forum comments on a group's forum post. Supports filtering.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `group-forum:read`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `group_id` | path | `string` | Yes | The group ID. |
| `forum_category_id` | path | `string` | Yes | The forum-category ID. |
| `post_id` | path | `string` | Yes | The post ID. |
| `maxPageSize` | query | `integer` | No | The maximum number of group forum comments to return. The service might return fewer than this value. If unspecified, at most 10 group forum comments are returned. The maximum value is 100 and higher values are set to 100. |
| `pageToken` | query | `string` | No | A page token, received from a previous call, to retrieve a subsequent page.  When paginating, all other parameters provided to the subsequent call must match the call that provided the page token. |
| `filter` | query | `string` | No | This field may be set in order to filter the resources returned.  Filtering conforms to Common Expression Language (CEL). Only the string field `repliesToCommentId` and the `==` operator are supported. If `repliesToCommentId` is specified, only comments that respond to the comment are returned. The default value is `''`. If `repliesToCommentId=''`, only comments responding directly to the post are returned. Example: `"filter=repliesToCommentId==01234567-89ab-cdef-0123-456789abcdef"` |

**Responses:**

- `200`: OK → `ListGroupForumCommentsResponse`

**Response fields** (`ListGroupForumCommentsResponse`)

See [ListGroupForumCommentsResponse](#listgroupforumcommentsresponse) in Models.

**Response example:**
```json
{
  "groupForumComments": [
    {
      "path": "string",
      "groupForumCommentId": "string",
      "message": "..."
    }
  ],
  "nextPageToken": "string"
}
```

**Rate Limits:** perApiKeyOwner: 150/minute, perOauth2Authorization: 30/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud/v2/groups/{GROUP_ID}/forum-categories/{FORUM_CATEGORY_ID}/posts/{POST_ID}/comments"
```

### GET /cloud/v2/groups/{group_id}/join-requests

List Group Join Requests

List join requests under a group. Supports filtering.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `group:read`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `group_id` | path | `string` | Yes | The group ID. |
| `maxPageSize` | query | `integer` | No | The maximum number of group join requests to return. The service might return fewer than this value. If unspecified, at most 10 group join requests are returned. The maximum value is 20 and higher values are set to 20. |
| `pageToken` | query | `string` | No | A page token, received from a previous call, to retrieve a subsequent page.  When paginating, all other parameters provided to the subsequent call must match the call that provided the page token. |
| `filter` | query | `string` | No | This field may be set in order to filter the resources returned.  Filtering conforms to Common Expression Language (CEL). Only the `user` field and `==` operator are supported.   Example: `"user == 'users/156'"` |

**Responses:**

- `200`: OK → `ListGroupJoinRequestsResponse`

**Response fields** (`ListGroupJoinRequestsResponse`)

See [ListGroupJoinRequestsResponse](#listgroupjoinrequestsresponse) in Models.

**Response example:**
```json
{
  "groupJoinRequests": [
    {
      "path": "string",
      "createTime": "2024-01-01T00:00:00Z",
      "user": "string"
    }
  ],
  "nextPageToken": "string"
}
```

**Rate Limits:** perApiKeyOwner: 300/minute, perOauth2Authorization: 90/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud/v2/groups/{GROUP_ID}/join-requests"
```

### POST /cloud/v2/groups/{group_id}/join-requests/{join_request_id}:accept

Accept Group Join Request

Accepts a join request.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `group:write`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `group_id` | path | `string` | Yes | The group ID. |
| `join_request_id` | path | `string` | Yes | The join-request ID. |

**Request Body:** `application/json` — Type: `AcceptGroupJoinRequestRequest`

See [AcceptGroupJoinRequestRequest](#acceptgroupjoinrequestrequest) in Models.

**Request example:**
```json
{}
```

**Responses:**

- `200`: OK

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 90/minute

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud/v2/groups/{GROUP_ID}/join-requests/{JOIN_REQUEST_ID}:accept" \
  -H "Content-Type: application/json" \
  -d '{}'
```

### POST /cloud/v2/groups/{group_id}/join-requests/{join_request_id}:decline

Decline Group Join Request

Declines a join request.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `group:write`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `group_id` | path | `string` | Yes | The group ID. |
| `join_request_id` | path | `string` | Yes | The join-request ID. |

**Request Body:** `application/json` — Type: `DeclineGroupJoinRequestRequest`

See [DeclineGroupJoinRequestRequest](#declinegroupjoinrequestrequest) in Models.

**Request example:**
```json
{}
```

**Responses:**

- `200`: OK

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 90/minute

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud/v2/groups/{GROUP_ID}/join-requests/{JOIN_REQUEST_ID}:decline" \
  -H "Content-Type: application/json" \
  -d '{}'
```

### GET /cloud/v2/groups/{group_id}/memberships

List Group Memberships

List group members in a group. Supports filtering.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `group_id` | path | `string` | Yes | The group ID. |
| `maxPageSize` | query | `integer` | No | The maximum number of group memberships to return. The service might return fewer than this value. If unspecified, at most 10 group memberships are returned. The maximum value is 100 and higher values are set to 100. |
| `pageToken` | query | `string` | No | A page token, received from a previous call, to retrieve a subsequent page.  When paginating, all other parameters provided to the subsequent call must match the call that provided the page token. |
| `filter` | query | `string` | No | This field may be set in order to filter the resources returned.  See the [filtering](/docs/en-us/cloud/reference/patterns.md#list-group-memberships) documentation for more information. |

**Responses:**

- `200`: OK → `ListGroupMembershipsResponse`

**Response fields** (`ListGroupMembershipsResponse`)

See [ListGroupMembershipsResponse](#listgroupmembershipsresponse) in Models.

**Response example:**
```json
{
  "groupMemberships": [
    {
      "path": "string",
      "createTime": "2024-01-01T00:00:00Z",
      "updateTime": "2024-01-01T00:00:00Z",
      "user": "string",
      "role": "string",
      "roles": "..."
    }
  ],
  "nextPageToken": "string"
}
```

**Rate Limits:** perApiKeyOwner: 300/minute, perOauth2Authorization: 90/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud/v2/groups/{GROUP_ID}/memberships"
```

### PATCH /cloud/v2/groups/{group_id}/memberships/{membership_id}

Update Group Membership

**Deprecated.** Use AssignGroupRole and UnassignGroupRole instead.
Updates the group membership for a particular group member. This action
requires the requester to be able to assign or remove roles below their
highest role. The requester cannot change their own roles.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `group:write`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `group_id` | path | `string` | Yes | The group ID. |
| `membership_id` | path | `string` | Yes | The membership ID. |

**Request Body:** `application/json` — Type: `GroupMembership`

See [GroupMembership](#groupmembership) in Models.

**Request example:**
```json
{
  "path": "string",
  "role": "string"
}
```

**Responses:**

- `200`: OK → `GroupMembership`

**Response fields** (`GroupMembership`)

See [GroupMembership](#groupmembership) in Models.

**Response example:**
```json
{
  "path": "string",
  "createTime": "2024-01-01T00:00:00Z",
  "updateTime": "2024-01-01T00:00:00Z",
  "user": "string",
  "role": "string",
  "roles": [
    "string"
  ]
}
```

**Rate Limits:** perApiKeyOwner: 300/minute, perOauth2Authorization: 90/minute

**Example:**
```bash
curl -X PATCH -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud/v2/groups/{GROUP_ID}/memberships/{MEMBERSHIP_ID}" \
  -H "Content-Type: application/json" \
  -d '{
  "path": "string",
  "role": "string"
}'
```

### POST /cloud/v2/groups/{group_id}/memberships/{membership_id}:assignRole

Assign Role Group Membership

Assigns a specific role to a user within a group. If the user already
holds the specified role, no action is taken.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `group:write`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `group_id` | path | `string` | Yes | The group ID. |
| `membership_id` | path | `string` | Yes | The membership ID. |

**Request Body:** `application/json` — Type: `AssignRoleGroupMembershipRequest`

See [AssignRoleGroupMembershipRequest](#assignrolegroupmembershiprequest) in Models.

**Request example:**
```json
{
  "role": "string"
}
```

**Responses:**

- `200`: OK → `GroupMembership`

**Response fields** (`GroupMembership`)

See [GroupMembership](#groupmembership) in Models.

**Response example:**
```json
{
  "path": "string",
  "createTime": "2024-01-01T00:00:00Z",
  "updateTime": "2024-01-01T00:00:00Z",
  "user": "string",
  "role": "string",
  "roles": [
    "string"
  ]
}
```

**Rate Limits:** perApiKeyOwner: 300/minute, perOauth2Authorization: 90/minute, perIp: 1000/minute

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud/v2/groups/{GROUP_ID}/memberships/{MEMBERSHIP_ID}:assignRole" \
  -H "Content-Type: application/json" \
  -d '{
  "role": "string"
}'
```

### POST /cloud/v2/groups/{group_id}/memberships/{membership_id}:unassignRole

Unassign Role Group Membership

Unassigns a specific role from a user within a group. If the user does
not hold the specified role, no action is taken.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `group:write`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `group_id` | path | `string` | Yes | The group ID. |
| `membership_id` | path | `string` | Yes | The membership ID. |

**Request Body:** `application/json` — Type: `UnassignRoleGroupMembershipRequest`

See [UnassignRoleGroupMembershipRequest](#unassignrolegroupmembershiprequest) in Models.

**Request example:**
```json
{
  "role": "string"
}
```

**Responses:**

- `200`: OK → `GroupMembership`

**Response fields** (`GroupMembership`)

See [GroupMembership](#groupmembership) in Models.

**Response example:**
```json
{
  "path": "string",
  "createTime": "2024-01-01T00:00:00Z",
  "updateTime": "2024-01-01T00:00:00Z",
  "user": "string",
  "role": "string",
  "roles": [
    "string"
  ]
}
```

**Rate Limits:** perApiKeyOwner: 300/minute, perOauth2Authorization: 90/minute, perIp: 1000/minute

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud/v2/groups/{GROUP_ID}/memberships/{MEMBERSHIP_ID}:unassignRole" \
  -H "Content-Type: application/json" \
  -d '{
  "role": "string"
}'
```

### GET /cloud/v2/groups/{group_id}/roles

List Group Roles

List roles in a group.

Roles can be public or private. The response includes private roles and
their fields only when the acting user is permitted to view them. The
endpoint does not provide a public-roles-only view.

The permissions field for roles is viewable based on the requester's access
and scopes.

Permissions for the guest role are always visible - a scope is not needed.

If the requester is a member of the group and has the `group:read` scope,
permissions in their role are visible.

If the requester is the owner of the group and has the `group:read` scope,
permissions in all roles are visible.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `group:read`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `group_id` | path | `string` | Yes | The group ID. |
| `maxPageSize` | query | `integer` | No | The maximum number of group roles to return. The service might return fewer than this value. If unspecified, at most 10 group roles are returned. The maximum value is 20 and higher values are set to 20. |
| `pageToken` | query | `string` | No | A page token, received from a previous call, to retrieve a subsequent page.  When paginating, all other parameters provided to the subsequent call must match the call that provided the page token. |

**Responses:**

- `200`: OK → `ListGroupRolesResponse`

**Response fields** (`ListGroupRolesResponse`)

See [ListGroupRolesResponse](#listgrouprolesresponse) in Models.

**Response example:**
```json
{
  "groupRoles": [
    {
      "path": "string",
      "createTime": "2024-01-01T00:00:00Z",
      "updateTime": "2024-01-01T00:00:00Z",
      "id": "string",
      "displayName": "string",
      "description": "string",
      "rank": 0,
      "memberCount": 0,
      "permissions": "..."
    }
  ],
  "nextPageToken": "string"
}
```

**Rate Limits:** perApiKeyOwner: 300/minute, perOauth2Authorization: 90/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud/v2/groups/{GROUP_ID}/roles"
```

### GET /cloud/v2/groups/{group_id}/roles/{role_id}

Get Group Role

Get the group role

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `group:read`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `group_id` | path | `string` | Yes | The group ID. |
| `role_id` | path | `string` | Yes | The role ID. |

**Responses:**

- `200`: OK → `GroupRole`

**Response fields** (`GroupRole`)

See [GroupRole](#grouprole) in Models.

**Response example:**
```json
{
  "path": "string",
  "createTime": "2024-01-01T00:00:00Z",
  "updateTime": "2024-01-01T00:00:00Z",
  "id": "string",
  "displayName": "string",
  "description": "string",
  "rank": 0,
  "memberCount": 0,
  "permissions": {
    "viewWallPosts": false,
    "createWallPosts": false,
    "deleteWallPosts": false,
    "viewGroupShout": false,
    "createGroupShout": false,
    "changeRank": false,
    "acceptRequests": false,
    "exileMembers": false,
    "manageRelationships": false,
    "viewAuditLog": false,
    "spendGroupFunds": false,
    "advertiseGroup": false,
    "createAvatarItems": false,
    "manageAvatarItems": false,
    "manageGroupUniverses": false,
    "viewUniverseAnalytics": false,
    "createApiKeys": false,
    "manageApiKeys": false,
    "banMembers": false,
    "viewForums": false,
    "manageCategories": false,
    "createPosts": false,
    "lockPosts": false,
    "pinPosts": false,
    "removePosts": false,
    "createComments": false,
    "removeComments": false,
    "manageBlockedWords": false,
    "viewBlockedWords": false,
    "bypassSlowMode": false
  }
}
```

**Rate Limits:** perApiKeyOwner: 300/minute, perOauth2Authorization: 90/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud/v2/groups/{GROUP_ID}/roles/{ROLE_ID}"
```

### GET /legacy-develop/v1/user/groups/canmanage

Gets a list of Groups that a user can manage.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `legacy-group:manage`

**Responses:**

- `200`: OK → `Roblox.Web.WebAPI.Models.ApiArrayResponse_Roblox.Api.Develop.Models.GroupModel_`
- `401`: 0: Authorization has been denied for this request.

**Response fields** (`Roblox.Web.WebAPI.Models.ApiArrayResponse_Roblox.Api.Develop.Models.GroupModel_`)

See [Roblox.Web.WebAPI.Models.ApiArrayResponse_Roblox.Api.Develop.Models.GroupModel_](#roblox-web-webapi-models-apiarrayresponse-roblox-api-develop-models-groupmodel-) in Models.

**Response example:**
```json
{
  "data": [
    {
      "id": 0,
      "name": "string"
    }
  ]
}
```

**Error handling:** `401`: Check that your API key/token is valid and not expired. 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 500/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/legacy-develop/v1/user/groups/canmanage"
```

### POST /legacy-groups/v1/groups/policies

Gets group policy info used for compliance.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `legacy-group:manage`

**Request Body:** `application/json` — Type: `Roblox.Groups.Api.GroupPolicyRequest`

See [Roblox.Groups.Api.GroupPolicyRequest](#roblox-groups-api-grouppolicyrequest) in Models.

**Request example:**
```json
{
  "groupIds": [
    0
  ]
}
```

**Responses:**

- `200`: OK → `Roblox.Groups.Api.GroupPoliciesResponse`
- `400`: 1: Too many ids in request. 2: Ids could not be parsed from request.
- `401`: 0: Authorization has been denied for this request.
- `403`: 0: Token Validation Failed

**Response fields** (`Roblox.Groups.Api.GroupPoliciesResponse`)

See [Roblox.Groups.Api.GroupPoliciesResponse](#roblox-groups-api-grouppoliciesresponse) in Models.

**Response example:**
```json
{
  "groups": [
    {
      "canViewGroup": false,
      "groupId": 0
    }
  ]
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 500/minute

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/legacy-groups/v1/groups/policies" \
  -H "Content-Type: application/json" \
  -d '{
  "groupIds": [
    0
  ]
}'
```

### GET /legacy-groups/v1/groups/{groupId}/audit-log

Gets a page of the audit log of a group. The caller needs permission to view the audit log of the group.
Callers get an error when the group is locked. A limit above 500 gets an error.
When no action type is set, the page does not include join and leave actions.
The number of entries on a page can differ from the limit.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `legacy-group:manage`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `groupId` | path | `integer` | Yes | The ID of the group. |
| `actionType` | query | `string enum (80 values)` | No | The type of action to get. When it is not set, the page includes all action types except join and leave. Valid values: `DeletePost`, `RemoveMember`, `AcceptJoinRequest`, `DeclineJoinRequest`, `PostStatus`, `ChangeRank`, `BuyAd`, `SendAllyRequest`, `CreateEnemy`, `AcceptAllyRequest`, `DeclineAllyRequest`, `DeleteAlly`, `DeleteEnemy`, `AddGroupPlace`, `RemoveGroupPlace`, `CreateItems`, `ConfigureItems`, `SpendGroupFunds`, `ChangeOwner`, `Delete`, `AdjustCurrencyAmounts`, `Abandon`, `Claim`, `Rename`, `ChangeDescription`, `InviteToClan`, `KickFromClan`, `CancelClanInvite`, `BuyClan`, `CreateGroupAsset`, `UpdateGroupAsset`, `ConfigureGroupAsset`, `RevertGroupAsset`, `CreateGroupDeveloperProduct`, `ConfigureGroupGame`, `CreateGroupDeveloperSubscriptionProduct`, `Lock`, `Unlock`, `CreateGamePass`, `CreateBadge`, `ConfigureBadge`, `SavePlace`, `PublishPlace`, `UpdateRolesetRank`, `UpdateRolesetData`, `UpdateRoleSetPosition`, `BanMember`, `UnbanMember`, `CreateForumCategory`, `UpdateForumCategory`, `ArchiveForumCategory`, `DeleteForumCategory`, `DeleteForumPost`, `DeleteForumComment`, `PinForumPost`, `UnpinForumPost`, `LockForumPost`, `UnlockForumPost`, `CreateRoleset`, `DeleteRoleset`, `CreateCommerceProduct`, `SetCommerceProductActive`, `ArchiveCommerceProduct`, `AcceptCommerceProductBundlingFee`, `SetCommerceProductInactive`, `ConnectMerchant`, `DisconnectMerchant`, `JoinGroup`, `LeaveGroup`, `UpdateGroupIcon`, `UpdateGroupCoverPhoto`, `AssignRole`, `UnassignRole`, `PublishAnnouncement`, `DeleteAnnouncement`, `UpdateRoleSetPermissions`, `UpdateGroupSecuritySettings`, `GrantEnterpriseTier`, `RevokeEnterpriseTier`, `DeactivateGroup` |
| `userId` | query | `integer` | No | The ID of a user. When it is set, the page includes only actions that this user did. |
| `limit` | query | `10 \| 25 \| 50 \| 100` | No | The number of results per request. Valid values: `10`, `25`, `50`, `100` |
| `cursor` | query | `string` | No | The paging cursor for the previous or next page. |
| `sortOrder` | query | `Asc \| Desc` | No | The order the results are sorted in. Valid values: `Asc`, `Desc` |

**Responses:**

- `200`: OK → `Roblox.Groups.Api.GroupAuditLogPageResponse_Roblox.Groups.Api.Models.Response.GroupAuditLogResponseItem_`
- `400`: 1: Group is invalid or does not exist. 8: Invalid or missing pagination parameters
- `401`: 0: Authorization has been denied for this request.
- `403`: 23: Insufficient permissions to complete the request.

**Response fields** (`Roblox.Groups.Api.GroupAuditLogPageResponse_Roblox.Groups.Api.Models.Response.GroupAuditLogResponseItem_`)

See [Roblox.Groups.Api.GroupAuditLogPageResponse_Roblox.Groups.Api.Models.Response.GroupAuditLogResponseItem_](#roblox-groups-api-groupauditlogpageresponse-roblox-groups-api-models-response-groupauditlogresponseitem-) in Models.

**Response example:**
```json
{
  "previousPageCursor": "string",
  "nextPageCursor": "string",
  "data": [
    {
      "actor": "...",
      "actionType": "string",
      "description": "...",
      "created": "2024-01-01T00:00:00Z"
    }
  ]
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 500/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/legacy-groups/v1/groups/{GROUPID}/audit-log"
```

### PATCH /legacy-groups/v1/groups/{groupId}/description

Changes the description of a group. Only the group owner or a user with permission to change the group description can call it.
The new description goes through text filtering. The change is recorded in the audit log of the group.
Callers get an error when the group is locked, or when policy does not allow content for the group.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `legacy-group:manage`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `groupId` | path | `integer` | Yes | The ID of the group. |

**Request Body:** `application/json` — Type: `Roblox.Groups.Api.UpdateGroupDescriptionRequest`

See [Roblox.Groups.Api.UpdateGroupDescriptionRequest](#roblox-groups-api-updategroupdescriptionrequest) in Models.

**Request example:**
```json
{
  "description": "string"
}
```

**Responses:**

- `200`: OK → `Roblox.Groups.Api.GroupDescriptionResponse`
- `400`: 1: Group is invalid or does not exist. 29: Your group description was empty. 32: Description was filtered.
- `401`: 0: Authorization has been denied for this request.
- `403`: 0: Token Validation Failed 18: The description is too long. 23: Insufficient permissions to complete the request.

**Response fields** (`Roblox.Groups.Api.GroupDescriptionResponse`)

See [Roblox.Groups.Api.GroupDescriptionResponse](#roblox-groups-api-groupdescriptionresponse) in Models.

**Response example:**
```json
{
  "newDescription": "string"
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 500/minute

**Example:**
```bash
curl -X PATCH -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/legacy-groups/v1/groups/{GROUPID}/description" \
  -H "Content-Type: application/json" \
  -d '{
  "description": "string"
}'
```

### PATCH /legacy-groups/v1/groups/{groupId}/notification-preference

Updates the group's settings

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `legacy-user:manage`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `groupId` | path | `integer` | Yes | The id of the group the user is in. |

**Request Body:** `application/json` — Type: `Roblox.Groups.Api.UpdateGroupNotificationPreferenceRequest`

See [Roblox.Groups.Api.UpdateGroupNotificationPreferenceRequest](#roblox-groups-api-updategroupnotificationpreferencerequest) in Models.

**Request example:**
```json
{
  "notificationsEnabled": false,
  "type": 0
}
```

**Responses:**

- `200`: OK → `0 \| 1 \| 2 \| 3`
- `400`: 1: Group is invalid or does not exist.
- `401`: 0: Authorization has been denied for this request.
- `403`: 0: Token Validation Failed

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 500/minute

**Example:**
```bash
curl -X PATCH -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/legacy-groups/v1/groups/{GROUPID}/notification-preference" \
  -H "Content-Type: application/json" \
  -d '{
  "notificationsEnabled": false,
  "type": 0
}'
```

### GET /legacy-groups/v1/groups/{groupId}/settings

Gets the settings of a group. Only members of the group can call it. Callers get an error when the group is locked.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `legacy-group:manage`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `groupId` | path | `integer` | Yes | The ID of the group. |

**Responses:**

- `200`: OK → `Roblox.Groups.Api.GroupSettingsResponse`
- `400`: 1: Group is invalid or does not exist.
- `401`: 0: Authorization has been denied for this request.
- `403`: 23: Insufficient permissions to complete the request.

**Response fields** (`Roblox.Groups.Api.GroupSettingsResponse`)

See [Roblox.Groups.Api.GroupSettingsResponse](#roblox-groups-api-groupsettingsresponse) in Models.

**Response example:**
```json
{
  "isApprovalRequired": false,
  "isBuildersClubRequired": false,
  "areEnemiesAllowed": false,
  "areGroupFundsVisible": false,
  "areGroupGamesVisible": false,
  "isGroupNameChangeEnabled": false,
  "verificationLevel": "None",
  "accountTenureRequirement": "None",
  "slowmode": 0,
  "isMemberListVisibleToPublic": false,
  "isAutoAssignRoleDisabled": false,
  "hasLegacyAutoAssignRole": false,
  "communityTier": {
    "groupId": 0,
    "currentTier": 0,
    "previousTier": 0,
    "tierUpdatedTime": "2024-01-01T00:00:00Z",
    "lastEvaluatedTime": "2024-01-01T00:00:00Z",
    "requirements": [
      "..."
    ],
    "capabilities": {
      "isEligibleForUnrestrictedMessages": false
    }
  }
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 500/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/legacy-groups/v1/groups/{GROUPID}/settings"
```

### PATCH /legacy-groups/v1/groups/{groupId}/settings

Updates the group's settings

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `legacy-group:manage`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `groupId` | path | `integer` | Yes | The id of the group the user is in. |

**Request Body:** `application/json` — Type: `Roblox.Groups.Api.UpdateGroupSettingsRequest`

See [Roblox.Groups.Api.UpdateGroupSettingsRequest](#roblox-groups-api-updategroupsettingsrequest) in Models.

**Request example:**
```json
{
  "isApprovalRequired": false,
  "areEnemiesAllowed": false,
  "areGroupFundsVisible": false,
  "areGroupGamesVisible": false,
  "verificationLevel": 0,
  "accountTenureRequirement": 0,
  "slowmode": 0,
  "isMemberListVisibleToPublic": false
}
```

**Responses:**

- `200`: OK → `Roblox.Web.WebAPI.ApiEmptyResponseModel`
- `400`: 1: Group is invalid or does not exist.
- `401`: 0: Authorization has been denied for this request.
- `403`: 0: Token Validation Failed 23: Insufficient permissions to complete the request.
- `503`: 31: Service is currently unavailable.

**Response fields** (`Roblox.Web.WebAPI.ApiEmptyResponseModel`)

See [Roblox.Web.WebAPI.ApiEmptyResponseModel](#roblox-web-webapi-apiemptyresponsemodel) in Models.

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 500/minute

**Example:**
```bash
curl -X PATCH -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/legacy-groups/v1/groups/{GROUPID}/settings" \
  -H "Content-Type: application/json" \
  -d '{
  "isApprovalRequired": false,
  "areEnemiesAllowed": false,
  "areGroupFundsVisible": false,
  "areGroupGamesVisible": false,
  "verificationLevel": 0,
  "accountTenureRequirement": 0,
  "slowmode": 0,
  "isMemberListVisibleToPublic": false
}'
```

### GET /legacy-groups/v1/user/groups/pending

Gets groups that the authenticated user has requested to join

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `legacy-group:manage`

**Responses:**

- `200`: OK → `Roblox.Web.WebAPI.Models.ApiArrayResponse_Roblox.Groups.Api.GroupDetailResponse_`
- `401`: 0: Authorization has been denied for this request.

**Response fields** (`Roblox.Web.WebAPI.Models.ApiArrayResponse_Roblox.Groups.Api.GroupDetailResponse_`)

See [Roblox.Web.WebAPI.Models.ApiArrayResponse_Roblox.Groups.Api.GroupDetailResponse_](#roblox-web-webapi-models-apiarrayresponse-roblox-groups-api-groupdetailresponse-) in Models.

**Response example:**
```json
{
  "data": [
    {
      "id": 0,
      "name": "string",
      "description": "string",
      "owner": "...",
      "shout": "...",
      "memberCount": 0,
      "isBuildersClubOnly": false,
      "publicEntryAllowed": false,
      "isLocked": false,
      "isDeactivated": false,
      "hasVerifiedBadge": false,
      "hasSocialModules": false,
      "communityTier": "..."
    }
  ]
}
```

**Error handling:** `401`: Check that your API key/token is valid and not expired. 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 500/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/legacy-groups/v1/user/groups/pending"
```

### POST /ownership-transfer/v1/transfers/cancel

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `ownership-transfer:write`

**Request Body:** `application/json` — Type: `CancelTransferRequest`

See [CancelTransferRequest](#canceltransferrequest) in Models.

**Request example:**
```json
{
  "resource": {
    "resourceType": "Group",
    "resourceId": 0
  }
}
```

**Responses:**

- `200`: OK → `boolean`
- `400`: Bad Request → `OwnershipTransferApi.ErrorResponse`
- `401`: Unauthorized → `OwnershipTransferApi.ErrorResponse`
- `403`: Forbidden → `OwnershipTransferApi.ErrorResponse`
- `500`: Internal Server Error → `OwnershipTransferApi.ErrorResponse`

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 10/minute, perIpApiKeyOverride: 100/minute

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/ownership-transfer/v1/transfers/cancel" \
  -H "Content-Type: application/json" \
  -d '{
  "resource": {
    "resourceType": "Group",
    "resourceId": 0
  }
}'
```

### POST /ownership-transfer/v1/transfers/invalidTargets

Returns a list of creators that should be excluded as possible targets for a transfer for the given resource
due to having been denied too recently

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `ownership-transfer:read`

**Request Body:** `application/json` — Type: `ListInvalidTargetsRequest`

See [ListInvalidTargetsRequest](#listinvalidtargetsrequest) in Models.

**Request example:**
```json
{
  "resource": {
    "resourceType": "Group",
    "resourceId": 0
  }
}
```

**Responses:**

- `200`: OK → `ListInvalidTargetsResponse`
- `400`: Bad Request → `OwnershipTransferApi.ErrorResponse`
- `401`: Unauthorized → `OwnershipTransferApi.ErrorResponse`
- `403`: Forbidden → `OwnershipTransferApi.ErrorResponse`
- `500`: Internal Server Error → `OwnershipTransferApi.ErrorResponse`

**Response fields** (`ListInvalidTargetsResponse`)

See [ListInvalidTargetsResponse](#listinvalidtargetsresponse) in Models.

**Response example:**
```json
{
  "invalidTargets": [
    {
      "creatorType": "User",
      "creatorId": 0
    }
  ]
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 10/minute, perIpApiKeyOverride: 100/minute

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/ownership-transfer/v1/transfers/invalidTargets" \
  -H "Content-Type: application/json" \
  -d '{
  "resource": {
    "resourceType": "Group",
    "resourceId": 0
  }
}'
```

### POST /ownership-transfer/v1/transfers/reject

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `ownership-transfer:write`

**Request Body:** `application/json` — Type: `RejectTransferRequest`

See [RejectTransferRequest](#rejecttransferrequest) in Models.

**Request example:**
```json
{
  "resource": {
    "resourceType": "Group",
    "resourceId": 0
  }
}
```

**Responses:**

- `200`: OK → `boolean`
- `400`: Bad Request → `OwnershipTransferApi.ErrorResponse`
- `401`: Unauthorized → `OwnershipTransferApi.ErrorResponse`
- `403`: Forbidden → `OwnershipTransferApi.ErrorResponse`
- `500`: Internal Server Error → `OwnershipTransferApi.ErrorResponse`

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 10/minute, perIpApiKeyOverride: 100/minute

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/ownership-transfer/v1/transfers/reject" \
  -H "Content-Type: application/json" \
  -d '{
  "resource": {
    "resourceType": "Group",
    "resourceId": 0
  }
}'
```

### POST /ownership-transfer/v1/transfers/resource

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `ownership-transfer:read`

**Request Body:** `application/json` — Type: `GetLatestTransferRequest`

See [GetLatestTransferRequest](#getlatesttransferrequest) in Models.

**Request example:**
```json
{
  "resource": {
    "resourceType": "Group",
    "resourceId": 0
  }
}
```

**Responses:**

- `200`: OK → `Hold`
- `400`: Bad Request → `OwnershipTransferApi.ErrorResponse`
- `401`: Unauthorized → `OwnershipTransferApi.ErrorResponse`
- `403`: Forbidden → `OwnershipTransferApi.ErrorResponse`
- `500`: Internal Server Error → `OwnershipTransferApi.ErrorResponse`

**Response fields** (`Hold`)

See [Hold](#hold) in Models.

**Response example:**
```json
{
  "holdId": 0,
  "currentCreator": {
    "creatorType": "User",
    "creatorId": 0
  },
  "targetCreator": {
    "creatorType": "User",
    "creatorId": 0
  },
  "resource": {
    "resourceType": "Group",
    "resourceId": 0
  },
  "holdState": "Pending",
  "expirationAcknowledged": false,
  "createdUtcTime": "2024-01-01T00:00:00Z",
  "updatedUtcTime": "2024-01-01T00:00:00Z"
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 10/minute, perIpApiKeyOverride: 100/minute

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/ownership-transfer/v1/transfers/resource" \
  -H "Content-Type: application/json" \
  -d '{
  "resource": {
    "resourceType": "Group",
    "resourceId": 0
  }
}'
```

### GET /ownership-transfer/v1/transfers/resource/group/{groupId}/eligibility

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `ownership-transfer:read`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `groupId` | path | `integer` | Yes |  |

**Responses:**

- `200`: OK → `object`
- `400`: Bad Request → `OwnershipTransferApi.ErrorResponse`
- `401`: Unauthorized → `OwnershipTransferApi.ErrorResponse`
- `403`: Forbidden → `OwnershipTransferApi.ErrorResponse`
- `500`: Internal Server Error → `OwnershipTransferApi.ErrorResponse`

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 100/minute, perIpApiKeyOverride: 100/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/ownership-transfer/v1/transfers/resource/group/{GROUPID}/eligibility"
```

### GET /ownership-transfer/v1/users/permissibleGroups

List of group ids that this user has granular publish for

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `ownership-transfer:read`

**Responses:**

- `200`: OK → `integer[]`
- `400`: Bad Request → `OwnershipTransferApi.ErrorResponse`
- `401`: Unauthorized → `OwnershipTransferApi.ErrorResponse`
- `403`: Forbidden → `OwnershipTransferApi.ErrorResponse`
- `500`: Internal Server Error → `OwnershipTransferApi.ErrorResponse`

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 120/minute, perIpApiKeyOverride: 120/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/ownership-transfer/v1/users/permissibleGroups"
```

## Models

### CanUseApiKeysRequest

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `groupId` | `integer` | No | Owner group of the potential API keys. |

### CanUseApiKeysResponse

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `canUseApiKeys` | `boolean` | No | Whether the current user can create and use API keys under the group. |

### Status

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `code` | `integer` | No |  |
| `message` | `string` | No |  |
| `details` | `GoogleProtobufAny[]` | No |  |

### Group

A mini-community within Roblox for communication, discussions, and more.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `path` | `string` | No | The resource path of the group.  Format: `groups/{group_id}` |
| `createTime` | `string` | Output only | The timestamp when the group was created. |
| `updateTime` | `string` | Output only | The timestamp when the group was last updated. |
| `id` | `string` | Output only | A unique ID that identifies the group. |
| `displayName` | `string` | No | The name of the group.  Must be non-empty. Has a maximum limit of 50 characters. |
| `description` | `string` | No | The description of the group.  Has a maximum limit of 1000 characters. |
| `owner` | `string` | Output only | The resource path of the owner.  If the group is abandoned and has no owner, this field is not returned. |
| `memberCount` | `integer` | Output only | The total number of members within a group. |
| `publicEntryAllowed` | `boolean` | No | Whether the group allows public entry. |
| `locked` | `boolean` | Output only | Whether the group is locked.  A locked group is a group that has been moderated/banned by Roblox. |
| `verified` | `boolean` | Output only | Whether the group has the verified badge. |

### ListGroupForumCategoriesResponse

A list of GroupForumCategories in the parent collection.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `groupForumCategories` | `GroupForumCategory[]` | No | The GroupForumCategories from the specified Group. |
| `nextPageToken` | `string` | No | A token that you can send as a `pageToken` parameter to retrieve the next page. If this field is omitted, there are no subsequent pages. |

### ListGroupForumPostsResponse

A list of GroupForumPosts in the parent collection.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `groupForumPosts` | `GroupForumPost[]` | No | The GroupForumPosts from the specified GroupForumCategory. |
| `nextPageToken` | `string` | No | A token that you can send as a `pageToken` parameter to retrieve the next page. If this field is omitted, there are no subsequent pages. |

### ListGroupForumCommentsResponse

A list of GroupForumComments in the parent collection.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `groupForumComments` | `GroupForumComment[]` | No | The GroupForumComments from the specified GroupForumPost. |
| `nextPageToken` | `string` | No | A token that you can send as a `pageToken` parameter to retrieve the next page. If this field is omitted, there are no subsequent pages. |

### ListGroupJoinRequestsResponse

A list of GroupJoinRequests in the parent collection.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `groupJoinRequests` | `GroupJoinRequest[]` | No | The GroupJoinRequests from the specified Group. |
| `nextPageToken` | `string` | No | A token that you can send as a `pageToken` parameter to retrieve the next page. If this field is omitted, there are no subsequent pages. |

### AcceptGroupJoinRequestRequest

A join request ID.

| Property | Type | Required | Description |
|----------|------|----------|-------------|

### DeclineGroupJoinRequestRequest

A join request ID.

| Property | Type | Required | Description |
|----------|------|----------|-------------|

### ListGroupMembershipsResponse

A list of GroupMemberships in the parent collection.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `groupMemberships` | `GroupMembership[]` | No | The GroupMemberships from the specified Group. |
| `nextPageToken` | `string` | No | A token that you can send as a `pageToken` parameter to retrieve the next page. If this field is omitted, there are no subsequent pages. |

### GroupMembership

A membership to a group. A user ID can be used in place of a membership ID.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `path` | `string` | No | The resource path of the group membership.  Format: `groups/{group_id}/memberships/{group_membership_id}` |
| `createTime` | `string` | Output only | The timestamp when the group membership was created. |
| `updateTime` | `string` | Output only | The timestamp when the group membership was last updated. |
| `user` | `string` | No |  *(immutable)* The resource path of a member of the group. |
| `role` | `string` | No | The resource path of the member's highest-ranked role. When the member holds multiple roles, this reflects only the highest-ranked one. Prefer using the `roles` field, which always contains the complete set of assigned roles. |
| `roles` | `string[]` | Output only | The resource paths of all roles assigned to the group member. This is the recommended field for reading a member's roles, as it always contains the complete set of roles held by the member. |

### AssignRoleGroupMembershipRequest

Assigns a role to the specified group membership.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `role` | `string` | Yes | The resource path of the role to assign.  Format: `groups/{group_id}/roles/{group_role_id}` |

### UnassignRoleGroupMembershipRequest

Unassigns a role from the specified group membership.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `role` | `string` | Yes | The resource path of the role to unassign.  Format: `groups/{group_id}/roles/{group_role_id}` |

### ListGroupRolesResponse

A list of GroupRoles in the parent collection.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `groupRoles` | `GroupRole[]` | No | The GroupRoles from the specified Group. |
| `nextPageToken` | `string` | No | A token that you can send as a `pageToken` parameter to retrieve the next page. If this field is omitted, there are no subsequent pages. |

### GroupRole

A configurable property to grant specific privileges for members within a
group.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `path` | `string` | No | The resource path of the group role.  Format: `groups/{group_id}/roles/{group_role_id}` |
| `createTime` | `string` | Output only | The timestamp for when the group role was last updated.  Visible only to owners of the group. |
| `updateTime` | `string` | Output only | The timestamp when the group role was last updated.  Visible only to owners of the group. |
| `id` | `string` | Output only | A unique ID that identifies a role.  Distinct from a role's rank, which is only unique within the group. |
| `displayName` | `string` | No | The name of the role.  Has a maximum limit of 100 characters. Names above the limit are rejected. |
| `description` | `string` | No | The description of the role.  Has a maximum limit of 1000 characters. Strings above the limit are rejected. Visible only to owners of the group. |
| `rank` | `integer` | No | The rank of the role.  The minimum value is 0. The maximum value is 255. |
| `memberCount` | `integer` | Output only | Total number of members within a role.  This field is not returned for guest roles. |
| `permissions` | `GroupRole_RolePermissions` | No | The permissions granted for this role.  This value is populated based on the read scope and role of the authorized user or API key creator. If the user or creator is the owner of the parent group, they are able to view all role permissions in the group. If the user or creator is a member of the parent group, they are able to view their role's permissions in the group. Anyone can view guest permissions. In the case that someone can't view the permissions, this field is not returned. |

### Roblox.Web.WebAPI.Models.ApiArrayResponse_Roblox.Api.Develop.Models.GroupModel_

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `data` | `Roblox.Api.Develop.Models.GroupModel[]` | No |  |

### Roblox.Groups.Api.GroupPolicyRequest

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `groupIds` | `integer[]` | No |  |

### Roblox.Groups.Api.GroupPoliciesResponse

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `groups` | `Roblox.Groups.Api.GroupPolicyResponse[]` | No |  |

### Roblox.Groups.Api.GroupAuditLogPageResponse_Roblox.Groups.Api.Models.Response.GroupAuditLogResponseItem_

A page of the audit log of a group.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `previousPageCursor` | `string` | No |  |
| `nextPageCursor` | `string` | No |  |
| `data` | `Roblox.Groups.Api.Models.Response.GroupAuditLogResponseItem[]` | No |  |

### Roblox.Groups.Api.UpdateGroupDescriptionRequest

The new description of a group.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `description` | `string` | No | The new description of the group. It is required. A description that is too long gets an error. |

### Roblox.Groups.Api.GroupDescriptionResponse

The result of a change to the description of a group.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `newDescription` | `string` | No | The new description of the group, after text filtering. |

### Roblox.Groups.Api.UpdateGroupNotificationPreferenceRequest

A request model for updating a group's notification preference.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `notificationsEnabled` | `boolean` | No | Whether the user wants to receive notifications from the group. |
| `type` | `0 \| 1 \| 2 \| 3 \| 4` | No | ['AnnouncementCreatedNotification' = 0, 'ForumPostCreatedNotification' = 1, 'ForumCommentCreatedNotification' = 2, 'ForumCommentReplyCreatedNotification' = 3, 'ForumSubscriberNotification' = 4] |

### Roblox.Groups.Api.GroupSettingsResponse

The settings of a group.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `isApprovalRequired` | `boolean` | No | Whether users need approval to join the group. |
| `isBuildersClubRequired` | `boolean` | No | Deprecated. Builders Club is retired. The value is always false. |
| `areEnemiesAllowed` | `boolean` | No | Whether the group allows enemy declarations. |
| `areGroupFundsVisible` | `boolean` | No | Whether the funds of the group are visible to the public. |
| `areGroupGamesVisible` | `boolean` | No | Whether the experiences of the group are visible to the public. |
| `isGroupNameChangeEnabled` | `boolean` | No | Whether the group name can change. The value is always true. |
| `verificationLevel` | `None \| Low \| Medium \| High` | No | The verification level of the group: None, Low, Medium, or High. It is null when the value is not available. |
| `accountTenureRequirement` | `string enum (6 values)` | No | The minimum account age that the group requires: None, OneDay, ThreeDays, OneWeek, OneMonth, or ThreeMonths. When the value is not available, the field is absent. Values: None, OneDay, ThreeDays, OneWeek, OneMonth, ThreeMonths |
| `slowmode` | `0 \| 1 \| 2 \| 3` | No | The slowmode level of the group, from 0 to 3. Slowmode limits how often members can post. 0 is no slowmode. Levels 1 to 3 are slow, slower, and slowest. |
| `isMemberListVisibleToPublic` | `boolean` | No | Whether the member list of the group is visible to the public. |
| `isAutoAssignRoleDisabled` | `boolean` | No | Whether the group does not give its lowest non-guest role to new members automatically. For newer groups, the value is always true. For older groups, the value is the setting of the group. When the value is not available, the field is absent. |
| `hasLegacyAutoAssignRole` | `boolean` | No | Whether the group gives its lowest non-guest role to new members automatically. |
| `communityTier` | `Roblox.Groups.Client.CommunityTierInfoResponse` | No |  |

### Roblox.Groups.Api.UpdateGroupSettingsRequest

A request model for updating a group's settings.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `isApprovalRequired` | `boolean` | No | Whether public entry is allowed. |
| `areEnemiesAllowed` | `boolean` | No | Whether enemy club declarations are allowed. |
| `areGroupFundsVisible` | `boolean` | No | Whether funds are publicly visible. |
| `areGroupGamesVisible` | `boolean` | No | Whether games are publicly visible. |
| `verificationLevel` | `0 \| 1 \| 2 \| 3` | No | The verification level for the group. |
| `accountTenureRequirement` | `integer enum (6 values)` | No | The account tenure requirement for the group. Values: 0, 1, 2, 3, 4, 5 |
| `slowmode` | `0 \| 1 \| 2 \| 3` | No | The slowmode level for the group (0-4). 0 = No slowmode, 1-4 = Slowmode levels with increasing restrictions. Null = No change to current slowmode setting. |
| `isMemberListVisibleToPublic` | `boolean` | No | Whether the group member list is visible to public. |

### Roblox.Web.WebAPI.Models.ApiArrayResponse_Roblox.Groups.Api.GroupDetailResponse_

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `data` | `Roblox.Groups.Api.GroupDetailResponse[]` | No |  |

### CancelTransferRequest

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `resource` | `Resource` | Yes |  |

### OwnershipTransferApi.ErrorResponse

Standard error response model.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `code` | `OwnershipTransferApi.ErrorCode` | Yes | The error code. |
| `message` | `string` | No | The error message. |
| `field` | `string` | No | Field on which model validation failed. |

### ListInvalidTargetsRequest

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `resource` | `Resource` | Yes |  |

### ListInvalidTargetsResponse

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `invalidTargets` | `Creator[]` | Yes |  |

### RejectTransferRequest

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `resource` | `Resource` | Yes |  |

### GetLatestTransferRequest

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `resource` | `Resource` | Yes |  |

### Hold

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `holdId` | `integer` | Yes |  |
| `currentCreator` | `Creator` | Yes |  |
| `targetCreator` | `Creator` | Yes |  |
| `resource` | `Resource` | Yes |  |
| `holdState` | `HoldState` | Yes |  |
| `expirationAcknowledged` | `boolean` | Yes |  |
| `createdUtcTime` | `string` | Yes |  |
| `updatedUtcTime` | `string` | Yes |  |

### Creator

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `creatorType` | `CreatorType` | Yes |  |
| `creatorId` | `integer` | Yes |  |

### Resource

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `resourceType` | `ResourceType` | Yes |  |
| `resourceId` | `integer` | Yes |  |

### HoldState

Values: `Invalid`, `Pending`, `Canceled`, `Accepted`, `Completed`, `Rejected`, `Timedout`, `Failed`

### ResourceType

Values: `Invalid`, `Group`, `Universe`

### CreatorType

Values: `Invalid`, `User`, `Group`

### OwnershipTransferApi.ErrorCode

Values: `InternalError`, `InvalidGroupId`, `InvalidUniverseId`, `InsufficientPermission`, `NoGroupOwner`, `UnsupportedTransfer`, `EmailNotVerified`, `InvalidTargetRelationship`, `InvalidHoldId`, `InvalidTransferAction`

### Roblox.Groups.Api.GroupDetailResponse

A detailed group response model

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | `integer` | No | The group id |
| `name` | `string` | No | The group name |
| `description` | `string` | No | The group description |
| `owner` | `Roblox.Groups.Api.Models.Response.UserModel` | No |  |
| `shout` | `Roblox.Groups.Api.ShoutResponse` | No |  |
| `memberCount` | `integer` | No | The number of members in the group |
| `isBuildersClubOnly` | `boolean` | No | Whether the group is Builders Club only |
| `publicEntryAllowed` | `boolean` | No | Whether the group is public (no approval required) |
| `isLocked` | `boolean` | No | Whether the group is locked |
| `isDeactivated` | `boolean` | No | Whether the group is deactivated |
| `hasVerifiedBadge` | `boolean` | No | Whether the group has a verified badge. |
| `hasSocialModules` | `boolean` | No | Whether the group has social modules enabled (e.g. Forums) (determines if "Followers" vs "Members" should be shown). |
| `communityTier` | `Roblox.Groups.Client.CommunityTierInfoResponse` | No |  |

### Roblox.Groups.Api.Models.Response.UserModel

A Roblox user.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `buildersClubMembershipType` | `None \| BC \| TBC \| OBC \| RobloxPremium` | No | Deprecated. Builders Club is retired. |
| `hasVerifiedBadge` | `boolean` | No | Whether the user has a verified badge. |
| `userId` | `integer` | No |  |
| `username` | `string` | No |  |
| `displayName` | `string` | No |  |

### Roblox.Groups.Api.ShoutResponse

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `body` | `string` | No | The shout's message |
| `poster` | `Roblox.Groups.Api.Models.Response.UserModel` | No |  |
| `created` | `string` | No | The shout's created time |
| `updated` | `string` | No | The shout's last updated time |

### Roblox.Groups.Client.CommunityTierInfoResponse

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `groupId` | `integer` | Yes |  |
| `currentTier` | `integer` | Yes |  |
| `previousTier` | `integer` | No |  |
| `tierUpdatedTime` | `string` | No |  |
| `lastEvaluatedTime` | `string` | No |  |
| `requirements` | `Roblox.Groups.Client.TierRequirement[]` | No |  |
| `capabilities` | `Roblox.Groups.Client.TierCapabilities` | No |  |

### Roblox.Groups.Client.TierRequirement

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `key` | `1 \| 2 \| 3 \| 4 \| 5` | Yes | ['OwnerModerationStatusOk' = 1, 'OwnerAgeEstimationVerified' = 2, 'OwnerIdVerified' = 3, 'OwnerTwoStepVerified' = 4, 'CommunityMeetsPlayerRequirement' = 5] |
| `satisfied` | `boolean` | Yes |  |

### Roblox.Groups.Client.TierCapabilities

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `isEligibleForUnrestrictedMessages` | `boolean` | Yes |  |

### Roblox.Groups.Api.Models.Response.GroupAuditLogResponseItem

An entry in the audit log of a group.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `actor` | `Roblox.Groups.Api.UserGroupRoleResponse` | No |  |
| `actionType` | `string` | No | The type of the action. |
| `description` | `any` | No | The details of the action. The fields depend on the type of the action. |
| `created` | `string` | No | The time when the action happened, in UTC, without milliseconds. |

### Roblox.Groups.Api.UserGroupRoleResponse

A user and the role of the user in a group.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `user` | `Roblox.Groups.Api.Models.Response.UserModel` | No |  |
| `role` | `Roblox.Groups.Api.GroupRoleResponse` | No |  |

### Roblox.Groups.Api.GroupRoleResponse

A role in a group.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | `integer` | No | The ID of the role. |
| `name` | `string` | No | The name of the role. |
| `description` | `string` | No | Deprecated. The description of the role. It may be empty. Not all endpoints return it. Some endpoints return it only to callers who can change member ranks in the group. When not returned, the field is absent. |
| `rank` | `integer` | No | The rank of the role, from 0 to 255. |
| `memberCount` | `integer` | No | The number of members in the role. Not all endpoints return it. When not returned, the field is absent. |
| `isBase` | `boolean` | No | Whether the role is the base Member role of the group. Returned only when the value is true. Otherwise the field is absent. |
| `color` | `integer enum (17 values)` | No | The color of the role. ['Invalid' = 0, 'Blue' = 1, 'Green' = 2, 'Purple' = 3, 'Yellow' = 4, 'Orange' = 5, 'Red' = 6, 'Magenta' = 7, 'Teal' = 8, 'Turquoise' = 9, 'Rust' = 10, 'Pistachio' = 11, 'Midnight' = 12, 'Lavender' = 13, 'Pink' = 14, 'Crimson' = 15, 'Plum' = 16] Values: 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16 |
| `isPrivate` | `boolean` | No | Whether the role is private. Most routes return a private role only to callers who can view private roles in the group. The audit log shows the role of each actor, even when the role is private. Returned only when the value is true. Otherwise the field is absent. |

### Roblox.Groups.Api.GroupPolicyResponse

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `canViewGroup` | `boolean` | No |  |
| `groupId` | `integer` | No |  |

### Roblox.Api.Develop.Models.GroupModel

A model containing information about a group

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | `integer` | No | The Roblox.Platform.Groups.IGroup's Id. |
| `name` | `string` | No | The Roblox.Platform.Groups.IGroup's name. |

### GroupRole_RolePermissions

Represents the permissions on a role.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `viewWallPosts` | `boolean` | No | View group wall. |
| `createWallPosts` | `boolean` | No | Post on group wall. |
| `deleteWallPosts` | `boolean` | No | Delete group wall posts. |
| `viewGroupShout` | `boolean` | No | View group shout. |
| `createGroupShout` | `boolean` | No | Post group shout. |
| `changeRank` | `boolean` | No | Manage lower-ranked member ranks. |
| `acceptRequests` | `boolean` | No | Accept join requests. |
| `exileMembers` | `boolean` | No | Kick lower-ranked members. |
| `manageRelationships` | `boolean` | No | Manage allies and enemies. |
| `viewAuditLog` | `boolean` | No | View audit log. |
| `spendGroupFunds` | `boolean` | No | Spend group funds. |
| `advertiseGroup` | `boolean` | No | Advertise group. |
| `createAvatarItems` | `boolean` | No | Create avatar items. |
| `manageAvatarItems` | `boolean` | No | Manage avatar items. |
| `manageGroupUniverses` | `boolean` | No | Manage group universes. |
| `viewUniverseAnalytics` | `boolean` | No | View universe analytics. |
| `createApiKeys` | `boolean` | No | Create group API Keys. |
| `manageApiKeys` | `boolean` | No | Manage all group API keys. |
| `banMembers` | `boolean` | No | Ban lower-ranked members. |
| `viewForums` | `boolean` | No | Can view forums |
| `manageCategories` | `boolean` | No | Can change forum categories |
| `createPosts` | `boolean` | No | Can create forum post |
| `lockPosts` | `boolean` | No | Can lock forum post |
| `pinPosts` | `boolean` | No | Can pin forum post |
| `removePosts` | `boolean` | No | Can remove forum post |
| `createComments` | `boolean` | No | Can create forum comment |
| `removeComments` | `boolean` | No | Can remove forum comment |
| `manageBlockedWords` | `boolean` | No | Can manage blocked words |
| `viewBlockedWords` | `boolean` | No | Can view blocked words |
| `bypassSlowMode` | `boolean` | No | can bypass slow mode |

### GroupJoinRequest

A request to join a group.

The `acceptRequests` permission is required.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `path` | `string` | No | The resource path of the group join request.  Format: `groups/{group_id}/join-requests/{group_join_request_id}` |
| `createTime` | `string` | Output only | The timestamp when the group join request was created. |
| `user` | `string` | Output only | The resource path of the user. |

### GroupForumComment

Represents a forum comment on a group's forum post.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `path` | `string` | No | The resource path of the group forum comment.  Format: `groups/{group_id}/forum-categories/{group_forum_category_id}/posts/{group_forum_post_id}/comments/{group_forum_comment_id}` |
| `groupForumCommentId` | `string` | Output only | The id of the group forum comment. |
| `message` | `ContentMessage` | No | The message content of the group forum comment. |

### ContentMessage

Represents the content of a message.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `createTime` | `string` | Output only | The timestamp when the message was created. |
| `updateTime` | `string` | Output only | The timestamp when the message was last updated. |
| `plainText` | `string` | No | The plain text content of the message. |
| `author` | `string` | Output only | The resource path of the user who created the message. |
| `messageReaction` | `MessageReaction[]` | Output only | The reactions to the message, if this feature is enabled for this message. |

### MessageReaction

Represents the reaction to a message.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `emoteId` | `string` | Output only | The id of the emote. |
| `count` | `integer` | Output only | The count of reactions for this emote. |

### GroupForumPost

Represents a forum post within a group's forum category.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `path` | `string` | No | The resource path of the group forum post.  Format: `groups/{group_id}/forum-categories/{group_forum_category_id}/posts/{group_forum_post_id}` |
| `createTime` | `string` | Output only | The timestamp when the group forum post was created. |
| `updateTime` | `string` | Output only | The timestamp when the group forum post was last updated. |
| `pinned` | `boolean` | No | Whether the group forum post is pinned. |
| `locked` | `boolean` | No | Whether the group forum post is locked. |
| `groupForumPostId` | `string` | Output only | The id of the group forum post. |
| `title` | `string` | No | The title of the group forum post. |
| `firstComment` | `GroupForumComment` | No | The resource path of the group forum post's first comment, which holds the post content.  By default, the `first_comment` field is fully populated. This **will not** dereference resource references within the first comment, such as `GroupForumComment.author`; only the `path` subfield of these fields will be populated. However, if only the `path` field of the first comment is needed, you can specify the FULL view. |
| `author` | `string` | Output only | The resource path of the user who created the group forum post. |
| `archiveTime` | `string` | Output only | The timestamp when the group forum post was archived. |
| `archiver` | `string` | Output only | The resource path of the user who archived the group forum post. |
| `commentCount` | `integer` | No | The number of comments on the group forum post. This includes the first comment (post content). |

### GroupForumCategory

Represents a forum category within a group for user discussions.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `path` | `string` | No | The resource path of the group forum category.  Format: `groups/{group_id}/forum-categories/{group_forum_category_id}` |
| `createTime` | `string` | Output only | The timestamp when the group forum category was created. |
| `updateTime` | `string` | Output only | The timestamp when the group forum category was last updated. |
| `groupForumCategoryId` | `string` | Output only | The id of the group forum category. |
| `displayName` | `string` | No | The display name of the group forum category. |
| `creator` | `string` | Output only | The resource path of the user who created the group forum category. |
| `archiveTime` | `string` | Output only | The timestamp when the group forum category was archived. |
| `archiver` | `string` | Output only | The resource path of the user who archived the group forum category. |

### GoogleProtobufAny

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `@type` | `string` | Yes |  |