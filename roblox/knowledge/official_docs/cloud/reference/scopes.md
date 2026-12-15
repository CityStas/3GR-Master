---
title: "Scopes"
url: /docs/en-us/cloud/reference/scopes
last_updated: 2026-12-14T17:57:41Z
description: "List of Roblox Cloud scopes and their corresponding endpoints."
---

# Scopes

This page lists all Open Cloud scopes and the API endpoints that they support. It also lists the target types that are supported for each scope.

## Target types

| Target type | Required parts | Optional parts |
|-------------|----------------|----------------|
| `universe` | `universe` | None |
| `universe-datastore` | `universe` | `datastore` |
| `creator` | `creator` | None |

## Scopes

Each scope in the Open Cloud scope catalog, with its target type and the endpoints that accept it. An endpoint's **Scopes** line on its feature page lists the same scopes.

### ad.billing:read

View your advertising billing accounts.

- GET /ads-management/v1/billing-accounts — List billing accounts ([Advertising](/docs/en-us/cloud/reference/features/advertising.md))
- GET /ads-management/v1/billing-accounts/{id} — Get a billing account ([Advertising](/docs/en-us/cloud/reference/features/advertising.md))
- POST /ads-management/v1/billing-accounts/{id}/ad-credit-conversions:preview — Preview a Robux-to-ad-credit conversion ([Advertising](/docs/en-us/cloud/reference/features/advertising.md))
- GET /ads-management/v1/billing-accounts/{id}/payment-activities — List scoped payment activity ([Advertising](/docs/en-us/cloud/reference/features/advertising.md))

### ad.campaign:read

View your ad campaigns and their performance.

- GET /ads-management/v1/advertisable-universes — List advertisable universes ([Advertising](/docs/en-us/cloud/reference/features/advertising.md))
- POST /ads-management/v1/audience-estimates — Estimate the addressable audience ([Advertising](/docs/en-us/cloud/reference/features/advertising.md))
- GET /ads-management/v1/campaign-options — Get campaign options ([Advertising](/docs/en-us/cloud/reference/features/advertising.md))
- POST /ads-management/v1/campaign-recommendations — Recommend budget and duration ([Advertising](/docs/en-us/cloud/reference/features/advertising.md))
- GET /ads-management/v1/campaigns — List campaigns ([Advertising](/docs/en-us/cloud/reference/features/advertising.md))
- GET /ads-management/v1/campaigns/{campaignId}/ads — List a campaign's ads ([Advertising](/docs/en-us/cloud/reference/features/advertising.md))
- GET /ads-management/v1/campaigns/{campaignId}/ads/{adId} — Get one ad ([Advertising](/docs/en-us/cloud/reference/features/advertising.md))
- GET /ads-management/v1/campaigns/{id} — Get a campaign ([Advertising](/docs/en-us/cloud/reference/features/advertising.md))
- POST /ads-management/v1/campaigns:batchGetStatus — Batch get campaign status ([Advertising](/docs/en-us/cloud/reference/features/advertising.md))
- GET /ads-management/v1/creatives — List creatives ([Advertising](/docs/en-us/cloud/reference/features/advertising.md))
- GET /ads-management/v1/creatives/{id} — Get a creative ([Advertising](/docs/en-us/cloud/reference/features/advertising.md))
- POST /ads-management/v1/performance-estimates — Create a performance estimate ([Advertising](/docs/en-us/cloud/reference/features/advertising.md))

### ad.campaign:write

Create, update, and manage your ad campaigns.

- POST /ads-management/v1/campaigns — Create a campaign ([Advertising](/docs/en-us/cloud/reference/features/advertising.md))
- PATCH /ads-management/v1/campaigns/{campaignId}/ads/{adId} — Toggle one ad on or off ([Advertising](/docs/en-us/cloud/reference/features/advertising.md))
- PATCH /ads-management/v1/campaigns/{id} — Update a campaign ([Advertising](/docs/en-us/cloud/reference/features/advertising.md))
- POST /ads-management/v1/campaigns:validate — Validate a campaign without creating it ([Advertising](/docs/en-us/cloud/reference/features/advertising.md))
- POST /ads-management/v1/creatives — Add an asset to the creative library ([Advertising](/docs/en-us/cloud/reference/features/advertising.md))
- PATCH /ads-management/v1/creatives/{id} — Update a creative ([Advertising](/docs/en-us/cloud/reference/features/advertising.md))

### asset-permissions:write

This allows granting asset permissions to any subjects (including groups and experiences) and assets your account has access to.

- PATCH /asset-permissions-api/v1/assets/permissions — Grant a subject permission to multiple assets (up to 50 assets per request). ([Assets](/docs/en-us/cloud/reference/features/assets.md))

### asset:read

This allows viewing information about your assets.

**Target type:** `creator`

- GET /assets/v1/assets/{assetId} — Retrieve specific asset metadata. Include the `readMask` parameter for additional asset metadata. ([Assets](/docs/en-us/cloud/reference/features/assets.md))
- GET /assets/v1/assets/{assetId}/versions — List Asset Versions of an Asset ([Assets](/docs/en-us/cloud/reference/features/assets.md))
- GET /assets/v1/assets/{assetId}/versions/{versionNumber} — Get Asset Version ([Assets](/docs/en-us/cloud/reference/features/assets.md))
- POST /cloud/v2/universes/{universe_id}:generateSpeechAsset — Generate Speech Asset ([Assets](/docs/en-us/cloud/reference/features/assets.md))
- GET /cloud/v2/users/{user_id}/asset-quotas — List Asset Quotas ([Assets](/docs/en-us/cloud/reference/features/assets.md))

### asset:write

This allows uploading and updating assets to Roblox.

**Target type:** `creator`

- POST /assets/v1/assets — Creates an asset with provided content and metadata. ([Assets](/docs/en-us/cloud/reference/features/assets.md))
- PATCH /assets/v1/assets/{assetId} — Updates an asset with provided content and metadata. ([Assets](/docs/en-us/cloud/reference/features/assets.md))
- POST /assets/v1/assets/{assetId}/versions:rollback — Rollback an asset to a previous version. ([Assets](/docs/en-us/cloud/reference/features/assets.md))
- POST /assets/v1/assets/{assetId}:archive — Archives the asset. ([Assets](/docs/en-us/cloud/reference/features/assets.md))
- PATCH /assets/v1/assets/{assetId}:multipartUpload — Starts a multipart upload operation to update assets. ([Assets](/docs/en-us/cloud/reference/features/assets.md))
- POST /assets/v1/assets/{assetId}:restore — Restores an archived asset. ([Assets](/docs/en-us/cloud/reference/features/assets.md))
- POST /assets/v1/assets:multipartUpload — Starts a multipart upload operation to create assets. ([Assets](/docs/en-us/cloud/reference/features/assets.md))
- GET /assets/v1/operations/{operationId} — Get the result of an asset creation or update. ([Assets](/docs/en-us/cloud/reference/features/assets.md))
- DELETE /assets/v1/operations/{operationId}:multipartUpload — Abort a multipart asset upload. ([Assets](/docs/en-us/cloud/reference/features/assets.md))
- POST /assets/v1/operations/{operationId}:multipartUploadChunkComplete — Records a chunk upload complete. ([Assets](/docs/en-us/cloud/reference/features/assets.md))
- POST /assets/v1/operations/{operationId}:multipartUploadComplete — Records a multipart upload complete and returns a URL to poll the status. ([Assets](/docs/en-us/cloud/reference/features/assets.md))
- POST /cloud/v2/universes/{universe_id}:generateSpeechAsset — Generate Speech Asset ([Assets](/docs/en-us/cloud/reference/features/assets.md))

### creator-store-product:read

This allows you to view information about your Creator Store products.

- GET /cloud/v2/creator-store-products/{creator_store_product_id} — Get Creator Store Product ([Creator Store](/docs/en-us/cloud/reference/features/creator-store.md))
- POST /creator-asset-tooling-api/v1/status — Gets the status of an asset operation. ([Assets](/docs/en-us/cloud/reference/features/assets.md))
- GET /marketplace-publishing-requirements-api/v1/requirements — Gets publishing and pricing requirements for a given CreatorStore product and Creator ([Creator Store](/docs/en-us/cloud/reference/features/creator-store.md))
- GET /toolbox-service/v2/assets/{id} — Get Creator Store Asset Details ([Assets](/docs/en-us/cloud/reference/features/assets.md))
- GET /toolbox-service/v2/assets:search — Search Creator Store Assets ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))
- POST /toolbox-service/v2/assets:search — Search Creator Store Assets ([Creator Store](/docs/en-us/cloud/reference/features/creator-store.md))

### creator-store-product:write

This allows you to modify information about your Creator Store products.

- POST /cloud/v2/creator-store-products — Create Creator Store Product ([Creator Store](/docs/en-us/cloud/reference/features/creator-store.md))
- PATCH /cloud/v2/creator-store-products/{creator_store_product_id} — Update Creator Store Product ([Creator Store](/docs/en-us/cloud/reference/features/creator-store.md))
- POST /creator-asset-tooling-api/v1/deep-copy — Creates a deep copy of an asset. ([Assets](/docs/en-us/cloud/reference/features/assets.md))

### creator-store-save:read

This allows you to view information about your Creator Store saves.

- GET /toolbox-service/v1/saves — Gets saves from a collection. ([Creator Store](/docs/en-us/cloud/reference/features/creator-store.md))

### creator-store-save:write

This allows you to modify information about your Creator Store saves.

- POST /toolbox-service/v1/saves — Creates a save. ([Creator Store](/docs/en-us/cloud/reference/features/creator-store.md))
- DELETE /toolbox-service/v1/saves — Deletes a save. ([Creator Store](/docs/en-us/cloud/reference/features/creator-store.md))
- POST /toolbox-service/v1/saves:bulkDelete — Bulk deletes saves. Max of 5000 saves per request. ([Creator Store](/docs/en-us/cloud/reference/features/creator-store.md))

### developer-product:read

Grants access to view configuration details for the authorized user's developer products.

**Target type:** `universe`

- GET /developer-products/v2/universes/{universeId}/developer-products/creator — List developer products by universe with configuration details ([Developer products](/docs/en-us/cloud/reference/features/developer-products.md))
- GET /developer-products/v2/universes/{universeId}/developer-products/{productId}/creator — Get developer product with configuration details ([Developer products](/docs/en-us/cloud/reference/features/developer-products.md))

### developer-product:write

Grants access to edit the authorized user's developer products.

**Target type:** `universe`

- POST /developer-products/v2/universes/{universeId}/developer-products — Create developer product ([Developer products](/docs/en-us/cloud/reference/features/developer-products.md))
- PATCH /developer-products/v2/universes/{universeId}/developer-products/{productId} — Update developer product ([Developer products](/docs/en-us/cloud/reference/features/developer-products.md))

### extended-services:read

View Extended Services billing, usage, and configuration

**Target type:** `universe`

- GET /service-efficiency-api/v1/accounts/groups/{groupId} — Operation to Get an Account for a Group. ([Accounts](/docs/en-us/cloud/reference/features/accounts.md))
- GET /service-efficiency-api/v1/accounts/users/{userId} — Operation to Get an Account for a User. ([Accounts](/docs/en-us/cloud/reference/features/accounts.md))
- GET /service-efficiency-api/v1/billing_activities/groups/{groupId} — Operation to Get Billing Activities ([Accounts](/docs/en-us/cloud/reference/features/accounts.md))
- GET /service-efficiency-api/v1/billing_activities/users/{userId} — Operation to Get Billing Activities ([Accounts](/docs/en-us/cloud/reference/features/accounts.md))
- GET /service-efficiency-api/v1/bills/groups/{groupId} — Operation to Get Billing Statement for group owned account. ([Accounts](/docs/en-us/cloud/reference/features/accounts.md))
- GET /service-efficiency-api/v1/bills/users/{userId} — Operation to Get Billing Statement for user owned account. ([Accounts](/docs/en-us/cloud/reference/features/accounts.md))
- GET /service-efficiency-api/v1/configurations/universes/{universeId} — Operation to Get ConsumerConfiguration for a universe. ([Service Efficiency](/docs/en-us/cloud/reference/features/service-efficiency.md))
- GET /service-efficiency-api/v1/eligibility/groups/{groupId} — Operation to Check the Eligibility of a Group. ([Accounts](/docs/en-us/cloud/reference/features/accounts.md))
- GET /service-efficiency-api/v1/eligibility/users/{userId} — Operation to Check the Eligibility of a User. ([Accounts](/docs/en-us/cloud/reference/features/accounts.md))
- GET /service-efficiency-api/v1/is_allowed — Endpoint to return whether the current user can access the features in this API, optionally with a universe ID. ([Accounts](/docs/en-us/cloud/reference/features/accounts.md))
- GET /service-efficiency-api/v1/payment_profiles/groups/{groupId}/service_efficiency — Operation to Get the Service Efficiency Payment Method for a Group. ([Accounts](/docs/en-us/cloud/reference/features/accounts.md))
- GET /service-efficiency-api/v1/payment_profiles/users/{userId} — Operation to List Payment Profiles of a User. ([Accounts](/docs/en-us/cloud/reference/features/accounts.md))
- GET /service-efficiency-api/v1/payment_profiles/users/{userId}/service_efficiency — Operation to Get the Service Efficiency Payment Method for a User. ([Accounts](/docs/en-us/cloud/reference/features/accounts.md))
- GET /service-efficiency-api/v1/usages/universes/{universeId} — Returns the live monthly free-tier usage for a universe, used by the Service Unlock page. Wraps the cloud-pricing-billing `GetConsumerFreeTierUsage` RPC. ([Service Efficiency](/docs/en-us/cloud/reference/features/service-efficiency.md))

### extended-services:write

Manage Extended Services accounts, payment profiles, payments, and configuration

**Target type:** `universe`

- PUT /service-efficiency-api/v1/accounts/groups/{groupId} — Operation to Update an Account for a Group. ([Accounts](/docs/en-us/cloud/reference/features/accounts.md))
- PUT /service-efficiency-api/v1/accounts/users/{userId} — Operation to Update an Account for a User. ([Accounts](/docs/en-us/cloud/reference/features/accounts.md))
- PATCH /service-efficiency-api/v1/configurations/universes/{universeId} — Operation to Update ConsumerConfiguration for a universe. ([Service Efficiency](/docs/en-us/cloud/reference/features/service-efficiency.md))
- PUT /service-efficiency-api/v1/payment_profiles/groups/{groupId}/service_efficiency — Operation to Set the Service Efficiency Payment Method for a Group. ([Accounts](/docs/en-us/cloud/reference/features/accounts.md))
- POST /service-efficiency-api/v1/payment_profiles/users/{userId} — Operation to Create Payment Profile for a User. ([Accounts](/docs/en-us/cloud/reference/features/accounts.md))
- DELETE /service-efficiency-api/v1/payment_profiles/users/{userId} — Operation to Delete a Payment Profile for a User. ([Accounts](/docs/en-us/cloud/reference/features/accounts.md))
- PUT /service-efficiency-api/v1/payment_profiles/users/{userId}/service_efficiency — Operation to Set the Service Efficiency Payment Method for a User. ([Accounts](/docs/en-us/cloud/reference/features/accounts.md))
- POST /service-efficiency-api/v1/payments/groups/{groupId} — Operation to Submit a Manual Payment for a Group. ([Accounts](/docs/en-us/cloud/reference/features/accounts.md))
- POST /service-efficiency-api/v1/payments/users/{userId} — Operation to Submit a Manual Payment for a User. ([Accounts](/docs/en-us/cloud/reference/features/accounts.md))

