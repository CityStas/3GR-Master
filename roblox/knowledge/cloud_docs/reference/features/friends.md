---
name: "Connections"
last_updated: 2026-12-14T17:58:11Z
type: feature
api_base_url: "https://apis.roblox.com"
endpoints: 0
legacy_endpoints: 20
auth: [api-key, oauth2, cookie]
description: "Manage user connections, such as [viewing pending trusted friend requests](#friends_get_v1_my_trusted_friends_requests), [retrieving the pending trusted friend request count](#friends_get_v1_user_trusted_friend_requests_count), [declining all connection requests](#friends_post_v1_users__requesterUserId__decline_friend_request), or [retrieving a connection list](#friends_get_v1_users__userId__friends)"
---

# Connections

Manage user connections, such as [viewing pending trusted friend requests](#friends_get_v1_my_trusted_friends_requests), [retrieving the pending trusted friend request count](#friends_get_v1_user_trusted_friend_requests_count), [declining all connection requests](#friends_post_v1_users__requesterUserId__decline_friend_request), or [retrieving a connection list](#friends_get_v1_users__userId__friends).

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

Every endpoint in this feature. Endpoints marked *(legacy page)* are deprecated, have a recommended replacement, are served from a legacy domain instead of the base URL, or accept only cookie authentication. They are documented on [Connections (legacy)](/docs/cloud/reference/features/friends-legacy.md).

- GET friends.roblox.com/v1/metadata *(legacy page)*
- GET friends.roblox.com/v1/my/friends/{userId}/check-qr-session *(legacy page)*
- GET friends.roblox.com/v1/my/friends/count — Get the number of friends a user has *(legacy page)*
- POST friends.roblox.com/v1/my/friends/refresh-qr-session *(legacy page)*
- GET friends.roblox.com/v1/my/friends/requests — Get all users that friend requests with targetUserId using exclusive start paging *(legacy page)*
- GET friends.roblox.com/v1/my/new-friend-requests/count *(legacy page)*
- GET friends.roblox.com/v1/my/trusted-friends/candidates — Get a page of friends that the authenticated user can add as trusted friends. Friends with a pending trusted friend request from the user come after the other friends. A page can be short or empty and still have a cursor, so request pages until nextPageCursor is null. *(legacy page)*
- GET friends.roblox.com/v1/my/trusted-friends/requests — Get all incoming trusted friend requests using exclusive start paging. *(legacy page)*
- POST presence.roblox.com/v1/presence/users *(legacy page)*
- POST friends.roblox.com/v1/user/{userId}/multiget-are-friends — Check if the requesting user is friends with the specified users. *(legacy page)*
- GET friends.roblox.com/v1/user/friend-requests/count — Return the number of pending friend requests. *(legacy page)*
- GET friends.roblox.com/v1/user/trusted-friend-requests/count — Return the number of pending trusted friend requests. *(legacy page)*
- GET friends.roblox.com/v1/users/{userId}/friends — Get list of all friends for the specified user. *(legacy page, use `GET https://friends.roblox.com/v1/users/{userId}/friends/find`)*
- GET friends.roblox.com/v1/users/{userId}/friends/count — Get the number of friends a user has *(legacy page)*
- GET friends.roblox.com/v1/users/{userId}/friends/find — Get a paginated list of all friends for the specified user. *(legacy page)*
- GET friends.roblox.com/v1/users/{userId}/friends/inactive — Get list of inactive friends for the specified user. *(legacy page)*
- GET friends.roblox.com/v1/users/{userId}/friends/online — Get list of all online friends for the specified user. *(legacy page)*
- GET friends.roblox.com/v1/users/{userId}/friends/search — Search for friends by name using a text query. *(legacy page)*
- GET friends.roblox.com/v1/users/{userId}/friends/statuses — Gets a list of friend statuses of specified users against the specified user. *(legacy page)*
- GET friends.roblox.com/v2/users/{userId}/friends/find — Get a paginated list of all friends for the specified user. *(legacy page)*