### game-pass:read

Grants access to view configuration details for the authorized user's game passes.

**Target type:** `universe`

- GET /game-passes/v1/universes/{universeId}/game-passes/creator — List game passes by universe with configuration details ([Game passes](/docs/en-us/cloud/reference/features/game-passes.md))
- GET /game-passes/v1/universes/{universeId}/game-passes/{gamePassId}/creator — Get game pass with configuration details ([Game passes](/docs/en-us/cloud/reference/features/game-passes.md))

### game-pass:write

Grants access to edit the authorized user's game passes.

**Target type:** `universe`

- POST /game-passes/v1/universes/{universeId}/game-passes — Create game pass ([Game passes](/docs/en-us/cloud/reference/features/game-passes.md))
- PATCH /game-passes/v1/universes/{universeId}/game-passes/{gamePassId} — Update game pass ([Game passes](/docs/en-us/cloud/reference/features/game-passes.md))

### group-forum:read

Grants access to view community forums information for your account.

- GET /cloud/v2/groups/{group_id}/forum-categories — List Group Forum Categories ([Groups](/docs/en-us/cloud/reference/features/groups.md))
- GET /cloud/v2/groups/{group_id}/forum-categories/{forum_category_id}/posts — List Group Forum Posts ([Groups](/docs/en-us/cloud/reference/features/groups.md))
- GET /cloud/v2/groups/{group_id}/forum-categories/{forum_category_id}/posts/{post_id}/comments — List Group Forum Comments ([Groups](/docs/en-us/cloud/reference/features/groups.md))

### group-forum:write

Grants access to manage community forums information for your account.

No endpoints documented for this scope.

### group:read

This allows viewing information about your communities.

- GET /cloud/v2/groups/{group_id}/join-requests — List Group Join Requests ([Groups](/docs/en-us/cloud/reference/features/groups.md))
- GET /cloud/v2/groups/{group_id}/roles — List Group Roles ([Groups](/docs/en-us/cloud/reference/features/groups.md))
- GET /cloud/v2/groups/{group_id}/roles/{role_id} — Get Group Role ([Groups](/docs/en-us/cloud/reference/features/groups.md))
- GET groups.roblox.com/v2/groups/{groupId}/invitations — List open invitations to a group ([Groups (legacy)](/docs/en-us/cloud/reference/features/groups-legacy.md))
- GET groups.roblox.com/v2/groups/{groupId}/invitations/{invitationId} — Get an invitation to a group ([Groups (legacy)](/docs/en-us/cloud/reference/features/groups-legacy.md))
- GET groups.roblox.com/v2/groups/{groupId}/roles/{roleId}/invitations — List open invitations to a group that grant a role ([Groups (legacy)](/docs/en-us/cloud/reference/features/groups-legacy.md))
- GET groups.roblox.com/v2/groups/{groupId}/users/{userId}/invitation — Get the open invitation to a group for a user ([Groups (legacy)](/docs/en-us/cloud/reference/features/groups-legacy.md))

### group:write

This allows you to manage community join requests and role updates of lower-ranked community members for your account.

- POST /cloud/v2/groups/{group_id}/join-requests/{join_request_id}:accept — Accept Group Join Request ([Groups](/docs/en-us/cloud/reference/features/groups.md))
- POST /cloud/v2/groups/{group_id}/join-requests/{join_request_id}:decline — Decline Group Join Request ([Groups](/docs/en-us/cloud/reference/features/groups.md))
- PATCH /cloud/v2/groups/{group_id}/memberships/{membership_id} — Update Group Membership ([Groups](/docs/en-us/cloud/reference/features/groups.md))
- POST /cloud/v2/groups/{group_id}/memberships/{membership_id}:assignRole — Assign Role Group Membership ([Groups](/docs/en-us/cloud/reference/features/groups.md))
- POST /cloud/v2/groups/{group_id}/memberships/{membership_id}:unassignRole — Unassign Role Group Membership ([Groups](/docs/en-us/cloud/reference/features/groups.md))
- PATCH groups.roblox.com/v2/groups/{groupId}/invitations/{invitationId} — Accept or decline an invitation to a group (recipient) ([Groups (legacy)](/docs/en-us/cloud/reference/features/groups-legacy.md))
- DELETE groups.roblox.com/v2/groups/{groupId}/invitations/{invitationId} — Revoke an invitation to a group (member manager) ([Groups (legacy)](/docs/en-us/cloud/reference/features/groups-legacy.md))

### group.permission:read

Check whether you can create and use API keys for a group.

- POST /cloud-authentication/v1/canUseApiKeys — Checks whether the current user can create and use API keys under the group. ([Groups](/docs/en-us/cloud/reference/features/groups.md))

### legacy-asset:manage

Grants access to manage user assets.

- GET /asset-delivery-api/v1/assetId/{assetId} — Retrieves an asset by its ID with OpenCloud auth. ([Assets](/docs/en-us/cloud/reference/features/assets.md))
- GET /asset-delivery-api/v1/assetId/{assetId}/version/{versionNumber} — Retrieves an asset by its ID and version number with OpenCloud auth. ([Assets](/docs/en-us/cloud/reference/features/assets.md))

### legacy-badge:manage

Grants access to manage your badges.

- PATCH /legacy-game-internationalization/v1/badges/{badgeId}/description/language-codes/{languageCode} — Update localized description of a badge ([Badges](/docs/en-us/cloud/reference/features/badges.md))
- GET /legacy-game-internationalization/v1/badges/{badgeId}/icons — Get all icons for a badge ([Badges](/docs/en-us/cloud/reference/features/badges.md))
- POST /legacy-game-internationalization/v1/badges/{badgeId}/icons/language-codes/{languageCode} — Update a badge's localized icon ([Badges](/docs/en-us/cloud/reference/features/badges.md))
- DELETE /legacy-game-internationalization/v1/badges/{badgeId}/icons/language-codes/{languageCode} — Delete a localized icon from a badge ([Badges](/docs/en-us/cloud/reference/features/badges.md))
- GET /legacy-game-internationalization/v1/badges/{badgeId}/name-description — Get all names and descriptions of a badge ([Badges](/docs/en-us/cloud/reference/features/badges.md))
- PATCH /legacy-game-internationalization/v1/badges/{badgeId}/name-description/language-codes/{languageCode} — Update localized name and description of a badge ([Badges](/docs/en-us/cloud/reference/features/badges.md))
- DELETE /legacy-game-internationalization/v1/badges/{badgeId}/name-description/language-codes/{languageCode} — Delete localized name and description of a badge ([Badges](/docs/en-us/cloud/reference/features/badges.md))
- PATCH /legacy-game-internationalization/v1/badges/{badgeId}/name/language-codes/{languageCode} — Update localized name of a badge ([Badges](/docs/en-us/cloud/reference/features/badges.md))
- POST /legacy-publish/v1/badges/{badgeId}/icon — Overwrites a badge icon with a new one. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))

### legacy-developer-product:manage

Grants access to manage your developer products.

- PATCH /legacy-game-internationalization/v1/developer-products/{developerProductId}/description/language-codes/{languageCode} — Update localized description of a developer product ([Developer products](/docs/en-us/cloud/reference/features/developer-products.md))
- GET /legacy-game-internationalization/v1/developer-products/{developerProductId}/icons — Get all icons for a developer product ([Developer products](/docs/en-us/cloud/reference/features/developer-products.md))
- POST /legacy-game-internationalization/v1/developer-products/{developerProductId}/icons/language-codes/{languageCode} — Update a developer product's localized icon ([Developer products](/docs/en-us/cloud/reference/features/developer-products.md))
- DELETE /legacy-game-internationalization/v1/developer-products/{developerProductId}/icons/language-codes/{languageCode} — Delete a localized icon from a developer product ([Developer products](/docs/en-us/cloud/reference/features/developer-products.md))
- GET /legacy-game-internationalization/v1/developer-products/{developerProductId}/name-description — Get all names and descriptions of a developer product ([Developer products](/docs/en-us/cloud/reference/features/developer-products.md))
- PATCH /legacy-game-internationalization/v1/developer-products/{developerProductId}/name-description/language-codes/{languageCode} — Update localized name and description of a developer product ([Developer products](/docs/en-us/cloud/reference/features/developer-products.md))
- DELETE /legacy-game-internationalization/v1/developer-products/{developerProductId}/name-description/language-codes/{languageCode} — Delete localized name and description of a developer product ([Developer products](/docs/en-us/cloud/reference/features/developer-products.md))
- PATCH /legacy-game-internationalization/v1/developer-products/{developerProductId}/name/language-codes/{languageCode} — Update localized name of a developer product ([Developer products](/docs/en-us/cloud/reference/features/developer-products.md))

### legacy-game-pass:manage

Grants access to manage your passes.

- PATCH /legacy-game-internationalization/v1/game-passes/{gamePassId}/description/language-codes/{languageCode} — Update localized description of a game pass ([Game passes](/docs/en-us/cloud/reference/features/game-passes.md))
- GET /legacy-game-internationalization/v1/game-passes/{gamePassId}/icons — Get all icons for a game pass ([Game passes](/docs/en-us/cloud/reference/features/game-passes.md))
- POST /legacy-game-internationalization/v1/game-passes/{gamePassId}/icons/language-codes/{languageCode} — Update a game pass's localized icon ([Game passes](/docs/en-us/cloud/reference/features/game-passes.md))
- DELETE /legacy-game-internationalization/v1/game-passes/{gamePassId}/icons/language-codes/{languageCode} — Delete a localized icon from a game pass ([Game passes](/docs/en-us/cloud/reference/features/game-passes.md))
- GET /legacy-game-internationalization/v1/game-passes/{gamePassId}/name-description — Get all names and descriptions of a game pass ([Game passes](/docs/en-us/cloud/reference/features/game-passes.md))
- PATCH /legacy-game-internationalization/v1/game-passes/{gamePassId}/name-description/language-codes/{languageCode} — Update localized name and description of a game pass ([Game passes](/docs/en-us/cloud/reference/features/game-passes.md))
- DELETE /legacy-game-internationalization/v1/game-passes/{gamePassId}/name-description/language-codes/{languageCode} — Delete localized name and description of a game pass ([Game passes](/docs/en-us/cloud/reference/features/game-passes.md))
- PATCH /legacy-game-internationalization/v1/game-passes/{gamePassId}/name/language-codes/{languageCode} — Update localized name of a game pass ([Game passes](/docs/en-us/cloud/reference/features/game-passes.md))

### legacy-group:manage

Grants access to manage your communities.

- GET /legacy-develop/v1/user/groups/canmanage — Gets a list of Groups that a user can manage. ([Groups](/docs/en-us/cloud/reference/features/groups.md))
- POST /legacy-groups/v1/groups/policies — Gets group policy info used for compliance. ([Groups](/docs/en-us/cloud/reference/features/groups.md))
- GET /legacy-groups/v1/groups/{groupId}/audit-log — Gets a page of the audit log of a group. The caller needs permission to view the audit log of the group. Callers get an error when the group is locked. A limit above 500 gets an error. When no action type is set, the page does not include join and leave actions. The number of entries on a page can differ from the limit. ([Groups](/docs/en-us/cloud/reference/features/groups.md))
- PATCH /legacy-groups/v1/groups/{groupId}/description — Changes the description of a group. Only the group owner or a user with permission to change the group description can call it. The new description goes through text filtering. The change is recorded in the audit log of the group. Callers get an error when the group is locked, or when policy does not allow content for the group. ([Groups](/docs/en-us/cloud/reference/features/groups.md))
- GET /legacy-groups/v1/groups/{groupId}/settings — Gets the settings of a group. Only members of the group can call it. Callers get an error when the group is locked. ([Groups](/docs/en-us/cloud/reference/features/groups.md))
- PATCH /legacy-groups/v1/groups/{groupId}/settings — Updates the group's settings ([Groups](/docs/en-us/cloud/reference/features/groups.md))
- GET /legacy-groups/v1/user/groups/pending — Gets groups that the authenticated user has requested to join ([Groups](/docs/en-us/cloud/reference/features/groups.md))

### legacy-team-collaboration:manage

Grants access to manage team collaboration for all experiences you own.

- GET /legacy-develop/v1/places/{placeId}/teamcreate/active_session/members — List of users in the active Team Create session ([Places](/docs/en-us/cloud/reference/features/places.md))
- GET /legacy-develop/v1/universes/multiget/teamcreate — Gets TeamCreate settings for multiple universes specified by Ids ([Team Create](/docs/en-us/cloud/reference/features/team-create.md))
- GET /legacy-develop/v1/universes/{universeId}/teamcreate — Gets TeamCreate settings for an Roblox.Platform.Universes.IUniverse. ([Team Create](/docs/en-us/cloud/reference/features/team-create.md))
- PATCH /legacy-develop/v1/universes/{universeId}/teamcreate — Edit team create settings for a universe. ([Team Create](/docs/en-us/cloud/reference/features/team-create.md))
- DELETE /legacy-develop/v1/universes/{universeId}/teamcreate/memberships — Removes a user from a TeamCreate permissions list. ([Team Create](/docs/en-us/cloud/reference/features/team-create.md))
- DELETE /legacy-develop/v2/teamtest/{placeId} — Close a game instance that is being used for team testing ([Places](/docs/en-us/cloud/reference/features/places.md))

### legacy-universe:manage

Grants access to manage your experiences and certain information associated with your experiences (e.g. localization information).

- GET /legacy-develop/v1/universes/multiget/permissions — Returns an array of granted and declined permissions related to the universes with the ids in ids for the authenticated user. ([Universes](/docs/en-us/cloud/reference/features/universes.md))
- POST /legacy-develop/v1/universes/{universeId}/activate — Activates a universes. ([Universes](/docs/en-us/cloud/reference/features/universes.md))
- POST /legacy-develop/v1/universes/{universeId}/deactivate — Deactivates a universe. ([Universes](/docs/en-us/cloud/reference/features/universes.md))
- GET /legacy-develop/v1/universes/{universeId}/permissions — Returns list of granted and declined permissions related to the universe with the id universeId for authenticated user ([Universes](/docs/en-us/cloud/reference/features/universes.md))
- GET /legacy-game-internationalization/v1/game-icon/games/{gameId} — Get all icons for a game ([Localization](/docs/en-us/cloud/reference/features/localization.md))
- POST /legacy-game-internationalization/v1/game-icon/games/{gameId}/language-codes/{languageCode} — Update a game's localized icon ([Localization](/docs/en-us/cloud/reference/features/localization.md))
- DELETE /legacy-game-internationalization/v1/game-icon/games/{gameId}/language-codes/{languageCode} — Delete a localized icon from a game ([Localization](/docs/en-us/cloud/reference/features/localization.md))
- POST /legacy-game-internationalization/v1/game-thumbnails/games/{gameId}/language-codes/{languageCode}/alt-text — Updates the game thumbnail alt text. ([Localization](/docs/en-us/cloud/reference/features/localization.md))
- POST /legacy-game-internationalization/v1/game-thumbnails/games/{gameId}/language-codes/{languageCode}/image — Uploads a localized game thumbnail. ([Localization](/docs/en-us/cloud/reference/features/localization.md))
- POST /legacy-game-internationalization/v1/game-thumbnails/games/{gameId}/language-codes/{languageCode}/images/order — Orders the specified image Ids for the game thumbnails. ([Localization](/docs/en-us/cloud/reference/features/localization.md))
- DELETE /legacy-game-internationalization/v1/game-thumbnails/games/{gameId}/language-codes/{languageCode}/images/{imageId} — Deletes the game thumbnail. ([Localization](/docs/en-us/cloud/reference/features/localization.md))
- POST /legacy-game-internationalization/v1/name-description/games/translation-history — Gets the history for name or description in a provided language. ([Localization](/docs/en-us/cloud/reference/features/localization.md))
- PATCH /legacy-game-internationalization/v1/name-description/games/{gameId} — Updates a game's name and/or description in multiple languages. ([Localization](/docs/en-us/cloud/reference/features/localization.md))
- PATCH /legacy-game-internationalization/v1/source-language/games/{gameId} — Sets the source language of a game ([Localization](/docs/en-us/cloud/reference/features/localization.md))
- PATCH /legacy-game-internationalization/v1/supported-languages/games/{gameId} — Add or remove supported languages for a game. ([Localization](/docs/en-us/cloud/reference/features/localization.md))
- GET /legacy-game-internationalization/v1/supported-languages/games/{gameId}/automatic-translation-status — Get the automatic translation status of supported languages for a game. ([Localization](/docs/en-us/cloud/reference/features/localization.md))
- PATCH /legacy-game-internationalization/v1/supported-languages/games/{gameId}/languages/{languageCode}/automatic-translation-status — Enable or disable automatic translation for a game and language. ([Localization](/docs/en-us/cloud/reference/features/localization.md))
- PATCH /legacy-game-internationalization/v1/supported-languages/games/{gameId}/languages/{languageCode}/image-translation-status — Enable or disable image translation for a game and language. ([Localization](/docs/en-us/cloud/reference/features/localization.md))
- PATCH /legacy-game-internationalization/v1/supported-languages/games/{gameId}/languages/{languageCode}/universe-display-info-automatic-translation-settings — Update the switch which controls if the UniverseDisplayInformation should be automatically translated. ([Localization](/docs/en-us/cloud/reference/features/localization.md))
- GET /legacy-game-internationalization/v1/supported-languages/games/{gameId}/universe-display-info-automatic-translation-settings — Get UniverseDisplayInfo automatic translation settings. ([Localization](/docs/en-us/cloud/reference/features/localization.md))
- POST /legacy-localization-tables/v1/autolocalization/games/{gameId}/autolocalizationtable — Gets the auto-localization table for a game, creating it if it doesn't exist ([Localization](/docs/en-us/cloud/reference/features/localization.md))
- PATCH /legacy-localization-tables/v1/autolocalization/games/{gameId}/settings — Sets a game's auto-localization related settings ([Localization](/docs/en-us/cloud/reference/features/localization.md))
- GET /legacy-localization-tables/v1/autolocalization/metadata — Metadata for AutoLocalization Configuration ([Localization](/docs/en-us/cloud/reference/features/localization.md))
- GET /legacy-localization-tables/v1/localization-table/limits — Get limits for translation table entries operations ([Localization](/docs/en-us/cloud/reference/features/localization.md))
- GET /legacy-localization-tables/v1/localization-table/tables/{assetId} — Get table information by the assetId of the table. ([Assets](/docs/en-us/cloud/reference/features/assets.md))
- GET /legacy-localization-tables/v1/localization-table/tables/{tableId} — Get table information by the id of the table. ([Localization](/docs/en-us/cloud/reference/features/localization.md))
- PATCH /legacy-localization-tables/v1/localization-table/tables/{tableId} — Updates the tables contents based on what is provided. ([Localization](/docs/en-us/cloud/reference/features/localization.md))
- GET /legacy-localization-tables/v1/localization-table/tables/{tableId}/entries — Gets a batch of entries for a table. ([Localization](/docs/en-us/cloud/reference/features/localization.md))
- POST /legacy-localization-tables/v1/localization-table/tables/{tableId}/entries/translation-history — Gets the translation history for each entry passed in. ([Localization](/docs/en-us/cloud/reference/features/localization.md))
- GET /legacy-localization-tables/v1/localization-table/tables/{tableId}/entry-count — Gets the number of entries in the specified table ([Localization](/docs/en-us/cloud/reference/features/localization.md))

### legacy-universe.badge:manage-and-spend-robux

Grants access to manage your badges and spend Robux.

- PATCH /legacy-badges/v1/badges/{badgeId} — Updates badge configuration. ([Badges](/docs/en-us/cloud/reference/features/badges.md))
- POST /legacy-badges/v1/universes/{universeId}/badges — Creates a new badge. ([Badges](/docs/en-us/cloud/reference/features/badges.md))

### legacy-universe.badge:write

Grants access to update the authorized user's badges.

- PATCH /legacy-badges/v1/badges/{badgeId} — Updates badge configuration. ([Badges](/docs/en-us/cloud/reference/features/badges.md))

### legacy-universe.following:read

Grants access to read information about the experiences you have notifications on for.

- GET /legacy-followings/v1/users/{userId}/universes — Gets all the followings between a user with userId and universes ([Interactions](/docs/en-us/cloud/reference/features/interactions.md))
- GET /legacy-followings/v1/users/{userId}/universes/{universeId}/status — Gets the status of a following relationship between a user and a universe. ([Interactions](/docs/en-us/cloud/reference/features/interactions.md))
- GET /legacy-followings/v2/users/{userId}/universes — Gets all universes followed by a user. ([Interactions](/docs/en-us/cloud/reference/features/interactions.md))

### legacy-universe.following:write

Grants access to turn on or off notifications for experiences on your behalf.

- POST /legacy-followings/v1/users/{userId}/universes/{universeId} — Creates the following between a user with userId and universe with universeId ([Interactions](/docs/en-us/cloud/reference/features/interactions.md))
- DELETE /legacy-followings/v1/users/{userId}/universes/{universeId} — Deletes the following between a user with userId and universe with universeId ([Interactions](/docs/en-us/cloud/reference/features/interactions.md))

### legacy-user:manage

Grants access to manage your user account.

- PATCH /legacy-groups/v1/groups/{groupId}/notification-preference — Updates the group's settings ([Groups](/docs/en-us/cloud/reference/features/groups.md))

### marketplace.item-appeal:read

This allows viewing the status of moderation appeals for your Marketplace items.

No endpoints documented for this scope.

### marketplace.item-appeal:write

This allows submitting moderation appeals for your Marketplace items.

No endpoints documented for this scope.

### marketplace.item-upload-fee:read

This allows viewing Marketplace upload fees and your Robux balance.

- GET itemconfiguration.roblox.com/v1/items/upload-fee — Get the upload fee for an item type. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))

### marketplace.item:publish

This allows publishing new Marketplace items and bundles and restocking your limited items. Publishing and restocking can spend Robux from your account.

- POST itemconfiguration.roblox.com/v1/bundles — Create a new bundle with the provided information. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))
- POST itemconfiguration.roblox.com/v1/bundles/create-context — Generate bundle creation context which is necessary for the bundle creation process. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))
- POST itemconfiguration.roblox.com/v1/collectibles — Publishes a given target as a Collectible. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))
- POST itemconfiguration.roblox.com/v1/collectibles/{collectibleItemId}/restock — Restock a published limited collectible item by adding additional quantity. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))

### marketplace.item:read

This allows viewing your Marketplace items and bundles, including their pricing, fees, folders, and publishing settings.

- GET itemconfiguration.roblox.com/v1/asset-types/{assetType}/agents — Gets agents of type requestModel.AgentType who are allowed to perform requestModel.ActionType for assetType. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))
- GET catalog.roblox.com/v1/assets/{assetId}/bundles — Lists the bundles a particular asset belongs to. Use the Id of the last bundle in the response to get the next page. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))
- GET catalog.roblox.com/v1/bundles/details — Returns details about the given bundleIds. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))
- GET itemconfiguration.roblox.com/v1/bundles/metadata — Get metadata for bundle creation and publishing. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))
- GET itemconfiguration.roblox.com/v1/bundles/status/{creationStatusId} — Get status on the CreateBundle request that was previously queued up. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))
- GET catalog.roblox.com/v1/bundles/{bundleId}/details — Returns details about the given bundleId. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))
- GET catalog.roblox.com/v1/bundles/{bundleId}/recommendations — Gets recommendations for a given bundle, bundleId of 0 returns randomized bundles - Accepts both public and authenticated users. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))
- GET catalog.roblox.com/v1/catalog/check-item-configuration-access — Returns whether the user has access to configure the item. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))
- POST catalog.roblox.com/v1/catalog/items/details — Returns details for one or more catalog items. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))
- GET catalog.roblox.com/v1/catalog/items/{itemId}/details — Returns catalog item details, complete with user ownership and economy information. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))
- GET itemconfiguration.roblox.com/v1/collectibles/check-item-configuration-access — Checks the configure access permissions. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))
- GET itemconfiguration.roblox.com/v1/collectibles/check-item-publish-access — Checks the publish access permissions. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))
- GET itemconfiguration.roblox.com/v1/collectibles/check-item-upload-access — Checks the upload access permissions. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))
- GET itemconfiguration.roblox.com/v1/collectibles/commission-rates — Get commission rates for collectibles. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))
- GET itemconfiguration.roblox.com/v1/collectibles/metadata — Gets metadata for Collectibles publishing. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))
- GET itemconfiguration.roblox.com/v1/collectibles/price-floor — Get the price floor for a given item. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))
- GET itemconfiguration.roblox.com/v1/collectibles/publishing-fees — Gets the publishing fee required to publish a collectible item. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))
- GET itemconfiguration.roblox.com/v1/collectibles/publishing-fees/preview — Previews the publishing fee for an item type before the item exists, so the fee can be shown at upload time. Takes the item's type directly instead of a target id. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))
- GET itemconfiguration.roblox.com/v1/collectibles/regional-pricing/preview — Get the preview for regional prices. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))
- GET itemconfiguration.roblox.com/v1/collectibles/regional-pricing/representative-countries — Get the representative countries for regional pricing. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))
- GET itemconfiguration.roblox.com/v1/collectibles/revenue-split — Get Revenue Split for collectibles. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))
- GET itemconfiguration.roblox.com/v1/collectibles/{collectibleItemId}/restock-eligibility — Returns structured restock eligibility information for a given collectible item. This is the single source of truth the frontend should use to determine whether restocking is available, instead of re-deriving from individual flags. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))
- GET itemconfiguration.roblox.com/v1/collectibles/{collectibleItemId}/restocking-fees — Get the restocking fee for a given collectible item and additional quantity. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))
- POST itemconfiguration.roblox.com/v1/creations/get-asset-details — Gets the asset status and other configuration details for the given assetIds list. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))
- GET itemconfiguration.roblox.com/v1/creations/get-assets — Gets the user created asset information filtered by the given asset type. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))
- GET catalog.roblox.com/v1/favorites/assets/{assetId}/count — Gets the favorite count for the given asset Id. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))
- GET catalog.roblox.com/v1/favorites/bundles/{bundleId}/count — Gets the favorite count for the given bundle Id. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))
- GET itemconfiguration.roblox.com/v1/folders — Gets all folders belonging to the User or a Group. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))
- GET itemconfiguration.roblox.com/v1/folders/{folderId} — Get a specific folder by its ID. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))
- GET itemconfiguration.roblox.com/v1/folders/{folderId}/items — Gets the contents of a specific folder. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))
- GET itemconfiguration.roblox.com/v1/items — Get an item by its id. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))
- GET itemconfiguration.roblox.com/v1/items/by-creator — Gets the marketplace items for a creator by item type (e.g. bundle, asset). ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))
- GET itemconfiguration.roblox.com/v1/items/by-token — Gets the marketplace items for a token (i.e. an IEC avatar creation token). ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))
- GET itemconfiguration.roblox.com/v1/items/categories — Gets a category hierarchy (by category domain) used to render category chips, e.g. on the creator dashboard. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))
- GET itemconfiguration.roblox.com/v1/items/price-floor — Get the price floor. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))
- GET itemconfiguration.roblox.com/v1/permissions/action-allowed-for-item-type — Returns whether the authenticated user (or group on their behalf) may perform the given marketplace action for a specific asset, bundle, or look type. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))
- GET itemconfiguration.roblox.com/v1/permissions/groups — Returns a list of allowed groups for a given Roblox.ItemConfiguration.Api.Enums.MarketplaceAction. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))
- GET itemconfiguration.roblox.com/v1/permissions/item-types — Gets item types which the requested action can be performed on. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))
- POST catalog.roblox.com/v1/topic/get-topics — Gets topics for a populated request, or trending queries when the request has no topic inputs. Topics and queries are mutually exclusive in the response. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))
- GET catalog.roblox.com/v2/recommendations/{subject} — Generic recommendations endpoint for various catalog subjects - assets, bundles, user-inventory etc. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))
- GET catalog.roblox.com/v2/search/items/details — Search for catalog items. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))

### marketplace.item:write

This allows updating and delisting your Marketplace items, including their prices, sale schedules, display information, and folders.

- POST itemconfiguration.roblox.com/v1/avatar-item-updates/create-context — Mint an avatar item update context (parent operation) for an existing catalog item. Studio threads the returned operationId as the ParentOperationId of the staging asset upload. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))
- PATCH itemconfiguration.roblox.com/v1/collectibles/bulk-update — Updates some items in bulk. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))
- PATCH itemconfiguration.roblox.com/v1/collectibles/update-item-display-information — Update the display information of an item. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))
- PATCH itemconfiguration.roblox.com/v1/collectibles/{collectibleItemId} — Update product information about a published Collectible Item. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))
- DELETE itemconfiguration.roblox.com/v1/collectibles/{collectibleItemId}/sale-schedule — Cancel the collectible item's scheduled on/off sale time. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))
- POST itemconfiguration.roblox.com/v1/delist-item — Delists an item, permanently archiving it so it is no longer visible to any users on the marketplace. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))
- POST itemconfiguration.roblox.com/v1/folders — Creates a new folder. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))
- PATCH itemconfiguration.roblox.com/v1/folders/{folderId} — Updates folder details. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))
- DELETE itemconfiguration.roblox.com/v1/folders/{folderId} — Deletes a folder. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))
- POST itemconfiguration.roblox.com/v1/folders/{folderId}/items — Adds one or more items to a folder. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))
- DELETE itemconfiguration.roblox.com/v1/folders/{folderId}/items — Removes one or more items from a folder. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))

### memory-store:flush

Grants access to asynchronously flush all data structures in the universe.

**Target type:** `universe`

- POST /cloud/v2/universes/{universe_id}/memory-store:flush — Flush Memory Store ([Data and memory stores](/docs/en-us/cloud/reference/features/storage.md))

### memory-store:get

Grants access to read your memory store items.

**Target type:** `universe`

- GET /cloud/v2/universes/{universe_id}/memory-store/operations/{operation_id} — Get Memory Store Flush Operation ([Data and memory stores](/docs/en-us/cloud/reference/features/storage.md))

### memory-store.hash-map:read

Read data in hash maps in your experience's Memory Stores.

**Target type:** `universe`

- GET /cloud/v2/universes/{universe}/memory-store/hash-maps/{hash-map}/items — List Keys ([Data and memory stores](/docs/en-us/cloud/reference/features/storage.md))
- GET /cloud/v2/universes/{universe}/memory-store/hash-maps/{hash-map}/items/{item} — Get Memory Store Hash Map Item ([Data and memory stores](/docs/en-us/cloud/reference/features/storage.md))
- POST /cloud/v2/universes/{universe}/memory-store/hash-maps/{hash-map}/items:batchGet — Batch Get Memory Store Hash Map Items ([Data and memory stores](/docs/en-us/cloud/reference/features/storage.md))

### memory-store.hash-map:write

Create, update, and delete data in hash maps in your experience's Memory Stores.

**Target type:** `universe`

- POST /cloud/v2/universes/{universe}/memory-store/hash-maps/{hash-map}/items — Create Memory Store Hash Map Item ([Data and memory stores](/docs/en-us/cloud/reference/features/storage.md))
- PATCH /cloud/v2/universes/{universe}/memory-store/hash-maps/{hash-map}/items/{item} — Update Memory Store Hash Map Item ([Data and memory stores](/docs/en-us/cloud/reference/features/storage.md))
- DELETE /cloud/v2/universes/{universe}/memory-store/hash-maps/{hash-map}/items/{item} — Delete Memory Store Hash Map Item ([Data and memory stores](/docs/en-us/cloud/reference/features/storage.md))

### memory-store.queue:add

Grants access to create new queue items.

**Target type:** `universe`

- POST /cloud/v2/universes/{universe_id}/memory-store/queues/{queue_id}/items — Create Memory Store Queue Item ([Data and memory stores](/docs/en-us/cloud/reference/features/storage.md))

### memory-store.queue:dequeue

Grants access to read items at the front of the queue.

**Target type:** `universe`

- GET /cloud/v2/universes/{universe_id}/memory-store/queues/{queue_id}/items:read — Read Memory Store Queue Items ([Data and memory stores](/docs/en-us/cloud/reference/features/storage.md))

### memory-store.queue:discard

Grants access to discard read items from the front of the queue.

**Target type:** `universe`

- POST /cloud/v2/universes/{universe_id}/memory-store/queues/{queue_id}/items:discard — Discard Memory Store Queue Items ([Data and memory stores](/docs/en-us/cloud/reference/features/storage.md))

### memory-store.sorted-map:read

Grants access to read map items.

**Target type:** `universe`

- GET /cloud/v2/universes/{universe_id}/memory-store/sorted-maps/{sorted_map_id}/items — List Memory Store Sorted Map Items ([Data and memory stores](/docs/en-us/cloud/reference/features/storage.md))
- GET /cloud/v2/universes/{universe_id}/memory-store/sorted-maps/{sorted_map_id}/items/{item_id} — Get Memory Store Sorted Map Item ([Data and memory stores](/docs/en-us/cloud/reference/features/storage.md))

### memory-store.sorted-map:write

Grants access to create, update, and delete map items.

**Target type:** `universe`

- POST /cloud/v2/universes/{universe_id}/memory-store/sorted-maps/{sorted_map_id}/items — Create Memory Store Sorted Map Item ([Data and memory stores](/docs/en-us/cloud/reference/features/storage.md))
- PATCH /cloud/v2/universes/{universe_id}/memory-store/sorted-maps/{sorted_map_id}/items/{item_id} — Update Memory Store Sorted Map Item ([Data and memory stores](/docs/en-us/cloud/reference/features/storage.md))
- DELETE /cloud/v2/universes/{universe_id}/memory-store/sorted-maps/{sorted_map_id}/items/{item_id} — Delete Memory Store Sorted Map Item ([Data and memory stores](/docs/en-us/cloud/reference/features/storage.md))

### notification-report:write

Report experience notifications you've received

- POST /notifications/v1/report-notification — Reports a notification and removes it from the authenticated user's notification stream. ([Notifications](/docs/en-us/cloud/reference/features/notifications.md))

### openid

Requests an ID token and is required for the User Information endpoint. [OAuth 2.0 reference](/docs/en-us/cloud/auth/oauth2-reference.md#get-v1userinfo)

- GET /oauth/v1/userinfo

### profile

Use with `openid` to include more profile claims in the User Information response. [OAuth 2.0 reference](/docs/en-us/cloud/auth/oauth2-reference.md#get-v1userinfo)

- GET /oauth/v1/userinfo

### scope:read

View available Open Cloud scopes.

- GET /cloud-authentication/v1/scopes — Gets the current scope-centric (v2) configuration, mainly for the UI. ([Metadata](/docs/en-us/cloud/reference/features/metadata.md))
- GET /oauth/v1/scopes ([Metadata](/docs/en-us/cloud/reference/features/metadata.md))

### studio-evaluations:create

This permission allows you to submit an evaluation job and view the job result.

No endpoints documented for this scope.

### thumbnail:read

This allows you to read thumbnail information on your behalf.

- GET thumbnails.roblox.com/v1/assets-thumbnail-3d — Thumbnails assets. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))
- GET thumbnails.roblox.com/v1/users/avatar-3d — Get Avatar 3d object for a user ([Avatars (legacy)](/docs/en-us/cloud/reference/features/avatars-legacy.md))
- GET thumbnails.roblox.com/v1/users/outfit-3d — Get 3d object for an outfit ([Thumbnails (legacy)](/docs/en-us/cloud/reference/features/thumbnails-legacy.md))

### universe-datastores.control:create

Grants access to create data stores on your behalf.

**Target type:** `universe`

- POST /datastores/v1/universes/{universeId}/standard-datastores/datastore/entries/entry — Set entry. ([Data and memory stores (legacy)](/docs/en-us/cloud/reference/features/storage-legacy.md))
- POST /datastores/v1/universes/{universeId}/standard-datastores/datastore/entries/entry/increment — Increment entry ([Data and memory stores (legacy)](/docs/en-us/cloud/reference/features/storage-legacy.md))

### universe-datastores.control:delete

Grants access to delete data stores on your behalf.

**Target type:** `universe`

- DELETE /cloud/v2/universes/{universe_id}/data-stores/{data_store_id} — Delete Data Store ([Data and memory stores](/docs/en-us/cloud/reference/features/storage.md))
- POST /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}:undelete — Undelete Data Store ([Data and memory stores](/docs/en-us/cloud/reference/features/storage.md))

### universe-datastores.control:list

Grants access to read a list of data stores.

**Target type:** `universe`

- GET /cloud/v2/universes/{universe_id}/data-stores — List Data Stores ([Data and memory stores](/docs/en-us/cloud/reference/features/storage.md))
- GET /datastores/v1/universes/{universeId}/standard-datastores — List data stores in an experience ([Data and memory stores (legacy)](/docs/en-us/cloud/reference/features/storage-legacy.md))

### universe-datastores.control:snapshot

Grants access to take a snapshot of your data stores.

**Target type:** `universe`

- POST /cloud/v2/universes/{universe_id}/data-stores:snapshot — Snapshot Data Stores ([Data and memory stores](/docs/en-us/cloud/reference/features/storage.md))

### universe-datastores.objects:create

Grants access to create entries in your data stores.

**Target type:** `universe-datastore`

- POST /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/entries — Create Data Store Entry ([Data and memory stores](/docs/en-us/cloud/reference/features/storage.md))
- POST /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/entries/{entry_id}:increment — Increment Data Store Entry ([Data and memory stores](/docs/en-us/cloud/reference/features/storage.md))
- POST /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/scopes/{scope_id}/entries — Create Data Store Entry ([Data and memory stores](/docs/en-us/cloud/reference/features/storage.md))
- POST /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/scopes/{scope_id}/entries/{entry_id}:increment — Increment Data Store Entry ([Data and memory stores](/docs/en-us/cloud/reference/features/storage.md))
- POST /datastores/v1/universes/{universeId}/standard-datastores/datastore/entries/entry — Set entry. ([Data and memory stores (legacy)](/docs/en-us/cloud/reference/features/storage-legacy.md))
- POST /datastores/v1/universes/{universeId}/standard-datastores/datastore/entries/entry/increment — Increment entry ([Data and memory stores (legacy)](/docs/en-us/cloud/reference/features/storage-legacy.md))

### universe-datastores.objects:delete

Grants access to mark specified entries for deletion.

**Target type:** `universe-datastore`

- DELETE /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/entries/{entry_id} — Delete Data Store Entry ([Data and memory stores](/docs/en-us/cloud/reference/features/storage.md))
- DELETE /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/scopes/{scope_id}/entries/{entry_id} — Delete Data Store Entry ([Data and memory stores](/docs/en-us/cloud/reference/features/storage.md))
- DELETE /datastores/v1/universes/{universeId}/standard-datastores/datastore/entries/entry — Delete entry. ([Data and memory stores (legacy)](/docs/en-us/cloud/reference/features/storage-legacy.md))

### universe-datastores.objects:list

Grants access to list your data store's entries.

**Target type:** `universe-datastore`

- GET /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/entries — List Data Store Entries ([Data and memory stores](/docs/en-us/cloud/reference/features/storage.md))
- GET /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/scopes/{scope_id}/entries — List Data Store Entries ([Data and memory stores](/docs/en-us/cloud/reference/features/storage.md))
- GET /datastores/v1/universes/{universeId}/standard-datastores/datastore/entries — List entries ([Data and memory stores (legacy)](/docs/en-us/cloud/reference/features/storage-legacy.md))

### universe-datastores.objects:read

Grants access to read specified entries in your data stores.

**Target type:** `universe-datastore`

- GET /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/entries/{entry_id} — Get Data Store Entry ([Data and memory stores](/docs/en-us/cloud/reference/features/storage.md))
- GET /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/scopes/{scope_id}/entries/{entry_id} — Get Data Store Entry ([Data and memory stores](/docs/en-us/cloud/reference/features/storage.md))
- GET /datastores/v1/universes/{universeId}/standard-datastores/datastore/entries/entry — Get entry. ([Data and memory stores (legacy)](/docs/en-us/cloud/reference/features/storage-legacy.md))

### universe-datastores.objects:update

Grants access to update the value, attributes, and users of an entry.

**Target type:** `universe-datastore`

- PATCH /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/entries/{entry_id} — Update Data Store Entry ([Data and memory stores](/docs/en-us/cloud/reference/features/storage.md))
- POST /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/entries/{entry_id}:increment — Increment Data Store Entry ([Data and memory stores](/docs/en-us/cloud/reference/features/storage.md))
- PATCH /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/scopes/{scope_id}/entries/{entry_id} — Update Data Store Entry ([Data and memory stores](/docs/en-us/cloud/reference/features/storage.md))
- POST /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/scopes/{scope_id}/entries/{entry_id}:increment — Increment Data Store Entry ([Data and memory stores](/docs/en-us/cloud/reference/features/storage.md))
- POST /datastores/v1/universes/{universeId}/standard-datastores/datastore/entries/entry — Set entry. ([Data and memory stores (legacy)](/docs/en-us/cloud/reference/features/storage-legacy.md))
- POST /datastores/v1/universes/{universeId}/standard-datastores/datastore/entries/entry/increment — Increment entry ([Data and memory stores (legacy)](/docs/en-us/cloud/reference/features/storage-legacy.md))

### universe-datastores.versions:list

Grants access to list revisions for your data store's entries.

**Target type:** `universe-datastore`

- GET /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/entries/{entry_id}:listRevisions — List Data Store Entry Revisions ([Data and memory stores](/docs/en-us/cloud/reference/features/storage.md))
- GET /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/scopes/{scope_id}/entries/{entry_id}:listRevisions — List Data Store Entry Revisions ([Data and memory stores](/docs/en-us/cloud/reference/features/storage.md))
- GET /datastores/v1/universes/{universeId}/standard-datastores/datastore/entries/entry/versions — List entry versions ([Data and memory stores (legacy)](/docs/en-us/cloud/reference/features/storage-legacy.md))

### universe-datastores.versions:read

Grants access to read revisions of your data store's entries.

**Target type:** `universe-datastore`

- GET /datastores/v1/universes/{universeId}/standard-datastores/datastore/entries/entry/versions/version — Get entry version. ([Data and memory stores (legacy)](/docs/en-us/cloud/reference/features/storage-legacy.md))

### universe-messaging-service:publish

This grants the ability to publish messages on behalf of users.

**Target type:** `universe`

- POST /cloud/v2/universes/{universeId}:publishMessage — Publish Universe Message ([Universes](/docs/en-us/cloud/reference/features/universes.md))
- POST /messaging-service/v1/universes/{universeId}/topics/{topic} — Publish a cross-server message to a universe ([Universes (legacy)](/docs/en-us/cloud/reference/features/universes-legacy.md))

### universe-places:write

Grants access to publish new versions of experiences to Roblox.

**Target type:** `universe`

- PATCH /assets/v1/assets/{assetId} — Updates an asset with provided content and metadata. ([Assets](/docs/en-us/cloud/reference/features/assets.md))
- POST /assets/v1/assets/{assetId}/versions:rollback — Rollback an asset to a previous version. ([Assets](/docs/en-us/cloud/reference/features/assets.md))
- PATCH /assets/v1/assets/{assetId}:multipartUpload — Starts a multipart upload operation to update assets. ([Assets](/docs/en-us/cloud/reference/features/assets.md))
- GET /assets/v1/operations/{operationId} — Get the result of an asset creation or update. ([Assets](/docs/en-us/cloud/reference/features/assets.md))
- DELETE /assets/v1/operations/{operationId}:multipartUpload — Abort a multipart asset upload. ([Assets](/docs/en-us/cloud/reference/features/assets.md))
- POST /assets/v1/operations/{operationId}:multipartUploadChunkComplete — Records a chunk upload complete. ([Assets](/docs/en-us/cloud/reference/features/assets.md))
- POST /assets/v1/operations/{operationId}:multipartUploadComplete — Records a multipart upload complete and returns a URL to poll the status. ([Assets](/docs/en-us/cloud/reference/features/assets.md))
- POST /universes/v1/{universeId}/places/{placeId}/versions — Publish a Place ([Places](/docs/en-us/cloud/reference/features/places.md))

### universe:publish

Grants the ability to publish experiences.

**Target type:** `universe`

- PATCH /assets/v1/assets/{assetId} — Updates an asset with provided content and metadata. ([Assets](/docs/en-us/cloud/reference/features/assets.md))
- PATCH /assets/v1/assets/{assetId}:multipartUpload — Starts a multipart upload operation to update assets. ([Assets](/docs/en-us/cloud/reference/features/assets.md))
- GET /assets/v1/operations/{operationId} — Get the result of an asset creation or update. ([Assets](/docs/en-us/cloud/reference/features/assets.md))
- DELETE /assets/v1/operations/{operationId}:multipartUpload — Abort a multipart asset upload. ([Assets](/docs/en-us/cloud/reference/features/assets.md))
- POST /assets/v1/operations/{operationId}:multipartUploadChunkComplete — Records a chunk upload complete. ([Assets](/docs/en-us/cloud/reference/features/assets.md))
- POST /assets/v1/operations/{operationId}:multipartUploadComplete — Records a multipart upload complete and returns a URL to poll the status. ([Assets](/docs/en-us/cloud/reference/features/assets.md))

### universe:read

Grants the ability to read experience information.

**Target type:** `universe`

- GET /creator-configs-public-api/v1/configs/universes/{universeId}/repositories/{repository} — Gets published config values without metadata. ([Configs](/docs/en-us/cloud/reference/features/configs.md))
- GET /creator-configs-public-api/v1/configs/universes/{universeId}/repositories/{repository}/draft — Gets the current draft. ([Configs](/docs/en-us/cloud/reference/features/configs.md))
- GET /creator-configs-public-api/v1/configs/universes/{universeId}/repositories/{repository}/full — Gets full config with metadata. ([Configs](/docs/en-us/cloud/reference/features/configs.md))
- GET /creator-configs-public-api/v1/configs/universes/{universeId}/repositories/{repository}/revisions — Lists revision history. ([Configs](/docs/en-us/cloud/reference/features/configs.md))
- GET /creator-configs-public-api/v1/experimentation/universes/{universeId}/experiments — Lists experiments for a universe. ([Experiments](/docs/en-us/cloud/reference/features/experiments.md))
- GET /creator-configs-public-api/v1/experimentation/universes/{universeId}/experiments/{experimentId} — Gets an experiment by ID. ([Experiments](/docs/en-us/cloud/reference/features/experiments.md))
- GET /creator-configs-public-api/v1/experimentation/universes/{universeId}/experiments/{experimentId}/stats — Gets diagnostic stats for an experiment. ([Experiments](/docs/en-us/cloud/reference/features/experiments.md))
- POST /creator-configs-public-api/v1/experimentation/universes/{universeId}/experiments:calculateMde — Calculates the Minimum Detectable Effect (MDE) for a prospective experiment. ([Experiments](/docs/en-us/cloud/reference/features/experiments.md))
- GET /creator-configs-public-api/v1/experimentation/universes/{universeId}/operations/{operationId} — Gets the status of an experiment async operation. ([Experiments](/docs/en-us/cloud/reference/features/experiments.md))
- GET /server-management/v1/universes/{universeId}/places/{placeId}/game-servers/{jobId}/client-sessions/{sessionId}/logs — Lists client log entries emitted during a play session on a game server. ([Observability](/docs/en-us/cloud/reference/features/observability.md))
- GET /server-management/v1/universes/{universeId}/places/{placeId}/game-servers:filter-options — Gets available filter options for game servers. ([Observability](/docs/en-us/cloud/reference/features/observability.md))
- GET /server-management/v1/universes/{universeId}/places/{placeId}/versions/{versionNumber}/game-servers — Lists game servers for a specific place version. ([Observability](/docs/en-us/cloud/reference/features/observability.md))
- GET /server-management/v1/universes/{universeId}/places/{placeId}/versions/{versionNumber}/game-servers/{jobId}/logs — Lists game server logs for a specific server job id ([Observability](/docs/en-us/cloud/reference/features/observability.md))
- GET /server-management/v1/universes/{universeId}/restarts — List restart statuses for a universe. ([Observability](/docs/en-us/cloud/reference/features/observability.md))
- GET /server-management/v1/universes/{universeId}/restarts:forecast — Forecast the impact of restarting game servers for a universe. ([Observability](/docs/en-us/cloud/reference/features/observability.md))
- GET /universe-session-metadata-service/v1/universes/{universeId}/places — Returns the places of a universe that have play sessions, each with the versions that were played. ([Observability](/docs/en-us/cloud/reference/features/observability.md))
- POST /universe-session-metadata-service/v1/universes/{universeId}/play-sessions/query — Returns the play sessions of a universe that match the supplied filters, most recently started first. ([Observability](/docs/en-us/cloud/reference/features/observability.md))

### universe:write

Grants access to edit the authorized user's experiences.

**Target type:** `universe`

- PATCH /cloud/v2/universes/{universeId} — Update Universe ([Universes](/docs/en-us/cloud/reference/features/universes.md))
- POST /cloud/v2/universes/{universeId}:restartServers — Restart Universe Servers ([Universes](/docs/en-us/cloud/reference/features/universes.md))
- GET /cloud/v2/universes/{universe_id}/subscription-products/{subscription_product_id}/subscriptions/{subscription_id} — Get Subscription ([Universes](/docs/en-us/cloud/reference/features/universes.md))
- POST /cloud/v2/universes/{universe_id}:generateSpeechAsset — Generate Speech Asset ([Assets](/docs/en-us/cloud/reference/features/assets.md))
- POST /cloud/v2/universes/{universe_id}:translateText — Translate Text ([Generative AI](/docs/en-us/cloud/reference/features/generative-ai.md))
- PATCH /creator-configs-public-api/v1/configs/universes/{universeId}/repositories/{repository}/draft — Partially updates the draft. ([Configs](/docs/en-us/cloud/reference/features/configs.md))
- DELETE /creator-configs-public-api/v1/configs/universes/{universeId}/repositories/{repository}/draft — Resets (deletes) the current draft. ([Configs](/docs/en-us/cloud/reference/features/configs.md))
- PUT /creator-configs-public-api/v1/configs/universes/{universeId}/repositories/{repository}/draft:overwrite — Overwrites the entire draft with the request payload. ([Configs](/docs/en-us/cloud/reference/features/configs.md))
- POST /creator-configs-public-api/v1/configs/universes/{universeId}/repositories/{repository}/publish — Publishes draft changes. ([Configs](/docs/en-us/cloud/reference/features/configs.md))
- POST /creator-configs-public-api/v1/configs/universes/{universeId}/repositories/{repository}/revisions/{revisionId}/restore — Stages a revert to a previous revision. ([Configs](/docs/en-us/cloud/reference/features/configs.md))
- POST /creator-configs-public-api/v1/experimentation/universes/{universeId}/experiments — Creates a new experiment for a universe. ([Experiments](/docs/en-us/cloud/reference/features/experiments.md))
- PATCH /creator-configs-public-api/v1/experimentation/universes/{universeId}/experiments/{experimentId} — Updates an existing experiment. ([Experiments](/docs/en-us/cloud/reference/features/experiments.md))
- DELETE /creator-configs-public-api/v1/experimentation/universes/{universeId}/experiments/{experimentId} — Discards an experiment. ([Experiments](/docs/en-us/cloud/reference/features/experiments.md))
- POST /creator-configs-public-api/v1/experimentation/universes/{universeId}/experiments/{experimentId}:complete — Completes an experiment by stopping it and rolling out the requested variant. ([Experiments](/docs/en-us/cloud/reference/features/experiments.md))
- POST /creator-configs-public-api/v1/experimentation/universes/{universeId}/experiments/{experimentId}:schedule — Schedules an experiment to start at a future UTC time. ([Experiments](/docs/en-us/cloud/reference/features/experiments.md))
- POST /creator-configs-public-api/v1/experimentation/universes/{universeId}/experiments/{experimentId}:start — Starts an experiment immediately. ([Experiments](/docs/en-us/cloud/reference/features/experiments.md))
- POST /matchmaking-api/v1/game-instances/shutdown — Shutdown game instances. ([Matchmaking](/docs/en-us/cloud/reference/features/matchmaking.md))
- POST /server-management/v1/universes/{universeId}/restarts — Launch a game server restart for a universe. ([Observability](/docs/en-us/cloud/reference/features/observability.md))
- POST /universes/v1/universes/create — Creates an experience from a template place, owned by the caller or by a group. ([Universes](/docs/en-us/cloud/reference/features/universes.md))

### universe.analytics:read

Grants the ability to read game analytics.

**Target type:** `universe`

- POST /analytics-benchmark/v1/universes/{universeId}/benchmarks — Returns daily benchmark percentiles for a metric, comparing a universe against other experiences on Roblox. ([Analytics](/docs/en-us/cloud/reference/features/analytics.md))
- POST /analytics-query-api/v1/universes/{universeId}/dimension-values — Queries dimension values for a universe. ([Analytics](/docs/en-us/cloud/reference/features/analytics.md))
- POST /analytics-query-api/v1/universes/{universeId}/metrics — Queries time series metric data for a universe. ([Analytics](/docs/en-us/cloud/reference/features/analytics.md))
- GET /analytics-query-api/v1/universes/{universeId}/operations/dimension-values/{operationId} — Retrieves the result of a long-running dimension values operation. ([Analytics](/docs/en-us/cloud/reference/features/analytics.md))
- GET /analytics-query-api/v1/universes/{universeId}/operations/metrics/{operationId} — Retrieves the result of a long-running metrics query operation. ([Analytics](/docs/en-us/cloud/reference/features/analytics.md))
- GET /creator-recommended-events-api/v1/live-stats/universes/{universeId} — GetLiveEvents gets the most recent events of an event type for a universe. ([Analytics](/docs/en-us/cloud/reference/features/analytics.md))
- GET /log-attribute-http-service/v1/universe-regexes — Lists the universe regexes for a universe that have the given status. ([Analytics](/docs/en-us/cloud/reference/features/analytics.md))
- GET /notifications/v1/developer-analytics/get-notifs-analytics — Gets notification analytics for an experience over a date range. ([Analytics](/docs/en-us/cloud/reference/features/analytics.md))
- GET /universe-analytics-insights/v2/universes/{universeId}/insights ([Analytics](/docs/en-us/cloud/reference/features/analytics.md))
- GET /universe-analytics-insights/v2/universes/{universeId}/insights/benchmark-scorecard ([Analytics](/docs/en-us/cloud/reference/features/analytics.md))
- POST /universe-analytics-insights/v2/universes/{universeId}/insights/metrics-summary ([Analytics](/docs/en-us/cloud/reference/features/analytics.md))
- GET /universe-analytics-insights/v2/universes/{universeId}/insights/{id}/detail — Returns detailed data for one insight. ([Analytics](/docs/en-us/cloud/reference/features/analytics.md))
- GET /universe-performance-raqi/v1/events/logging/universe/{universeId}/log-details — Get logs based on message hash ids, keywords, placeVersions, start/end time. ([Analytics](/docs/en-us/cloud/reference/features/analytics.md))

### universe.analytics:write

Grants the ability to write resources related to game analytics.

**Target type:** `universe`

- POST /log-attribute-http-service/v1/universe-regexes — Creates a universe regex for a universe. ([Analytics](/docs/en-us/cloud/reference/features/analytics.md))
- PUT /log-attribute-http-service/v1/universe-regexes/{id} — Updates the pattern, output, and operation of a universe regex. ([Analytics](/docs/en-us/cloud/reference/features/analytics.md))
- DELETE /log-attribute-http-service/v1/universe-regexes/{id} — Deletes a universe regex. ([Analytics](/docs/en-us/cloud/reference/features/analytics.md))
- PUT /log-attribute-http-service/v1/universe-regexes/{id}/ignore — Marks an auto-generated universe regex as ignored. ([Analytics](/docs/en-us/cloud/reference/features/analytics.md))
- PUT /log-attribute-http-service/v1/universe-regexes/{id}/reorder — Moves a universe regex to a new position among the regexes with the same status. ([Analytics](/docs/en-us/cloud/reference/features/analytics.md))
- POST /universe-analytics-insights/v2/universes/{universeId}/insights/snooze ([Analytics](/docs/en-us/cloud/reference/features/analytics.md))

### universe.analytics.alert:read

Grants the ability to read analytics alerts.

**Target type:** `universe`

- GET /analytics-alert-control-plane/v1/resource/{resourceType}/id/{resourceId}/alerts — Returns the alert configurations for a resource. Optionally filter by alert IDs, firing status, severity, or metric name. ([Analytics](/docs/en-us/cloud/reference/features/analytics.md))
- GET /analytics-alert-control-plane/v1/resource/{resourceType}/id/{resourceId}/alerts/incidents — Returns alert incidents for a resource whose active window overlaps the specified time range. An incident is included if it was open at any point between `startTime` and `endTime`. ([Analytics](/docs/en-us/cloud/reference/features/analytics.md))

### universe.analytics.alert:write

Grants the ability to create or modify analytics alerts.

**Target type:** `universe`

- POST /analytics-alert-control-plane/v1/resource/{resourceType}/id/{resourceId}/alerts — Creates a new alert configuration for a resource. ([Analytics](/docs/en-us/cloud/reference/features/analytics.md))
- PATCH /analytics-alert-control-plane/v1/resource/{resourceType}/id/{resourceId}/alerts/{alertId} — Updates an existing alert configuration. Only the fields included in the request body are changed; omitted fields retain their current values. ([Analytics](/docs/en-us/cloud/reference/features/analytics.md))
- DELETE /analytics-alert-control-plane/v1/resource/{resourceType}/id/{resourceId}/alerts/{alertId} — Deletes an alert configuration. This action is irreversible. ([Analytics](/docs/en-us/cloud/reference/features/analytics.md))

### universe.analytics.dashboard:read

Grants the ability to read custom analytics dashboards.

**Target type:** `universe`

- GET /analytics-custom-dashboards/v1/universes/{universeId}/custom-dashboards — Lists dashboard metadata for a universe. ([Analytics](/docs/en-us/cloud/reference/features/analytics.md))
- GET /analytics-custom-dashboards/v1/universes/{universeId}/custom-dashboards/capabilities — Gets the latest published dashboard snapshot. ([Analytics](/docs/en-us/cloud/reference/features/analytics.md))
- GET /analytics-custom-dashboards/v1/universes/{universeId}/custom-dashboards/pinned — Gets the latest published dashboard snapshot. ([Analytics](/docs/en-us/cloud/reference/features/analytics.md))
- GET /analytics-custom-dashboards/v1/universes/{universeId}/custom-dashboards/{dashboardId} — Gets the latest published dashboard snapshot. ([Analytics](/docs/en-us/cloud/reference/features/analytics.md))

### universe.analytics.dashboard:write

Grants the ability to create or modify custom analytics dashboards.

**Target type:** `universe`

- POST /analytics-custom-dashboards/v1/universes/{universeId}/custom-dashboard-documents/validate — Validates a candidate dashboard document. ([Analytics](/docs/en-us/cloud/reference/features/analytics.md))
- POST /analytics-custom-dashboards/v1/universes/{universeId}/custom-dashboards — Creates a dashboard. ([Analytics](/docs/en-us/cloud/reference/features/analytics.md))
- POST /analytics-custom-dashboards/v1/universes/{universeId}/custom-dashboards/{dashboardId}/delete — Deletes a dashboard. ([Analytics](/docs/en-us/cloud/reference/features/analytics.md))
- PATCH /analytics-custom-dashboards/v1/universes/{universeId}/custom-dashboards/{dashboardId}/metadata — Updates dashboard metadata. ([Analytics](/docs/en-us/cloud/reference/features/analytics.md))
- POST /analytics-custom-dashboards/v1/universes/{universeId}/custom-dashboards/{dashboardId}/publish — Publishes a caller-provided dashboard document. ([Analytics](/docs/en-us/cloud/reference/features/analytics.md))

### universe.event:read

Grants the ability to read a game's events.

**Target type:** `universe`

- GET /virtual-events/v3/game-events/{eventId} — Get a single game event by ID. Use `?fields=` to request a subset of fields; unknown field names return 400. ([Game Events](/docs/en-us/cloud/reference/features/virtual-events.md))
- GET /virtual-events/v3/universes/{universeId}/game-events — List game events under a universe. Use `?fields=` to trim the response payload. Response is always 200 (empty list for unknown universe). ([Game Events](/docs/en-us/cloud/reference/features/virtual-events.md))

### universe.event:write

Grants ability to edit game's events

**Target type:** `universe`

- PATCH /virtual-events/v3/game-events/{eventId} — Partially update a game event. Only fields present in the request body are changed; omitted or null fields are left unchanged. Empty body is a no-op and returns the current game event resource. ([Game Events](/docs/en-us/cloud/reference/features/virtual-events.md))
- DELETE /virtual-events/v3/game-events/{eventId} — Permanently delete an existing game event. Returns 204 No Content on success. Permission is enforced via an explicit pre-check: callers that can read but not edit receive 403; callers that cannot read receive 404. ([Game Events](/docs/en-us/cloud/reference/features/virtual-events.md))
- POST /virtual-events/v3/universes/{universeId}/game-events — Create a new game event. Returns the full resource on success. ([Game Events](/docs/en-us/cloud/reference/features/virtual-events.md))

### universe.following:write

Unfollow experiences to stop receiving their notifications

- POST /notifications/v1/experience-notifications/unfollow — Unfollows an experience for the authenticated user. ([Interactions](/docs/en-us/cloud/reference/features/interactions.md))

### universe.localization:read

View an experience's localization settings and translations

**Target type:** `universe`

- GET gameinternationalization.roblox.com/v1/automatic-translation/games/{gameId}/feature-status — Checks if automatic translation can be enabled for a game. The user must still have proper permissions for the game to get this info. ([Localization (legacy)](/docs/en-us/cloud/reference/features/localization-legacy.md))
- GET gameinternationalization.roblox.com/v1/automatic-translation/games/{gameId}/quota — Returns the automatic translation quota info for a game. The user must still have proper permissions for the game to get this info. ([Localization (legacy)](/docs/en-us/cloud/reference/features/localization-legacy.md))
- GET gameinternationalization.roblox.com/v1/automatic-translation/languages/{languageCode}/target-languages — Checks if the requested target languages are allowed for automatic translation based on the source language. If there are no requested target languages, then all allowed target languages for the source language will be returned. ([Localization (legacy)](/docs/en-us/cloud/reference/features/localization-legacy.md))
- GET translationroles.roblox.com/v1/game-localization-roles/games/{gameId}/current-user/roles — Retrieves the list of roles granted to current logged-in user ([Localization (legacy)](/docs/en-us/cloud/reference/features/localization-legacy.md))
- GET translationroles.roblox.com/v1/game-localization-roles/games/{gameId}/roles/{role}/assignees — Gets list of users assigned a specific role in a game. ([Localization (legacy)](/docs/en-us/cloud/reference/features/localization-legacy.md))
- GET translationroles.roblox.com/v1/game-localization-roles/roles/{role}/current-user — Gets the list of games and associated role assignment info for the requested user and role. ([Localization (legacy)](/docs/en-us/cloud/reference/features/localization-legacy.md))
- GET gameinternationalization.roblox.com/v1/game-localization-status/translation-counts-for-language-or-locale — Gets the language translation counts for the specified table. The languages to retrieve must be provided. ([Localization (legacy)](/docs/en-us/cloud/reference/features/localization-legacy.md))
- GET gameinternationalization.roblox.com/v1/game-localization-status/{gameId}/translation-counts — Gets the language translation counts for all languages of a game ([Localization (legacy)](/docs/en-us/cloud/reference/features/localization-legacy.md))
- GET gameinternationalization.roblox.com/v1/game-thumbnails/games/{gameId}/images — Get the localized image ids in all languages for a game. ([Localization (legacy)](/docs/en-us/cloud/reference/features/localization-legacy.md))
- GET localizationtables.roblox.com/v1/localization-table/tables/{tableId}/asset-entries — Gets a page of asset (image) entries for the specified table, along with the table's per-locale asset translations. ([Localization (legacy)](/docs/en-us/cloud/reference/features/localization-legacy.md))
- POST localizationtables.roblox.com/v1/localization-table/tables/{tableId}/entries/translation-feedback — Gets the translation feedback for each entry passed in. ([Localization (legacy)](/docs/en-us/cloud/reference/features/localization-legacy.md))
- GET gameinternationalization.roblox.com/v1/name-description/games/{gameId} — Gets a game's name and description in all supported languages ([Localization (legacy)](/docs/en-us/cloud/reference/features/localization-legacy.md))
- GET gameinternationalization.roblox.com/v1/source-language/games/{gameId} — Gets the source language of a game ([Localization (legacy)](/docs/en-us/cloud/reference/features/localization-legacy.md))
- GET gameinternationalization.roblox.com/v1/source-language/games/{gameId}/language-with-locales — Gets the source language of a game ([Localization (legacy)](/docs/en-us/cloud/reference/features/localization-legacy.md))
- GET gameinternationalization.roblox.com/v1/supported-languages/games/{gameId} — Get the supported languages for a game. ([Localization (legacy)](/docs/en-us/cloud/reference/features/localization-legacy.md))
- GET gameinternationalization.roblox.com/v1/supported-languages/games/{gameId}/in-experience-language-selection — Get the user's in-experience language selector languages for a game. ([Localization (legacy)](/docs/en-us/cloud/reference/features/localization-legacy.md))
- GET gameinternationalization.roblox.com/v1/translation-analytics/games/{gameId}/download-translation-analytics-report — Download translation analytics report after the report is ready ([Localization (legacy)](/docs/en-us/cloud/reference/features/localization-legacy.md))
- GET gameinternationalization.roblox.com/v1/user-localization-settings/player-choice/{universeId} — Get user player choice settings for universe. ([Localization (legacy)](/docs/en-us/cloud/reference/features/localization-legacy.md))
- GET gameinternationalization.roblox.com/v1/user-localization-settings/universe/{universeId} — Get user localization settings for universe. ([Localization (legacy)](/docs/en-us/cloud/reference/features/localization-legacy.md))
- GET gameinternationalization.roblox.com/v2/supported-languages/games/{gameId} — Get the supported languages for a game. ([Universes (legacy)](/docs/en-us/cloud/reference/features/universes-legacy.md))

### universe.localization:write

Update an experience's localization settings and translations

**Target type:** `universe`

- POST localizationtables.roblox.com/v1/auto-localization-table/games/{gameId}/assets-generation-request — Generates localization asset of a game. ([Localization (legacy)](/docs/en-us/cloud/reference/features/localization-legacy.md))
- POST localizationtables.roblox.com/v1/auto-localization-table/games/{gameId}/auto-scrape-cleanup-request — Enqueues an event to flush the auto scraped entries which doesn't have translations. ([Localization (legacy)](/docs/en-us/cloud/reference/features/localization-legacy.md))
- PATCH localizationtables.roblox.com/v1/auto-localization-table/games/{gameId}/ingestion — Ingests entries for auto localization. Needs to be an authorized user. ([Localization (legacy)](/docs/en-us/cloud/reference/features/localization-legacy.md))
- PATCH localizationtables.roblox.com/v1/autolocalization/games/{gameId}/autolocalizationtable — Sets the auto-localization table for a game ([Localization (legacy)](/docs/en-us/cloud/reference/features/localization-legacy.md))
- PATCH translationroles.roblox.com/v1/game-localization-roles/games/{gameId} — Assigns or revokes a role ([Localization (legacy)](/docs/en-us/cloud/reference/features/localization-legacy.md))
- POST localizationtables.roblox.com/v1/localization-table/tables — Creates a Localization Table with the given data. Note that this endpoint simply creates a table and does not associate it with any universe, so if intending to use this to create tables usable in experience more setup will be needed to grant those experiences access. ([Localization (legacy)](/docs/en-us/cloud/reference/features/localization-legacy.md))
- POST gameinternationalization.roblox.com/v1/translation-analytics/games/{gameId}/request-translation-analytics-report — Request translation analytics report to be generated ([Localization (legacy)](/docs/en-us/cloud/reference/features/localization-legacy.md))
- POST gameinternationalization.roblox.com/v1/user-localization-settings/universe/{universeId} — Set user localization settings for universe. ([Localization (legacy)](/docs/en-us/cloud/reference/features/localization-legacy.md))

### universe.matchmaking-configuration:read

Read an experience's matchmaking configurations, including scoring configurations, the places using them, and player and server attribute definitions.

**Target type:** `universe`

- GET /matchmaking-api/v1/matchmaking/player-attributes/{universeId} — List all PlayerAttributeDefinitions of a universe. ([Matchmaking](/docs/en-us/cloud/reference/features/matchmaking.md))
- GET /matchmaking-api/v1/matchmaking/scoring-configuration/default-weights — Gets the default weights for matchmaking scoring signals. ([Matchmaking](/docs/en-us/cloud/reference/features/matchmaking.md))
- GET /matchmaking-api/v1/matchmaking/scoring-configuration/generate-mock-servers — Generates mock servers with random matchmaking signal values. ([Matchmaking](/docs/en-us/cloud/reference/features/matchmaking.md))
- GET /matchmaking-api/v1/matchmaking/scoring-configuration/{scoringConfigurationId} — Updates a matchmaking scoring configuration. ([Matchmaking](/docs/en-us/cloud/reference/features/matchmaking.md))
- GET /matchmaking-api/v1/matchmaking/scoring-configurations/{universeId} — List all matchmaking scoring configurations for a universe. ([Matchmaking](/docs/en-us/cloud/reference/features/matchmaking.md))
- GET /matchmaking-api/v1/matchmaking/scoring-configurations/{universeId}/places — List all places with a matchmaking scoring configuration for a universe. ([Matchmaking](/docs/en-us/cloud/reference/features/matchmaking.md))
- GET /matchmaking-api/v1/matchmaking/server-attributes/{universeId} — List all ServerAttributeDefinitions of a universe. ([Matchmaking](/docs/en-us/cloud/reference/features/matchmaking.md))
- GET /matchmaking-api/v1/matchmaking/universe/{universeId}/feature-flags — Gets feature flags for a customized matchmaking for a given universe. ([Matchmaking](/docs/en-us/cloud/reference/features/matchmaking.md))

### universe.matchmaking-configuration:write

Create, update, and delete an experience's matchmaking configurations, and set or remove a place's scoring configuration.

**Target type:** `universe`

- POST /matchmaking-api/v1/matchmaking/player-attribute — Create a PlayerAttributeDefinition. ([Matchmaking](/docs/en-us/cloud/reference/features/matchmaking.md))
- PATCH /matchmaking-api/v1/matchmaking/player-attribute/{attributeId} — Update the PlayerAttributeDefinition specified by attributeId. ([Matchmaking](/docs/en-us/cloud/reference/features/matchmaking.md))
- DELETE /matchmaking-api/v1/matchmaking/player-attribute/{attributeId} — Delete the PlayerAttributeDefinition specified by attributeId. ([Matchmaking](/docs/en-us/cloud/reference/features/matchmaking.md))
- POST /matchmaking-api/v1/matchmaking/scoring-configuration — Creates a matchmaking scoring configuration. ([Matchmaking](/docs/en-us/cloud/reference/features/matchmaking.md))
- POST /matchmaking-api/v1/matchmaking/scoring-configuration/place — Sets a matchmaking scoring configuration for a place. ([Matchmaking](/docs/en-us/cloud/reference/features/matchmaking.md))
- DELETE /matchmaking-api/v1/matchmaking/scoring-configuration/place/{placeId} — Removes the matchmaking scoring configuration for a place. ([Matchmaking](/docs/en-us/cloud/reference/features/matchmaking.md))
- PATCH /matchmaking-api/v1/matchmaking/scoring-configuration/{scoringConfigurationId} — Updates a matchmaking scoring configuration. ([Matchmaking](/docs/en-us/cloud/reference/features/matchmaking.md))
- DELETE /matchmaking-api/v1/matchmaking/scoring-configuration/{scoringConfigurationId} — Deletes a matchmaking scoring configuration. ([Matchmaking](/docs/en-us/cloud/reference/features/matchmaking.md))
- POST /matchmaking-api/v1/matchmaking/scoring-configuration/{scoringConfigurationId}/signals — Creates a matchmaking scoring configuration signal. ([Matchmaking](/docs/en-us/cloud/reference/features/matchmaking.md))
- PATCH /matchmaking-api/v1/matchmaking/scoring-configuration/{scoringConfigurationId}/signals/{signalName} — Updates a matchmaking scoring configuration signal. ([Matchmaking](/docs/en-us/cloud/reference/features/matchmaking.md))
- DELETE /matchmaking-api/v1/matchmaking/scoring-configuration/{scoringConfigurationId}/signals/{signalName} — Deletes a matchmaking scoring configuration custom signal. ([Matchmaking](/docs/en-us/cloud/reference/features/matchmaking.md))
- POST /matchmaking-api/v1/matchmaking/server-attribute — Create a ServerAttributeDefinition. ([Matchmaking](/docs/en-us/cloud/reference/features/matchmaking.md))
- PATCH /matchmaking-api/v1/matchmaking/server-attribute/{attributeId} — Update the ServerAttributeDefinition specified by attributeId. ([Matchmaking](/docs/en-us/cloud/reference/features/matchmaking.md))
- DELETE /matchmaking-api/v1/matchmaking/server-attribute/{attributeId} — Delete the ServerAttributeDefinition specified by attributeId. ([Matchmaking](/docs/en-us/cloud/reference/features/matchmaking.md))

### universe.notification-string:read

View an experience's notification strings

**Target type:** `universe`

- GET /notifications/v1/developer-configuration/experience-notification — Gets a notification string by ID. ([Notifications](/docs/en-us/cloud/reference/features/notifications.md))
- GET /notifications/v1/developer-configuration/experience-notifications-list — Lists the notification strings for an experience. ([Notifications](/docs/en-us/cloud/reference/features/notifications.md))

### universe.notification-string:write

Create, update, and archive an experience's notification strings

**Target type:** `universe`

- POST /notifications/v1/developer-configuration/archive-notification — Archives a notification string. ([Notifications](/docs/en-us/cloud/reference/features/notifications.md))
- POST /notifications/v1/developer-configuration/create-notification — Creates a notification string for an experience. ([Notifications](/docs/en-us/cloud/reference/features/notifications.md))
- POST /notifications/v1/developer-configuration/update-notification — Updates the name or content of a notification string. ([Notifications](/docs/en-us/cloud/reference/features/notifications.md))

### universe.ordered-data-store.scope.entry:read

Grants access to list entries from an ordered data store.

**Target type:** `universe`

- GET /cloud/v2/universes/{universe_id}/ordered-data-stores/{ordered_data_store_id}/scopes/{scope_id}/entries — List Ordered Data Store Entries ([Data and memory stores](/docs/en-us/cloud/reference/features/storage.md))
- GET /cloud/v2/universes/{universe_id}/ordered-data-stores/{ordered_data_store_id}/scopes/{scope_id}/entries/{entry_id} — Get Ordered Data Store Entry ([Data and memory stores](/docs/en-us/cloud/reference/features/storage.md))
- GET /ordered-data-stores/v1/universes/{universeId}/orderedDataStores/{orderedDataStore}/scopes/{scope}/entries — List Ordered Data Store Entries ([Data and memory stores (legacy)](/docs/en-us/cloud/reference/features/storage-legacy.md))
- GET /ordered-data-stores/v1/universes/{universeId}/orderedDataStores/{orderedDataStore}/scopes/{scope}/entries/{entry} — Get Ordered Data Store Entry ([Data and memory stores (legacy)](/docs/en-us/cloud/reference/features/storage-legacy.md))

### universe.ordered-data-store.scope.entry:write

Grants access to create entries in an ordered data store.

**Target type:** `universe`

- POST /cloud/v2/universes/{universe_id}/ordered-data-stores/{ordered_data_store_id}/scopes/{scope_id}/entries — Create Ordered Data Store Entry ([Data and memory stores](/docs/en-us/cloud/reference/features/storage.md))
- PATCH /cloud/v2/universes/{universe_id}/ordered-data-stores/{ordered_data_store_id}/scopes/{scope_id}/entries/{entry_id} — Update Ordered Data Store Entry ([Data and memory stores](/docs/en-us/cloud/reference/features/storage.md))
- DELETE /cloud/v2/universes/{universe_id}/ordered-data-stores/{ordered_data_store_id}/scopes/{scope_id}/entries/{entry_id} — Delete Ordered Data Store Entry ([Data and memory stores](/docs/en-us/cloud/reference/features/storage.md))
- POST /cloud/v2/universes/{universe_id}/ordered-data-stores/{ordered_data_store_id}/scopes/{scope_id}/entries/{entry_id}:increment — Increment Ordered Data Store Entry ([Data and memory stores](/docs/en-us/cloud/reference/features/storage.md))
- POST /ordered-data-stores/v1/universes/{universeId}/orderedDataStores/{orderedDataStore}/scopes/{scope}/entries — Create Ordered Data Store Entry ([Data and memory stores (legacy)](/docs/en-us/cloud/reference/features/storage-legacy.md))
- PATCH /ordered-data-stores/v1/universes/{universeId}/orderedDataStores/{orderedDataStore}/scopes/{scope}/entries/{entry} — Update Ordered Data Store Entry ([Data and memory stores (legacy)](/docs/en-us/cloud/reference/features/storage-legacy.md))
- DELETE /ordered-data-stores/v1/universes/{universeId}/orderedDataStores/{orderedDataStore}/scopes/{scope}/entries/{entry} — Delete Ordered Data Store Entry ([Data and memory stores (legacy)](/docs/en-us/cloud/reference/features/storage-legacy.md))
- POST /ordered-data-stores/v1/universes/{universeId}/orderedDataStores/{orderedDataStore}/scopes/{scope}/entries/{entry}:increment — Increment Ordered Data Store Entry ([Data and memory stores (legacy)](/docs/en-us/cloud/reference/features/storage-legacy.md))

### universe.place:read

Grants the ability to read place information.

**Target type:** `universe`

- POST /place-annotations-service/v1/get-channel-preference ([Team Create](/docs/en-us/cloud/reference/features/team-create.md))
- POST /place-annotations-service/v1/get-place-preference ([Team Create](/docs/en-us/cloud/reference/features/team-create.md))
- GET /place-version-history-api/v1/{placeId}/contributors — Endpoint used to fetch all previous contributors of a place. ([Places](/docs/en-us/cloud/reference/features/places.md))
- GET /place-version-history-api/v1/{placeId}/history — Endpoint used to get place versions, using various filters ([Places](/docs/en-us/cloud/reference/features/places.md))

### universe.place:write

Grants the ability to edit place information.

**Target type:** `universe`

- PATCH /cloud/v2/universes/{universeId}/places/{placeId} — Update Place ([Places](/docs/en-us/cloud/reference/features/places.md))
- POST /place-annotations-service/v1/channel-preference ([Team Create](/docs/en-us/cloud/reference/features/team-create.md))
- POST /place-annotations-service/v1/place-preference ([Team Create](/docs/en-us/cloud/reference/features/team-create.md))
- POST /place-version-history-api/v1/{placeId}/version/{version}/notes — Endpoint used to modify the notes of a particular version for a place. ([Places](/docs/en-us/cloud/reference/features/places.md))
- POST /universes/v1/user/universes/{universeId}/places — Creates a place in an experience by copying a template place. ([Places](/docs/en-us/cloud/reference/features/places.md))

### universe.place.instance:read

Allows you to view an instance's property data.

**Target type:** `universe`

- GET /cloud/v2/universes/{universe_id}/places/{place_id}/instances/{instance_id} — Get Instance ([Places](/docs/en-us/cloud/reference/features/places.md))
- GET /cloud/v2/universes/{universe_id}/places/{place_id}/instances/{instance_id}:listChildren — List Instance Children ([Places](/docs/en-us/cloud/reference/features/places.md))

### universe.place.instance:write

Allows you to modify the property data of instances (currently only supports Scripts).

**Target type:** `universe`

- PATCH /cloud/v2/universes/{universe_id}/places/{place_id}/instances/{instance_id} — Update Instance ([Places](/docs/en-us/cloud/reference/features/places.md))

### universe.place.luau-execution-session:read

Allows you to view the status, logs, and results of Luau execution tasks for the associated place.

**Target type:** `universe`

- GET /cloud/v2/universes/{universe_id}/places/{place_id}/versions/{version_id}/luau-execution-sessions/{luau_execution_session_id}/tasks/{task_id} — Get Luau Execution Session Task ([Luau Execution](/docs/en-us/cloud/reference/features/luau-execution.md))
- GET /cloud/v2/universes/{universe_id}/places/{place_id}/versions/{version_id}/luau-execution-sessions/{luau_execution_session_id}/tasks/{task_id}/logs — List Luau Execution Session Task Logs ([Luau Execution](/docs/en-us/cloud/reference/features/luau-execution.md))

### universe.place.luau-execution-session:write

Allows you to create new Luau execution tasks for the associated place.

**Target type:** `universe`

- POST /cloud/v2/universes/{universe_id}/luau-execution-session-task-binary-inputs — Create Luau Execution Session Task Binary Input ([Luau Execution](/docs/en-us/cloud/reference/features/luau-execution.md))
- POST /cloud/v2/universes/{universe_id}/places/{place_id}/luau-execution-session-tasks — Create Luau Execution Session Task ([Luau Execution](/docs/en-us/cloud/reference/features/luau-execution.md))
- POST /cloud/v2/universes/{universe_id}/places/{place_id}/versions/{version_id}/luau-execution-session-tasks — Create Luau Execution Session Task ([Luau Execution](/docs/en-us/cloud/reference/features/luau-execution.md))
- GET /cloud/v2/universes/{universe_id}/places/{place_id}/versions/{version_id}/luau-execution-sessions/{luau_execution_session_id}/tasks/{task_id} — Get Luau Execution Session Task ([Luau Execution](/docs/en-us/cloud/reference/features/luau-execution.md))
- GET /cloud/v2/universes/{universe_id}/places/{place_id}/versions/{version_id}/luau-execution-sessions/{luau_execution_session_id}/tasks/{task_id}/logs — List Luau Execution Session Task Logs ([Luau Execution](/docs/en-us/cloud/reference/features/luau-execution.md))

### universe.secret:read

This allows listing secrets associated with your experience.

**Target type:** `universe`

- GET /cloud/v2/universes/{universeId}/secrets — List Secrets ([Universes](/docs/en-us/cloud/reference/features/universes.md))
- GET /cloud/v2/universes/{universeId}/secrets/public-key — Get Public Key ([Universes](/docs/en-us/cloud/reference/features/universes.md))

### universe.secret:write

This allows creating and updating secrets associated with your experience.

**Target type:** `universe`

- POST /cloud/v2/universes/{universeId}/secrets — Create Secret ([Universes](/docs/en-us/cloud/reference/features/universes.md))
- PATCH /cloud/v2/universes/{universeId}/secrets/{secretId} — Update Secret ([Universes](/docs/en-us/cloud/reference/features/universes.md))
- DELETE /cloud/v2/universes/{universeId}/secrets/{secretId} — Delete Secret ([Universes](/docs/en-us/cloud/reference/features/universes.md))

### universe.subscription-product.subscription:read

Grants access to read about your subscription products.

- GET /cloud/v2/universes/{universe_id}/subscription-products/{subscription_product_id}/subscriptions/{subscription_id} — Get Subscription ([Universes](/docs/en-us/cloud/reference/features/universes.md))

### universe.thumbnail:read

This allows you to read thumbnails and thumbnail personalization settings for your experiences.

**Target type:** `universe`

- GET /thumbnail-personalization-api/v1/universes/{universeId}/personalization — Gets a page of thumbnail personalization configurations for a universe. ([Thumbnail Personalization](/docs/en-us/cloud/reference/features/thumbnail-personalization.md))
- GET /thumbnail-personalization-api/v1/universes/{universeId}/thumbnails — Gets a page of homepage thumbnails for a universe. ([Thumbnail Personalization](/docs/en-us/cloud/reference/features/thumbnail-personalization.md))
- GET /thumbnail-personalization-api/v1/universes/{universeId}/thumbnails/uploads/status — Gets the processing status of homepage thumbnail upload operations. ([Thumbnail Personalization](/docs/en-us/cloud/reference/features/thumbnail-personalization.md))

### universe.thumbnail:write

This allows you to upload and delete thumbnails and manage thumbnail personalization settings for your experiences.

**Target type:** `universe`

- POST /thumbnail-personalization-api/v1/universes/{universeId}/personalization/create — Creates a new active thumbnail personalization configuration for a universe. This deactivates the current active configuration, and the new configuration starts its own statistics. ([Thumbnail Personalization](/docs/en-us/cloud/reference/features/thumbnail-personalization.md))
- POST /thumbnail-personalization-api/v1/universes/{universeId}/personalization/update — Replaces the homepage thumbnails in an active personalization configuration without changing its identifier or existing statistics. ([Thumbnail Personalization](/docs/en-us/cloud/reference/features/thumbnail-personalization.md))
- DELETE /thumbnail-personalization-api/v1/universes/{universeId}/thumbnails — Deletes homepage thumbnails from a universe. ([Thumbnail Personalization](/docs/en-us/cloud/reference/features/thumbnail-personalization.md))
- POST /thumbnail-personalization-api/v1/universes/{universeId}/thumbnails/uploads — Uploads one or more images to create homepage thumbnails for a universe. ([Thumbnail Personalization](/docs/en-us/cloud/reference/features/thumbnail-personalization.md))

### universe.user-restriction:read

Allows you to view user restrictions in the experience.

**Target type:** `universe`

- GET /cloud/v2/universes/{universe_id}/places/{place_id}/user-restrictions — List User Restrictions ([Bans and blocks](/docs/en-us/cloud/reference/features/bans-and-blocks.md))
- GET /cloud/v2/universes/{universe_id}/places/{place_id}/user-restrictions/{user_restriction_id} — Get User Restriction ([Bans and blocks](/docs/en-us/cloud/reference/features/bans-and-blocks.md))
- GET /cloud/v2/universes/{universe_id}/user-restrictions — List User Restrictions ([Bans and blocks](/docs/en-us/cloud/reference/features/bans-and-blocks.md))
- GET /cloud/v2/universes/{universe_id}/user-restrictions/{user_restriction_id} — Get User Restriction ([Bans and blocks](/docs/en-us/cloud/reference/features/bans-and-blocks.md))
- GET /cloud/v2/universes/{universe_id}/user-restrictions:listLogs — List User Restriction Logs ([Bans and blocks](/docs/en-us/cloud/reference/features/bans-and-blocks.md))

### universe.user-restriction:write

Allows you to edit user restrictions in the experience.

**Target type:** `universe`

- PATCH /cloud/v2/universes/{universe_id}/places/{place_id}/user-restrictions/{user_restriction_id} — Update User Restriction ([Bans and blocks](/docs/en-us/cloud/reference/features/bans-and-blocks.md))
- PATCH /cloud/v2/universes/{universe_id}/user-restrictions/{user_restriction_id} — Update User Restriction ([Bans and blocks](/docs/en-us/cloud/reference/features/bans-and-blocks.md))

### user.advanced:read

Grants the ability to read the authorized user's premium and verified status.

- GET /cloud/v2/users/{user_id} — Get User ([Users](/docs/en-us/cloud/reference/features/users.md))

### user.creator-notification:read

Read a user's Creator Hub and Studio notifications.

No endpoints documented for this scope.

### user.creator-notification:write

Mark a user's Creator Hub and Studio notifications as read or unread.

No endpoints documented for this scope.

### user.inventory-item:delete

This allows permanently removing items from your inventory.

- DELETE inventory.roblox.com/v2/inventory/asset/{assetId} — Give up an asset owned by the authenticated user. Assets that are created by Roblox user or are limited edition are not eligible for deletion and will return NotEligibleForDelete. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))

### user.inventory-item:read

This allows viewing information about your inventory.

- GET /cloud/v2/users/{user_id}/inventory-items — List Inventory Items ([Inventories](/docs/en-us/cloud/reference/features/inventories.md))
- GET inventory.roblox.com/v1/users/{userId}/assets/collectibles — Gets all collectible assets owned by the specified user. ([Inventories (legacy)](/docs/en-us/cloud/reference/features/inventories-legacy.md))
- GET catalog.roblox.com/v1/users/{userId}/bundles — Lists the bundles owned by a given user. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))
- GET catalog.roblox.com/v1/users/{userId}/bundles/{bundleType} — Lists the bundles of a given bundle type owned by a given user. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))
- GET inventory.roblox.com/v1/users/{userId}/can-view-inventory — Gets whether the specified user's inventory can be viewed. ([Accounts (legacy)](/docs/en-us/cloud/reference/features/accounts-legacy.md))
- GET inventory.roblox.com/v1/users/{userId}/items/{itemType}/{itemTargetId} — Gets owned items of the specified item type. Game Servers can make requests for any user, but can only make requests for game passes that belong to the place sending the request. Place creators can make requests as if they were the Game Server. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))
- GET inventory.roblox.com/v1/users/{userId}/items/{itemType}/{itemTargetId}/is-owned — Gets whether a user owns an item of type itemType with id itemTargetId. ([Inventories (legacy)](/docs/en-us/cloud/reference/features/inventories-legacy.md))
- GET inventory.roblox.com/v1/users/{userId}/places/inventory — Gets Created, MyGames, or OtherGames places inventory for a user ([Inventories (legacy)](/docs/en-us/cloud/reference/features/inventories-legacy.md))
- GET inventory.roblox.com/v2/assets/{assetId}/owners — Gets a list of owners of an asset. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))
- GET inventory.roblox.com/v2/collectible-items/{collectibleItemId}/owners — Gets a list of owners of a collectible item. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))
- GET inventory.roblox.com/v2/users/{userId}/inventory — Get user's inventory by multiple Roblox.Platform.Assets.AssetType. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))
- GET inventory.roblox.com/v2/users/{userId}/inventory/{assetTypeId} — Gets user's inventory based on specific asset type ([Inventories (legacy)](/docs/en-us/cloud/reference/features/inventories-legacy.md))

### user.showcase:write

This allows adding items to and removing items from the collections shown on your profile.

- POST inventory.roblox.com/v1/collections/items/{itemType}/{itemTargetId} — Adds an item to the appropriate collection ([Inventories (legacy)](/docs/en-us/cloud/reference/features/inventories-legacy.md))
- DELETE inventory.roblox.com/v1/collections/items/{itemType}/{itemTargetId} — Removes an item to the appropriate collection ([Inventories (legacy)](/docs/en-us/cloud/reference/features/inventories-legacy.md))

### user.social:read

This allows you to view the authorized user's social accounts.

- GET /cloud/v2/users/{user_id} — Get User ([Users](/docs/en-us/cloud/reference/features/users.md))

### user.user-notification:read

This allows viewing notifications sent to your account.

**Target type:** `universe`

No endpoints documented for this scope.

### user.user-notification:write

This allows sending notifications from your experience to users.

**Target type:** `universe`

- POST /cloud/v2/users/{user_id}/notifications — Create User Notification ([Notifications](/docs/en-us/cloud/reference/features/notifications.md))

## Scopes not in the catalog

Endpoints in the API reference list these scope names, but the scope catalog above doesn't include them.

### asset-permissions:read

- POST /creator-asset-tooling-api/v1/dependencies — Gets the dependencies for an asset. ([Assets](/docs/en-us/cloud/reference/features/assets.md))

### asset.audio:read

- GET /asset-metadata-retrieval-service/v1/audio/metadata ([Assets](/docs/en-us/cloud/reference/features/assets.md))

### badge:delete

- DELETE badges.roblox.com/v1/user/badges/{badgeId} — Removes a badge from the authenticated user. ([Badges (legacy)](/docs/en-us/cloud/reference/features/badges-legacy.md))

### badge:read

- GET badges.roblox.com/v1/badges/metadata — Gets metadata about the badges system. ([Badges (legacy)](/docs/en-us/cloud/reference/features/badges-legacy.md))
- GET badges.roblox.com/v1/badges/{badgeId} — Gets badge information by the badge Id. ([Badges (legacy)](/docs/en-us/cloud/reference/features/badges-legacy.md))
- GET badges.roblox.com/v1/universes/{universeId}/badges — Gets badges by their awarding game. ([Badges (legacy)](/docs/en-us/cloud/reference/features/badges-legacy.md))
- GET badges.roblox.com/v1/universes/{universeId}/badges/is-authorized-to-reorder — Returns whether the requesting user is authorized to reorder badges for the given universe. ([Badges (legacy)](/docs/en-us/cloud/reference/features/badges-legacy.md))
- GET badges.roblox.com/v1/universes/{universeId}/free-badges-quota — Gets the number of free badges left for the current UTC day by their awarding game. ([Badges (legacy)](/docs/en-us/cloud/reference/features/badges-legacy.md))
- GET badges.roblox.com/v1/users/{userId}/badges — Gets a list of badges a user has been awarded. ([Badges (legacy)](/docs/en-us/cloud/reference/features/badges-legacy.md))

### badge:write

- PATCH badges.roblox.com/v1/universes/{universeId}/badges — Updates the order of a set of badges. ([Badges (legacy)](/docs/en-us/cloud/reference/features/badges-legacy.md))

### business-account:read

- GET /brand-platform/v1/brand-metadata/creator/account-info — Get creator account info. ([Accounts](/docs/en-us/cloud/reference/features/accounts.md))
- GET /brand-platform/v1/brand-metadata/creator/contact-info — Get creator contact information. ([Accounts](/docs/en-us/cloud/reference/features/accounts.md))
- GET /brand-platform/v1/brand-metadata/creator/invoice-readiness — Get creator invoice readiness without returning account or contact details. ([Accounts](/docs/en-us/cloud/reference/features/accounts.md))

### business-account:write

- PUT /brand-platform/v1/brand-metadata/creator/account-info — Upsert creator account info. ([Accounts](/docs/en-us/cloud/reference/features/accounts.md))
- PUT /brand-platform/v1/brand-metadata/creator/contact-info — Upsert creator contact information. ([Accounts](/docs/en-us/cloud/reference/features/accounts.md))

### creator-hub:read

- GET /doc-site/v2/feeds — Returns mixed content feeds for a surface. ([Metadata](/docs/en-us/cloud/reference/features/metadata.md))

### creator-store:read

- GET /toolbox-service/v2/home/configuration — Fetches the consolidated v2 home configuration: the frontend taxonomy tree (navigation, swimlanes, layout, and bottom-grid hints) from `Resources/SubcategoriesTaxonomyV2.jsonc`. Display names are localized for the requested locale. ([Creator Store](/docs/en-us/cloud/reference/features/creator-store.md))

### devex:read

- GET /creator-devex-data-service/v1/devexEligibleRobux — GetDevexEligibleRobux for authenticated user. This data is delayed due to needing redshift data via powerhouse and frost ([Accounts](/docs/en-us/cloud/reference/features/accounts.md))

### feedback:read

- GET /player-generated-reviews-service/v1/channels/experience-discovery-page/assets/{assetId} — Returns channel information for PlayerGeneratedReviewsService.Models.Channels.Types.ExperienceDiscoveryPage channel. ([Interactions](/docs/en-us/cloud/reference/features/interactions.md))
- GET /player-generated-reviews-service/v1/channels/experience-discovery-page/assets/{assetId}/reviews — Returns reviews for PlayerGeneratedReviewsService.Models.Channels.Types.ExperienceDiscoveryPage channel. ([Interactions](/docs/en-us/cloud/reference/features/interactions.md))
- GET /player-generated-reviews-service/v1/channels/experience-discovery-page/assets/{assetId}/reviews/export — Returns a csv file player to creator feedback. ([Interactions](/docs/en-us/cloud/reference/features/interactions.md))

### feedback:write

- POST /player-generated-reviews-service/v1/channels/experience-discovery-page/assets/{assetId}/reviews — Submit review controller for PlayerGeneratedReviewsService.Models.Channels.Types.ExperienceDiscoveryPage channel. ([Interactions](/docs/en-us/cloud/reference/features/interactions.md))
- POST /player-generated-reviews-service/v1/channels/experience-discovery-page/reviews/{reviewId}/report — Creates new report for specified review for PlayerGeneratedReviewsService.Models.Channels.Types.ExperienceDiscoveryPage channel. ([Interactions](/docs/en-us/cloud/reference/features/interactions.md))

### feedback.vote:read

- GET /toolbox-service/v1/voting/vote — Used to check if the vote exists ([Assets](/docs/en-us/cloud/reference/features/assets.md))

### group.payout:read

- GET groups.roblox.com/v1/universes/{universeId}/payouts — Gets recurring payouts for a group-owned universe. ([Groups (legacy)](/docs/en-us/cloud/reference/features/groups-legacy.md))

### localization:read

- GET locale.roblox.com/v1/country-regions — Get list of country regions sorted by localized name ([Localization (legacy)](/docs/en-us/cloud/reference/features/localization-legacy.md))
- GET locale.roblox.com/v1/locales — Get list of Supported locales with user locus information. ([Localization (legacy)](/docs/en-us/cloud/reference/features/localization-legacy.md))
- GET locale.roblox.com/v1/locales/supported-locales — Get list of supported locales sorted by the Native Name property. ([Localization (legacy)](/docs/en-us/cloud/reference/features/localization-legacy.md))
- GET locale.roblox.com/v1/locales/supported-locales-for-creators — Get list of Supported locales with user locus information for creators. ([Localization (legacy)](/docs/en-us/cloud/reference/features/localization-legacy.md))
- GET locale.roblox.com/v1/locales/user-locale — Gets user locale. If user is absent returns, locale from http request object. ([Localization (legacy)](/docs/en-us/cloud/reference/features/localization-legacy.md))
- GET locale.roblox.com/v1/locales/user-localization-locus-supported-locales — Gets each of a user's localization locus supported locales. A localization locus supported locale is a page (or group of pages) that have been defined by the International team which need independent locale support. If the user is null we will attempt to return the locales appropriate for the user's device language. ([Localization (legacy)](/docs/en-us/cloud/reference/features/localization-legacy.md))

### localization:write

- POST locale.roblox.com/v1/locales/set-user-supported-locale — Sets user's supported locale. Null supported locale will clear out user's supported locale (set users' supported locale to null) ([Localization (legacy)](/docs/en-us/cloud/reference/features/localization-legacy.md))

### marketplace.favorite:read

- GET /look-api/v1/looks/{lookId}/favorite — Gets whether the signed-in user has favorited a look. ([Avatars](/docs/en-us/cloud/reference/features/avatars.md))
- GET catalog.roblox.com/v1/favorites/users/{userId}/assets/{assetId}/favorite — Gets the favorite model for the asset and user. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))
- GET catalog.roblox.com/v1/favorites/users/{userId}/bundles/{bundleId}/favorite — Gets the favorite model for the bundle and user. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))
- GET catalog.roblox.com/v1/favorites/users/{userId}/favorites/{assetTypeId}/assets — Lists the marketplace assets favorited by a given user with the given assetTypeId. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))
- GET catalog.roblox.com/v1/favorites/users/{userId}/favorites/{subtypeId}/bundles — Lists the bundles favorited by a given user with the given bundle subtypeId.Switched to EAAS style pagination cursors since July 2024. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))

### marketplace.favorite:write

- POST /look-api/v1/looks/favorite/create — Adds a look to the signed-in user's favorites. ([Avatars](/docs/en-us/cloud/reference/features/avatars.md))
- POST /look-api/v1/looks/favorite/delete — Removes a look from the signed-in user's favorites. ([Avatars](/docs/en-us/cloud/reference/features/avatars.md))
- POST catalog.roblox.com/v1/favorites/users/{userId}/assets/{assetId}/favorite — Create a favorite for an asset by the authenticated user. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))
- DELETE catalog.roblox.com/v1/favorites/users/{userId}/assets/{assetId}/favorite — Delete a favorite for an asset by the authenticated user. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))
- POST catalog.roblox.com/v1/favorites/users/{userId}/bundles/{bundleId}/favorite — Create a favorite for the bundle by the authenticated user. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))
- DELETE catalog.roblox.com/v1/favorites/users/{userId}/bundles/{bundleId}/favorite — Delete favorite for the bundle by the authenticated user. ([Assets (legacy)](/docs/en-us/cloud/reference/features/assets-legacy.md))

### marketplace.look:read

- GET /look-api/v1/groups/{curatorGroupIdString}/looks/{lookType} — Lists the looks of one type that a group created. ([Avatars](/docs/en-us/cloud/reference/features/avatars.md))
- POST /look-api/v1/looks/preview — Previews the items and price of an avatar or makeup look without creating it. ([Avatars](/docs/en-us/cloud/reference/features/avatars.md))
- POST /look-api/v1/looks/purchase-details — Gets the items and price for buying a set of avatar items as a look. ([Avatars](/docs/en-us/cloud/reference/features/avatars.md))
- GET /look-api/v1/users/{curatorUserIdString}/looks — Lists the avatar looks that a user created. ([Avatars](/docs/en-us/cloud/reference/features/avatars.md))
- GET /look-api/v1/users/{curatorUserIdString}/looks/{lookType} — Lists the looks of one type that a user created. ([Avatars](/docs/en-us/cloud/reference/features/avatars.md))
- GET /look-api/v2/looks/by-outfit/{outfitId} — Gets the details of the look made from an outfit. ([Avatars](/docs/en-us/cloud/reference/features/avatars.md))
- GET /look-api/v2/looks/{LookId} — Gets a look's details: its name, description, items and prices. ([Avatars](/docs/en-us/cloud/reference/features/avatars.md))

### marketplace.look:write

- POST /look-api/v1/looks/create — Creates an avatar or makeup look. ([Avatars](/docs/en-us/cloud/reference/features/avatars.md))
- PATCH /look-api/v1/looks/{lookId} — Updates a look's name or description. ([Avatars](/docs/en-us/cloud/reference/features/avatars.md))
- DELETE /look-api/v1/looks/{lookId} — Deletes a look. ([Avatars](/docs/en-us/cloud/reference/features/avatars.md))

### ownership-transfer:read

- POST /ownership-transfer/v1/transfers/invalidTargets — Returns a list of creators that should be excluded as possible targets for a transfer for the given resource due to having been denied too recently ([Groups](/docs/en-us/cloud/reference/features/groups.md))
- POST /ownership-transfer/v1/transfers/resource ([Groups](/docs/en-us/cloud/reference/features/groups.md))
- GET /ownership-transfer/v1/transfers/resource/group/{groupId}/eligibility ([Groups](/docs/en-us/cloud/reference/features/groups.md))
- GET /ownership-transfer/v1/users/permissibleGroups — List of group ids that this user has granular publish for ([Groups](/docs/en-us/cloud/reference/features/groups.md))

### ownership-transfer:write

- POST /ownership-transfer/v1/transfers/cancel ([Groups](/docs/en-us/cloud/reference/features/groups.md))
- POST /ownership-transfer/v1/transfers/reject ([Groups](/docs/en-us/cloud/reference/features/groups.md))

### research:query

- POST /vlop-api/v1/research/query — Submit a researcher query ([Research](/docs/en-us/cloud/reference/features/research.md))
- GET /vlop-api/v1/research/query/{job_id} — Get a researcher query's status ([Research](/docs/en-us/cloud/reference/features/research.md))
- GET /vlop-api/v1/research/query/{job_id}/result — Get a researcher query's result ([Research](/docs/en-us/cloud/reference/features/research.md))

### research.role:read

- GET /vlop-api/v1/researcher/roles — Get the caller's researcher-role grants ([Research](/docs/en-us/cloud/reference/features/research.md))

### studio.plugin:read

- GET /studio-plugin-api/v1/plugins — Gets plugin details by ids. ([Assets](/docs/en-us/cloud/reference/features/assets.md))

### universe.commerce-product:read

- GET /commerce/v1/experiences/{experienceId}/commerce-products — List commerce products for an experience. ([Commerce](/docs/en-us/cloud/reference/features/commerce.md))
- GET /commerce/v1/experiences/{experienceId}/commerce-products/virtual-benefits/{assetId} — Get the details of a virtual benefit by asset id. ([Commerce](/docs/en-us/cloud/reference/features/commerce.md))

### universe.commerce-product:write

- POST /commerce/v1/experiences/{experienceId}/commerce-products — Create a commerce product for an experience. ([Commerce](/docs/en-us/cloud/reference/features/commerce.md))
- PUT /commerce/v1/experiences/{experienceId}/commerce-products/{commerceProductId} — Updates content on a draft commerce product. ([Commerce](/docs/en-us/cloud/reference/features/commerce.md))
- DELETE /commerce/v1/experiences/{experienceId}/commerce-products/{commerceProductId} — Archive a commerce product for an experience. ([Commerce](/docs/en-us/cloud/reference/features/commerce.md))
- POST /commerce/v1/experiences/{experienceId}/commerce-products/{commerceProductId}/image — Updates image on a draft commerce product. ([Commerce](/docs/en-us/cloud/reference/features/commerce.md))
- PUT /commerce/v1/experiences/{experienceId}/commerce-products/{commerceProductId}/status — Update the status of a commerce product for an experience. ([Commerce](/docs/en-us/cloud/reference/features/commerce.md))

### universe.content-quality:read

- GET /content-quality-api/v1/universes/{universeId}/quality-status ([Thumbnail Personalization](/docs/en-us/cloud/reference/features/thumbnail-personalization.md))
- GET /content-quality-api/v1/universes/{universeId}/thumbnails ([Thumbnail Personalization](/docs/en-us/cloud/reference/features/thumbnail-personalization.md))
