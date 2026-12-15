---
name: "Assets"
last_updated: 2026-12-14T17:58:11Z
type: feature
api_base_url: "https://apis.roblox.com"
endpoints: 27
legacy_endpoints: 119
auth: [api-key, oauth2, cookie]
description: "Upload, update, and manage assets programmatically"
---

# Assets

Upload, update, and manage assets programmatically. Supported asset types include Audio, Decals, Images, Models, Meshes, and Videos. For detailed implementation, see the [Assets Usage Guide](/docs/en-us/cloud/guides/usage-assets.md). To update a place icon or experience detail page thumbnails, see [Manage experience icons and thumbnails](/docs/en-us/cloud/guides/experience-icons-and-thumbnails.md).

Common use cases include:

- Asset creation: [Create an asset](#Assets_CreateAsset), then [poll the operation endpoint](#Assets_GetOperation) for completion
- Asset retrieval: [Retrieve asset content](#get_asset_delivery_api_v1_assetId__assetId_) or [a specific version of it](#get_asset_delivery_api_v1_assetId__assetId__version__versionNumber_) for external tools
- Plugin details: [Retrieve plugin metadata](#Plugins_GetPlugins) for Studio and external tools
- Versioning: [Manage asset versions](#Assets_ListAssetVersions), [change a version's state](#Assets_ChangeAssetVersionState) to publish it, and [roll back](#Assets_RollbackAssetVersion) to a prior version
- Asset tooling: [Inspect dependencies](#AssetDependencies_GetAssetDependencies), [create a deep copy](#DeepCopy_CreateDeepCopy), and [check the copy's status](#Status_GetStatus)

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

Every endpoint in this feature. Endpoints marked *(legacy page)* are deprecated, have a recommended replacement, are served from a legacy domain instead of the base URL, or accept only cookie authentication. They are documented on [Assets (legacy)](/docs/cloud/reference/features/assets-legacy.md).

- GET /asset-delivery-api/v1/assetId/{assetId} — Retrieves an asset by its ID with OpenCloud auth.
- GET /asset-delivery-api/v1/assetId/{assetId}/version/{versionNumber} — Retrieves an asset by its ID and version number with OpenCloud auth.
- GET /asset-metadata-retrieval-service/v1/audio/metadata
- PATCH /asset-permissions-api/v1/assets/permissions — Grant a subject permission to multiple assets (up to 50 assets per request).
- POST /assets/v1/assets — Creates an asset with provided content and metadata.
- POST /assets/v1/assets:multipartUpload — Starts a multipart upload operation to create assets.
- GET /assets/v1/assets/{assetId} — Retrieve specific asset metadata. Include the `readMask` parameter for additional asset metadata.
- PATCH /assets/v1/assets/{assetId} — Updates an asset with provided content and metadata.
- POST /assets/v1/assets/{assetId}:archive — Archives the asset.
- PATCH /assets/v1/assets/{assetId}:multipartUpload — Starts a multipart upload operation to update assets.
- POST /assets/v1/assets/{assetId}:restore — Restores an archived asset.
- GET /assets/v1/assets/{assetId}/versions — List Asset Versions of an Asset
- POST /assets/v1/assets/{assetId}/versions:rollback — Rollback an asset to a previous version.
- GET /assets/v1/assets/{assetId}/versions/{versionNumber} — Get Asset Version
- GET /assets/v1/operations/{operationId} — Get the result of an asset creation or update.
- DELETE /assets/v1/operations/{operationId}:multipartUpload — Abort a multipart asset upload.
- POST /assets/v1/operations/{operationId}:multipartUploadChunkComplete — Records a chunk upload complete.
- POST /assets/v1/operations/{operationId}:multipartUploadComplete — Records a multipart upload complete and returns a URL to poll the status.
- POST /cloud/v2/universes/{universe_id}:generateSpeechAsset — Generate Speech Asset
- GET /cloud/v2/users/{user_id}/asset-quotas — List Asset Quotas
- POST /creator-asset-tooling-api/v1/deep-copy — Creates a deep copy of an asset.
- POST /creator-asset-tooling-api/v1/dependencies — Gets the dependencies for an asset.
- POST /creator-asset-tooling-api/v1/status — Gets the status of an asset operation.
- GET /legacy-localization-tables/v1/localization-table/tables/{assetId} — Get table information by the assetId of the table.
- POST /legacy-publish/v1/badges/{badgeId}/icon — Overwrites a badge icon with a new one. *(legacy page, use `POST /legacy-game-internationalization/v1/badges/{badgeId}/icons/language-codes/{languageCode}`)*
- GET /studio-plugin-api/v1/plugins — Gets plugin details by ids.
- GET /toolbox-service/v1/voting/vote — Used to check if the vote exists
- GET /toolbox-service/v2/assets:search — Search Creator Store Assets *(legacy page, has replacement)*
- GET /toolbox-service/v2/assets/{id} — Get Creator Store Asset Details
- GET assetdelivery.roblox.com/v1/alias/{universeId}/{assetName} — Retrieves an asset by its alias (universeID/name) *(legacy page)*
- GET assetdelivery.roblox.com/v1/asset — Retrieves an asset by ID, alias, or hash and redirects to its download location. *(legacy page, use `GET https://assetdelivery.roblox.com/v2/asset`)*
- GET publish.roblox.com/v1/asset-quotas — List asset quotas of the given resource type and asset type. *(legacy page, use `GET https://apis.roblox.com/cloud/v2/users/{user_id}/asset-quotas`)*
- GET thumbnails.roblox.com/v1/asset-thumbnail-animated — Thumbnails asset animated. *(legacy page)*
- GET catalog.roblox.com/v1/asset-to-category — Lists a mapping for assets to category IDs to convert from inventory ID to catalog ID. Creates a mapping to link 'Get More' button in inventory page to the relevant catalog page. *(deprecated, legacy page)*
- GET catalog.roblox.com/v1/asset-to-subcategory — Lists a mapping for assets to subcategory IDs to convert from inventory ID to catalog ID. Creates a mapping to link 'Get More' button in inventory page to the relevant catalog page. *(deprecated, legacy page)*
- GET itemconfiguration.roblox.com/v1/asset-types/{assetType}/agents — Gets agents of type requestModel.AgentType who are allowed to perform requestModel.ActionType for assetType. *(legacy page)*
- GET assetdelivery.roblox.com/v1/assetId/{assetId} — Retrieves an asset by its ID *(legacy page, use `GET https://assetdelivery.roblox.com/v2/assetId/{assetId}`)*
- GET assetdelivery.roblox.com/v1/assetId/{assetId}/version/{versionNumber} — Retrieves an asset by its ID and version number. *(legacy page, use `GET https://assetdelivery.roblox.com/v2/assetId/{assetId}/version/{versionNumber}`)*
- GET thumbnails.roblox.com/v1/assets — Thumbnails assets. *(legacy page)*
- GET thumbnails.roblox.com/v1/assets-thumbnail-3d — Thumbnails assets. *(legacy page)*
- GET catalog.roblox.com/v1/assets/{assetId}/bundles — Lists the bundles a particular asset belongs to. Use the Id of the last bundle in the response to get the next page. *(legacy page)*
- GET economy.roblox.com/v1/assets/{assetId}/resale-data — Gets asset resale data. *(legacy page)*
- POST assetdelivery.roblox.com/v1/assets/batch — Retrieves a single download location for each asset in a batch. *(legacy page, use `POST https://assetdelivery.roblox.com/v2/assets/batch`)*
- GET develop.roblox.com/v1/assets/voting — Gets the voting information of the given assets *(deprecated, legacy page, use `GET https://apis.roblox.com/toolbox-service/v2/assets/{id}`)*
- POST publish.roblox.com/v1/audio — Published an audio file and returns the new asset info. *(legacy page, use `POST https://apis.roblox.com/assets/v1/assets`)*
- POST publish.roblox.com/v1/audio/verify — Verifies an audio file and returns a product that you can purchase to publish the audio file. *(legacy page, use `POST https://apis.roblox.com/assets/v1/assets`)*
- POST itemconfiguration.roblox.com/v1/avatar-item-updates/create-context — Mint an avatar item update context (parent operation) for an existing catalog item. Studio threads the returned operationId as the ParentOperationId of the staging asset upload. *(legacy page)*
- POST badges.roblox.com/v1/badges/{badgeId}/icon — Overwrites a badge icon with a new one. *(legacy page, use `POST https://apis.roblox.com/legacy-game-internationalization/v1/badges/{badgeId}/icons/language-codes/{languageCode}`)*
- POST publish.roblox.com/v1/badges/{badgeId}/icon — Overwrites a badge icon with a new one. *(legacy page, use `POST https://apis.roblox.com/legacy-publish/v1/badges/{badgeId}/icon`)*
- POST itemconfiguration.roblox.com/v1/bundles — Create a new bundle with the provided information. *(legacy page)*
- GET catalog.roblox.com/v1/bundles/{bundleId}/details — Returns details about the given bundleId. *(legacy page)*
- GET catalog.roblox.com/v1/bundles/{bundleId}/recommendations — Gets recommendations for a given bundle, bundleId of 0 returns randomized bundles - Accepts both public and authenticated users. *(legacy page)*
- POST itemconfiguration.roblox.com/v1/bundles/create-context — Generate bundle creation context which is necessary for the bundle creation process. *(legacy page)*
- GET catalog.roblox.com/v1/bundles/details — Returns details about the given bundleIds. *(legacy page)*
- GET itemconfiguration.roblox.com/v1/bundles/metadata — Get metadata for bundle creation and publishing. *(legacy page)*
- GET itemconfiguration.roblox.com/v1/bundles/status/{creationStatusId} — Get status on the CreateBundle request that was previously queued up. *(legacy page)*
- GET catalog.roblox.com/v1/catalog/check-item-configuration-access — Returns whether the user has access to configure the item. *(legacy page)*
- GET catalog.roblox.com/v1/catalog/items/{itemId}/details — Returns catalog item details, complete with user ownership and economy information. *(legacy page)*
- POST catalog.roblox.com/v1/catalog/items/details — Returns details for one or more catalog items. *(legacy page)*
- POST catalog.roblox.com/v1/catalog/items/details/complete — Returns list of item details complete with user ownership and economy information. Batch version of GetItemDetailsComplete. Items with critical errors are returned in ItemErrors with their corresponding HTTP status code (404 for not-found, 500 for other errors). *(legacy page)*
- GET catalog.roblox.com/v1/categories — Lists Category Names and their Ids. *(deprecated, legacy page)*
- POST itemconfiguration.roblox.com/v1/collectibles — Publishes a given target as a Collectible. *(legacy page)*
- PATCH itemconfiguration.roblox.com/v1/collectibles/{collectibleItemId} — Update product information about a published Collectible Item. *(legacy page)*
- POST itemconfiguration.roblox.com/v1/collectibles/{collectibleItemId}/restock — Restock a published limited collectible item by adding additional quantity. *(legacy page)*
- GET itemconfiguration.roblox.com/v1/collectibles/{collectibleItemId}/restock-eligibility — Returns structured restock eligibility information for a given collectible item. This is the single source of truth the frontend should use to determine whether restocking is available, instead of re-deriving from individual flags. *(legacy page)*
- GET itemconfiguration.roblox.com/v1/collectibles/{collectibleItemId}/restocking-fees — Get the restocking fee for a given collectible item and additional quantity. *(legacy page)*
- DELETE itemconfiguration.roblox.com/v1/collectibles/{collectibleItemId}/sale-schedule — Cancel the collectible item's scheduled on/off sale time. *(legacy page)*
- PATCH itemconfiguration.roblox.com/v1/collectibles/bulk-update — Updates some items in bulk. *(legacy page)*
- GET itemconfiguration.roblox.com/v1/collectibles/check-item-configuration-access — Checks the configure access permissions. *(legacy page)*
- GET itemconfiguration.roblox.com/v1/collectibles/check-item-publish-access — Checks the publish access permissions. *(legacy page)*
- GET itemconfiguration.roblox.com/v1/collectibles/check-item-upload-access — Checks the upload access permissions. *(legacy page)*
- GET itemconfiguration.roblox.com/v1/collectibles/commission-rates — Get commission rates for collectibles. *(legacy page)*
- GET itemconfiguration.roblox.com/v1/collectibles/metadata — Gets metadata for Collectibles publishing. *(legacy page)*
- GET itemconfiguration.roblox.com/v1/collectibles/price-floor — Get the price floor for a given item. *(legacy page)*
- GET itemconfiguration.roblox.com/v1/collectibles/publishing-fees — Gets the publishing fee required to publish a collectible item. *(legacy page)*
- GET itemconfiguration.roblox.com/v1/collectibles/publishing-fees/preview — Previews the publishing fee for an item type before the item exists, so the fee can be shown at upload time. Takes the item's type directly instead of a target id. *(legacy page)*
- GET itemconfiguration.roblox.com/v1/collectibles/regional-pricing/preview — Get the preview for regional prices. *(legacy page)*
- GET itemconfiguration.roblox.com/v1/collectibles/regional-pricing/representative-countries — Get the representative countries for regional pricing. *(legacy page)*
- GET itemconfiguration.roblox.com/v1/collectibles/revenue-split — Get Revenue Split for collectibles. *(legacy page)*
- PATCH itemconfiguration.roblox.com/v1/collectibles/update-item-display-information — Update the display information of an item. *(legacy page)*
- POST itemconfiguration.roblox.com/v1/creations/get-asset-details — Gets the asset status and other configuration details for the given assetIds list. *(legacy page)*
- GET itemconfiguration.roblox.com/v1/creations/get-assets — Gets the user created asset information filtered by the given asset type. *(legacy page)*
- POST itemconfiguration.roblox.com/v1/delist-item — Delists an item, permanently archiving it so it is no longer visible to any users on the marketplace. *(legacy page)*
- GET assetdelivery.roblox.com/v1/downloads/{workload}/check-capacity — Return whether this edge can serve the requested workload. *(legacy page)*
- GET catalog.roblox.com/v1/favorites/assets/{assetId}/count — Gets the favorite count for the given asset Id. *(legacy page)*
- GET catalog.roblox.com/v1/favorites/bundles/{bundleId}/count — Gets the favorite count for the given bundle Id. *(legacy page)*
- GET catalog.roblox.com/v1/favorites/users/{userId}/assets/{assetId}/favorite — Gets the favorite model for the asset and user. *(legacy page)*
- POST catalog.roblox.com/v1/favorites/users/{userId}/assets/{assetId}/favorite — Create a favorite for an asset by the authenticated user. *(legacy page)*
- DELETE catalog.roblox.com/v1/favorites/users/{userId}/assets/{assetId}/favorite — Delete a favorite for an asset by the authenticated user. *(legacy page)*
- GET catalog.roblox.com/v1/favorites/users/{userId}/bundles/{bundleId}/favorite — Gets the favorite model for the bundle and user. *(legacy page)*
- POST catalog.roblox.com/v1/favorites/users/{userId}/bundles/{bundleId}/favorite — Create a favorite for the bundle by the authenticated user. *(legacy page)*
- DELETE catalog.roblox.com/v1/favorites/users/{userId}/bundles/{bundleId}/favorite — Delete favorite for the bundle by the authenticated user. *(legacy page)*
- GET catalog.roblox.com/v1/favorites/users/{userId}/favorites/{assetTypeId}/assets — Lists the marketplace assets favorited by a given user with the given assetTypeId. *(legacy page)*
- GET catalog.roblox.com/v1/favorites/users/{userId}/favorites/{subtypeId}/bundles — Lists the bundles favorited by a given user with the given bundle subtypeId.Switched to EAAS style pagination cursors since July 2024. *(legacy page)*
- GET itemconfiguration.roblox.com/v1/folders — Gets all folders belonging to the User or a Group. *(legacy page)*
- POST itemconfiguration.roblox.com/v1/folders — Creates a new folder. *(legacy page)*
- GET itemconfiguration.roblox.com/v1/folders/{folderId} — Get a specific folder by its ID. *(legacy page)*
- PATCH itemconfiguration.roblox.com/v1/folders/{folderId} — Updates folder details. *(legacy page)*
- DELETE itemconfiguration.roblox.com/v1/folders/{folderId} — Deletes a folder. *(legacy page)*
- GET itemconfiguration.roblox.com/v1/folders/{folderId}/items — Gets the contents of a specific folder. *(legacy page)*
- POST itemconfiguration.roblox.com/v1/folders/{folderId}/items — Adds one or more items to a folder. *(legacy page)*
- DELETE itemconfiguration.roblox.com/v1/folders/{folderId}/items — Removes one or more items from a folder. *(legacy page)*
- POST publish.roblox.com/v1/games/{gameId}/thumbnail/image — Uploads a game thumbnail. *(legacy page, use `POST https://apis.roblox.com/assets/v1/assets`, `PATCH https://apis.roblox.com/assets/v1/assets/{rootPlaceId}?updateMask=previews`)*
- GET itemconfiguration.roblox.com/v1/items — Get an item by its id. *(legacy page)*
- GET itemconfiguration.roblox.com/v1/items/by-creator — Gets the marketplace items for a creator by item type (e.g. bundle, asset). *(legacy page)*
- GET itemconfiguration.roblox.com/v1/items/by-token — Gets the marketplace items for a token (i.e. an IEC avatar creation token). *(legacy page)*
- GET itemconfiguration.roblox.com/v1/items/categories — Gets a category hierarchy (by category domain) used to render category chips, e.g. on the creator dashboard. *(legacy page)*
- POST itemconfiguration.roblox.com/v1/items/categories/batch — Gets the category of each item, resolved against the same category hierarchy as GET v1/items/categories. Targets that are not assets or bundles are ignored. *(legacy page)*
- GET itemconfiguration.roblox.com/v1/items/price-floor — Get the price floor. *(legacy page)*
- GET itemconfiguration.roblox.com/v1/items/upload-fee — Get the upload fee for an item type. *(legacy page)*
- GET localizationtables.roblox.com/v1/localization-table/tables/{assetId} — Get table information by the assetId of the table. *(legacy page, use `GET https://apis.roblox.com/legacy-localization-tables/v1/localization-table/tables/{assetId}`)*
- GET assetdelivery.roblox.com/v1/marAssetHash/{marAssetHash}/marCheckSum/{marCheckSum} — Retrieves an asset by its mar (moderation agnostic) hash and mar (moderation agnostic) checksum. *(legacy page, use `GET https://assetdelivery.roblox.com/v2/marAssetHash/{marAssetHash}/marCheckSum/{marCheckSum}`)*
- GET itemconfiguration.roblox.com/v1/permissions/action-allowed-for-item-type — Returns whether the authenticated user (or group on their behalf) may perform the given marketplace action for a specific asset, bundle, or look type. *(legacy page)*
- GET itemconfiguration.roblox.com/v1/permissions/groups — Returns a list of allowed groups for a given Roblox.ItemConfiguration.Api.Enums.MarketplaceAction. *(legacy page)*
- GET itemconfiguration.roblox.com/v1/permissions/item-types — Gets item types which the requested action can be performed on. *(legacy page)*
- GET develop.roblox.com/v1/plugins — Gets plugin details by ids. *(legacy page)*
- PATCH develop.roblox.com/v1/plugins/{pluginId} — Updates a plugin. *(legacy page)*
- POST publish.roblox.com/v1/plugins/{pluginId}/icon — Overwrites a plugin icon with a new one. *(legacy page, use `POST https://apis.roblox.com/assets/v1/assets`, `PATCH https://apis.roblox.com/assets/v1/assets/{assetId}?updateMask=icon`)*
- GET itemconfiguration.roblox.com/v1/preferences/publishing *(legacy page)*
- POST itemconfiguration.roblox.com/v1/preferences/publishing *(legacy page)*
- PATCH itemconfiguration.roblox.com/v1/preferences/publishing *(legacy page)*
- DELETE itemconfiguration.roblox.com/v1/preferences/publishing *(legacy page)*
- GET economy.roblox.com/v1/products/{productId} — Retrieves the product purchasable details given its id. *(legacy page)*
- GET catalog.roblox.com/v1/subcategories — Lists Subcategory Names and their Ids. *(deprecated, legacy page)*
- POST catalog.roblox.com/v1/topic/get-topics — Gets topics for a populated request, or trending queries when the request has no topic inputs. Topics and queries are mutually exclusive in the response. *(legacy page)*
- GET develop.roblox.com/v1/user/groups/canmanagegamesoritems — Gets a list of groups a user can manage games or items for. *(legacy page)*
- GET catalog.roblox.com/v1/users/{userId}/bundles — Lists the bundles owned by a given user. *(legacy page)*
- GET catalog.roblox.com/v1/users/{userId}/bundles/{bundleType} — Lists the bundles of a given bundle type owned by a given user. *(legacy page)*
- GET avatar.roblox.com/v1/users/{userId}/currently-wearing — Gets a list of asset ids that the user is currently wearing. *(deprecated, legacy page)*
- GET inventory.roblox.com/v1/users/{userId}/items/{itemType}/{itemTargetId} — Gets owned items of the specified item type. Game Servers can make requests for any user, but can only make requests for game passes that belong to the place sending the request. Place creators can make requests as if they were the Game Server. *(legacy page, use `GET https://apis.roblox.com/cloud/v2/users/{user_id}/inventory-items`)*
- GET assetdelivery.roblox.com/v2/alias/{universeId}/{assetName} — Retrieves the download locations for an asset by its alias (universe ID and asset name). *(legacy page)*
- GET assetdelivery.roblox.com/v2/asset — Retrieves the download locations for an asset by ID, alias, or hash. *(legacy page)*
- GET assetdelivery.roblox.com/v2/assetId/{assetId} — Retrieves the download locations for an asset by its ID. *(legacy page)*
- GET assetdelivery.roblox.com/v2/assetId/{assetId}/version/{versionNumber} — Retrieves the download locations for an asset by its ID and version number. *(legacy page)*
- GET catalog.roblox.com/v2/assets/{assetId}/bundles — Lists bundles that contain the given asset (hydrated search-detail shape for marketplace). *(legacy page)*
- GET inventory.roblox.com/v2/assets/{assetId}/owners — Gets a list of owners of an asset. *(legacy page)*
- GET develop.roblox.com/v2/assets/{id}/versions — Retrieves asset information for the specified asset ID. The authenticated user must be able to manage the asset or granted by package permission. *(deprecated, legacy page, use `GET https://apis.roblox.com/assets/v1/assets/{assetId}`)*
- POST assetdelivery.roblox.com/v2/assets/batch — Retrieves every available download location for each asset in a batch. *(legacy page)*
- GET inventory.roblox.com/v2/collectible-items/{collectibleItemId}/owners — Gets a list of owners of a collectible item. *(legacy page)*
- DELETE inventory.roblox.com/v2/inventory/asset/{assetId} — Give up an asset owned by the authenticated user. Assets that are created by Roblox user or are limited edition are not eligible for deletion and will return NotEligibleForDelete. *(legacy page)*
- GET assetdelivery.roblox.com/v2/marAssetHash/{marAssetHash}/marCheckSum/{marCheckSum} *(legacy page)*
- GET catalog.roblox.com/v2/recommendations/{subject} — Generic recommendations endpoint for various catalog subjects - assets, bundles, user-inventory etc. *(legacy page)*
- GET catalog.roblox.com/v2/search/items/details — Search for catalog items. *(legacy page)*
- GET inventory.roblox.com/v2/users/{userId}/inventory — Get user's inventory by multiple Roblox.Platform.Assets.AssetType. *(legacy page, use `GET https://apis.roblox.com/cloud/v2/users/{user_id}/inventory-items`)*
- POST assetdelivery.roblox.com/v3/assets/batch — Retrieves a download location, asset ID, and version number for each asset in a batch. *(legacy page)*
- POST assetdelivery.roblox.com/v3/assets/prewarm — Streams the download locations for a place's preload asset bundle as server-sent events. *(legacy page)*

## Endpoints

### GET /asset-delivery-api/v1/assetId/{assetId}

Retrieves an asset by its ID with OpenCloud auth.

Returns an object containing a `location` property which is a temporary CDN URL for the asset content. All asset types are supported.
You should request that URL with the `Accept-Encoding: gzip` header and decompress the result if the response is gzipped. If you are using cURL, the `--compressed` flag will automate these steps for you.
This endpoint is expected to be called with API key authentication through `apis.roblox.com/asset-delivery-api/v1/assetId/{assetId}`.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `legacy-asset:manage`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `assetId` | path | `integer` | Yes | The ID of the asset to retrieve. |
| `Accept-Encoding` | header | `string` | No | The Accept-Encoding header value specifying compression formats (e.g., "gzip, deflate"). Defaults to "gzip, deflate" if not provided. |
| `Roblox-Place-Id` | header | `integer` | No | The Roblox-Place-Id header value identifying the place making the request. |
| `AssetType` | header | `string` | No | The AssetType header value specifying the expected asset type. |
| `AssetFormat` | header | `string` | No | The AssetFormat header value specifying the desired asset format. Overridden by robloxAssetFormat if both are provided. |
| `Roblox-AssetFormat` | header | `string` | No | The Roblox-AssetFormat header value specifying the preferred Roblox-specific asset format. Takes precedence over assetFormat. |
| `Roblox-Usage-Context` | header | `string` | No |  |
| `skipSigningScripts` | query | `boolean` | No | Whether to skip script signing for the returned asset. Used for script assets that don't require signing. |
| `clientInsert` | query | `integer` | No | Set to 1 to indicate this is a client insert request. |
| `scriptinsert` | query | `integer` | No | Set to 1 to indicate this is a script insert request. |
| `modulePlaceId` | query | `integer` | No | The place ID of the module making the request. |
| `serverplaceid` | query | `integer` | No | The server place ID making the request. |
| `expectedAssetType` | query | `string` | No | The expected asset type as a fallback when assetType header is not provided. |
| `doNotFallbackToBaselineRepresentation` | query | `boolean` | No | Whether to prevent fallback to baseline representation when specific content representations are not available. |
| `contentRepresentationPriorityList` | query | `string` | No | Base64URL-encoded JSON string specifying the priority list of desired content representations (format, version, fidelity). |
| `accessContext` | query | `string` | No |  |

**Responses:**

- `200`: OK
- `401`: 0: Authorization has been denied for this request.

**Error handling:** `401`: Check that your API key/token is valid and not expired. 

**Rate Limits:** perApiKeyOwner: 1000/minute, perOauth2Authorization: 1000/minute, perIp: 1000/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/asset-delivery-api/v1/assetId/{ASSETID}"
```

### GET /asset-delivery-api/v1/assetId/{assetId}/version/{versionNumber}

Retrieves an asset by its ID and version number with OpenCloud auth.

Refer to the assetId endpoint for details on usage.
This endpoint is expected to be called with API key authentication through `apis.roblox.com/asset-delivery-api/v1/assetId/{assetId}/version/{versionNumber}`.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `legacy-asset:manage`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `assetId` | path | `integer` | Yes | The ID of the asset to retrieve. |
| `versionNumber` | path | `integer` | Yes | The version number of the asset to retrieve. |
| `Accept-Encoding` | header | `string` | No |  |
| `Roblox-Place-Id` | header | `integer` | No |  |
| `AssetType` | header | `string` | No |  |
| `AssetFormat` | header | `string` | No |  |
| `Roblox-AssetFormat` | header | `string` | No |  |
| `Roblox-Usage-Context` | header | `string` | No |  |
| `skipSigningScripts` | query | `boolean` | No |  |
| `clientInsert` | query | `integer` | No |  |
| `scriptinsert` | query | `integer` | No |  |
| `modulePlaceId` | query | `integer` | No |  |
| `serverplaceid` | query | `integer` | No |  |
| `expectedAssetType` | query | `string` | No |  |
| `doNotFallbackToBaselineRepresentation` | query | `boolean` | No |  |
| `contentRepresentationPriorityList` | query | `string` | No |  |
| `accessContext` | query | `string` | No |  |

**Responses:**

- `200`: OK
- `401`: 0: Authorization has been denied for this request.

**Error handling:** `401`: Check that your API key/token is valid and not expired. 

**Rate Limits:** perApiKeyOwner: 1000/minute, perOauth2Authorization: 1000/minute, perIp: 1000/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/asset-delivery-api/v1/assetId/{ASSETID}/version/{VERSIONNUMBER}"
```

### GET /asset-metadata-retrieval-service/v1/audio/metadata

**Auth:** API Key (`x-api-key` header)

**Scopes:** `asset.audio:read`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `assetIds` | query | `integer[]` | No |  |

**Responses:**

- `200`: OK → `GetAudioMetadataResponse`
- `default`: Error → `Status`

**Response fields** (`GetAudioMetadataResponse`)

See [GetAudioMetadataResponse](#getaudiometadataresponse) in Models.

**Response example:**
```json
{
  "audioMetadataResults": [
    {
      "assetId": 0,
      "resultStatus": "RESULT_STATUS_AVAILABLE",
      "audioMetadata": "..."
    }
  ]
}
```

**Rate Limits:** perApiKeyOwner: 6000/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/asset-metadata-retrieval-service/v1/audio/metadata"
```

### PATCH /asset-permissions-api/v1/assets/permissions

Grant a subject permission to multiple assets (up to 50 assets per request).
            
Provide either `requests` (recommended) or the deprecated `assetIds`, but not both.
Authorization is required to grant permissions to the subject and asset IDs in the request.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `asset-permissions:write`

**Request Body:** `application/json` — Type: `BatchGrantPermissionsRequest`

See [BatchGrantPermissionsRequest](#batchgrantpermissionsrequest) in Models.

**Request example:**
```json
{
  "subjectType": "User",
  "subjectId": "string",
  "action": "Edit",
  "requests": [
    {
      "assetId": 0,
      "grantToDependencies": false,
      "parentVersionNumber": 0
    }
  ],
  "enableDeepAccessCheck": false
}
```

**Responses:**

- `200`: OK → `BatchGrantPermissionsResponse`
- `400`: Bad Request → `AssetPermissions.ErrorResponse`
- `403`: Forbidden → `AssetPermissions.ErrorResponse`
- `500`: Internal Server Error → `AssetPermissions.ErrorResponse`

**Response fields** (`BatchGrantPermissionsResponse`)

See [BatchGrantPermissionsResponse](#batchgrantpermissionsresponse) in Models.

**Response example:**
```json
{
  "successAssetIds": [
    0
  ],
  "errors": [
    {
      "assetId": 0,
      "code": "UnknownError"
    }
  ]
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 100/minute, perIp: 500/minute

**Example:**
```bash
curl -X PATCH -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/asset-permissions-api/v1/assets/permissions" \
  -H "Content-Type: application/json" \
  -d '{
  "subjectType": "User",
  "subjectId": "string",
  "action": "Edit",
  "requests": [
    {
      "assetId": 0,
      "grantToDependencies": false,
      "parentVersionNumber": 0
    }
  ],
  "enableDeepAccessCheck": false
}'
```

### POST /assets/v1/assets

Creates an asset with provided content and metadata.

Creates an asset with provided content and metadata.

Set `creationContext.creator` to the user or group that will own the asset: the caller, or a group the caller can upload for.

To use an image in a texture property such as `Decal.Texture`, set `assetType` to `Image`. A `Decal` upload returns a decal ID, which doesn't load when a script sets it on a texture property.

You can't add `SocialLink` objects when you create an asset. Instead, use [Update Asset](#Assets_UpdateAsset).

Provide the `Asset`, binary asset file path, and [content type](/docs/en-us/cloud/guides/usage-assets.md#supported-asset-types-and-limits) in the form data.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `asset:write`

**Request Body:** `multipart/form-data` — Type: `object`

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `fileContent` | `string` | Yes | The binary asset file path and the content type. See [Asset types and limits](/docs/en-us/cloud/guides/usage-assets.md#supported-asset-types-and-limits). |
| `additionalParameters` | `object` | No | Optional: Additional parameters to be sent with the request can be included here. |
| `request` | [AssetsUploadApi.Asset](#assetsuploadapi-asset) | Yes | Asset attributes to create. |
| `request.path` | `string` | No | The returned resource path of the asset. Format: `assets/{assetId}`. Example: `assets/2205400862`. |
| `request.revisionId` | `string` | Output only | *(immutable)* Revision ID of the asset. Equivalent to `versionNumber`. Every change of the asset automatically commits a new version. The format is an integer string. Example: `1`. |
| `request.revisionCreateTime` | `string` | Output only | The creation timestamp of the current revision. |
| `request.assetId` | `string` | No | The unique identifier of the asset. Required for [Update Asset](#Assets_UpdateAsset). |
| `request.displayName` | `string` | No | Display name of the asset. Required for [Create Asset](#Assets_CreateAsset). |
| `request.description` | `string` | No | The description of the asset. Limit to 1000 characters. Required for [Create Asset](#Assets_CreateAsset). |
| `request.assetType` | [AssetsUploadApi.AssetType](#assetsuploadapi-assettype) | No | The asset type. Required for [Create Asset](#Assets_CreateAsset). |
| `request.creationContext` | [CreationContext](#creationcontext) | No |  |
| `request.moderationResult` | [ModerationResult](#moderationresult) | Output only |  |
| `request.published` | `boolean` | No | Whether to publish the asset version created by the request. To check whether the current revision is published, see `isPublished`. |
| `request.icon` | `string` | No | The resource path for the icon. The icon must be an image set to [Open Use](https://create.roblox.com/docs/projects/assets/privacy). To create an Open Use image, set `creationContext.assetPrivacy` to `OpenUse` in [Create Asset](#Assets_CreateAsset). |
| `request.previews` | `Preview[]` | No | A list of previews, each with an asset path and alt text. Previews must be **Image** assets, except for Place assets, which can have one **GamePreviewVideo**, and for Model, MeshPart, and Plugin assets, which can have one **StorePreviewVideo**. Image previews must be set to [Open Use](https://create.roblox.com/docs/projects/assets/privacy). To create an Open Use image, set `creationContext.assetPrivacy` to `OpenUse` in [Create Asset](#Assets_CreateAsset). |
| `request.state` | [State](#state) | No |  |
| `request.facebookSocialLink` | [SocialLink](#sociallink) | No |  |
| `request.twitterSocialLink` | [SocialLink](#sociallink) | No |  |
| `request.youtubeSocialLink` | [SocialLink](#sociallink) | No |  |
| `request.twitchSocialLink` | [SocialLink](#sociallink) | No |  |
| `request.discordSocialLink` | [SocialLink](#sociallink) | No |  |
| `request.githubSocialLink` | [SocialLink](#sociallink) | No |  |
| `request.robloxSocialLink` | [SocialLink](#sociallink) | No |  |
| `request.guildedSocialLink` | [SocialLink](#sociallink) | No |  |
| `request.devForumSocialLink` | [SocialLink](#sociallink) | No |  |
| `request.tryAssetSocialLink` | [SocialLink](#sociallink) | No |  |
| `request.isPublished` | `boolean` | Output only | Whether the current revision of the asset is published. |

Send each property as its own form field, not as a JSON body. A JSON body can fail with 415. Upload `fileContent` as a file. Send `request` as JSON text. See the **Code samples** below.

**Responses:**

- `200`: Returns the Operation ID for checking the creation status. → `Operation`
- `400`: Invalid argument. Failed to parse the request or the file. → `AssetsUploadApi.Status`
- `401`: The API key is not valid for this operation / You don't have the authorization. → `AssetsUploadApi.Status`
- `403`: Doesn't have the required permission. A message such as "User X is unauthorized to create ... as User Y" (or "as Group Y") means the caller can't create this asset type for the creator in `creationContext.creator`, and more scopes won't fix it. If the message lists recourse options, such as `IdVerification`, the account must complete that step first. → `AssetsUploadApi.Status`
- `500`: Server internal error / Unknown error. → `AssetsUploadApi.Status`

**Response fields** (`Operation`)

See [Operation](#operation) in Models.

**Response example:**
```json
{
  "path": "string",
  "operationId": "string",
  "done": false,
  "error": {
    "code": "string",
    "message": "string",
    "details": [
      "..."
    ]
  },
  "response": {
    "path": "string",
    "revisionId": "string",
    "revisionCreateTime": "2024-01-01T00:00:00Z",
    "assetId": "string",
    "displayName": "string",
    "description": "string",
    "assetType": "Image",
    "creationContext": {
      "creator": "...",
      "expectedPrice": 0,
      "creatingUniverseId": 0,
      "assetPrivacy": "Default"
    },
    "moderationResult": {
      "moderationState": "Reviewing"
    },
    "published": false,
    "icon": "string",
    "previews": [
      "..."
    ],
    "state": "Active",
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
    "githubSocialLink": {
      "title": "string",
      "uri": "string"
    },
    "robloxSocialLink": {
      "title": "string",
      "uri": "string"
    },
    "guildedSocialLink": {
      "title": "string",
      "uri": "string"
    },
    "devForumSocialLink": {
      "title": "string",
      "uri": "string"
    },
    "tryAssetSocialLink": {
      "title": "string",
      "uri": "string"
    },
    "isPublished": false
  }
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 120/minute, perOauth2Authorization: 120/minute, perIp: 120/minute

**Code samples:**

*Create Asset:*
```bash
curl --location --request POST 'https://apis.roblox.com/assets/v1/assets' \
--header 'x-api-key: {apiKey}' \
--form 'request="{
  \"assetType\": \"Model\",
  \"displayName\": \"Name\",
  \"description\": \"This is a description\",
  \"creationContext\": {
    \"creator\": {
      \"userId\": \"${userId}\"
    }
  }
}"' \
--form 'fileContent=@"/filepath/model.fbx";type=model/fbx'
```

### GET /assets/v1/assets/{assetId}

Retrieve specific asset metadata. Include the `readMask` parameter for additional asset metadata.

Retrieve specific asset metadata.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `asset:read`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `assetId` | path | `integer` | Yes | The unique identifier of the asset. |
| `readMask` | query | `string[]` | No | Asset metadata fields to retrieve, including the description, display name, icon, social links, and previews. Examples: `description%2CdisplayName`, `previews%2CtwitchSocialLink`. |

**Responses:**

- `200`: Asset resource retrieved successfully. → `AssetsUploadApi.Asset`
- `400`: Malformed request, likely due to an invalid read mask. → `AssetsUploadApi.Status`
- `401`: The API key is not valid for this operation / You don't have the authorization. → `AssetsUploadApi.Status`
- `403`: Doesn't have the required permission. → `AssetsUploadApi.Status`
- `404`: Asset doesn't exist. → `AssetsUploadApi.Status`
- `500`: Server internal error / Unknown error. → `AssetsUploadApi.Status`

**Response fields** (`AssetsUploadApi.Asset`)

See [AssetsUploadApi.Asset](#assetsuploadapi-asset) in Models.

**Response example:**
```json
{
  "path": "string",
  "revisionId": "string",
  "revisionCreateTime": "2024-01-01T00:00:00Z",
  "assetId": "string",
  "displayName": "string",
  "description": "string",
  "assetType": "Image",
  "creationContext": {
    "creator": {
      "userId": "string",
      "groupId": "string",
      "experienceId": "string"
    },
    "expectedPrice": 0,
    "creatingUniverseId": 0,
    "assetPrivacy": "Default"
  },
  "moderationResult": {
    "moderationState": "Reviewing"
  },
  "published": false,
  "icon": "string",
  "previews": [
    {
      "asset": "string",
      "altText": "string"
    }
  ],
  "state": "Active",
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
  "githubSocialLink": {
    "title": "string",
    "uri": "string"
  },
  "robloxSocialLink": {
    "title": "string",
    "uri": "string"
  },
  "guildedSocialLink": {
    "title": "string",
    "uri": "string"
  },
  "devForumSocialLink": {
    "title": "string",
    "uri": "string"
  },
  "tryAssetSocialLink": {
    "title": "string",
    "uri": "string"
  },
  "isPublished": false
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. `404`: Check the ID format and the path. The resource may not exist. 

**Rate Limits:** perApiKeyOwner: 600/minute, perOauth2Authorization: 600/minute, perIp: 600/minute

**Code samples:**

*Get Asset without readMask:*
```bash
curl --location --request GET 'https://apis.roblox.com/assets/v1/assets/{assetId}' \
--header 'x-api-key: {apiKey}'
```

*Get Asset with readMask:*
```bash
curl --location --request GET 'https://apis.roblox.com/assets/v1/assets/{assetId}?readMask={read_mask}' \
--header 'x-api-key: {apiKey}'
```

### PATCH /assets/v1/assets/{assetId}

Updates an asset with provided content and metadata.

Updates an asset's content, metadata, or both. Metadata includes the description, display name, icon, social links, and previews. Updating content creates a new asset version and is supported for **Models** and **Places**. For Places, set `published` to `true` to publish the new version. Icons and previews must be **Image** assets, and icons must have square dimensions.

Provide the `Asset`, binary asset file path, and [content type](/docs/en-us/cloud/guides/usage-assets.md#supported-asset-types-and-limits) in the form data.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `asset:write`, `universe-places:write`, `universe:publish`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `assetId` | path | `integer` | Yes | The unique identifier of the asset. |
| `updateMask` | query | `string[]` | No | Asset metadata fields to update, including the description, display name, icon, and previews. Examples: `description%2CdisplayName`, `previews%2CtwitchSocialLink`. |

**Request Body:** `multipart/form-data` — Type: `object`

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `fileContent` | `string` | No | The binary asset file path and the content type. See [Asset types and limits](/docs/en-us/cloud/guides/usage-assets.md#supported-asset-types-and-limits). |
| `additionalParameters` | `object` | No | Optional: Additional parameters to be sent with the request can be included here. |
| `request` | [AssetsUploadApi.Asset](#assetsuploadapi-asset) | Yes | Asset attributes to update. |
| `request.path` | `string` | No | The returned resource path of the asset. Format: `assets/{assetId}`. Example: `assets/2205400862`. |
| `request.revisionId` | `string` | Output only | *(immutable)* Revision ID of the asset. Equivalent to `versionNumber`. Every change of the asset automatically commits a new version. The format is an integer string. Example: `1`. |
| `request.revisionCreateTime` | `string` | Output only | The creation timestamp of the current revision. |
| `request.assetId` | `string` | No | The unique identifier of the asset. Required for [Update Asset](#Assets_UpdateAsset). |
| `request.displayName` | `string` | No | Display name of the asset. Required for [Create Asset](#Assets_CreateAsset). |
| `request.description` | `string` | No | The description of the asset. Limit to 1000 characters. Required for [Create Asset](#Assets_CreateAsset). |
| `request.assetType` | [AssetsUploadApi.AssetType](#assetsuploadapi-assettype) | No | The asset type. Required for [Create Asset](#Assets_CreateAsset). |
| `request.creationContext` | [CreationContext](#creationcontext) | No |  |
| `request.moderationResult` | [ModerationResult](#moderationresult) | Output only |  |
| `request.published` | `boolean` | No | Whether to publish the asset version created by the request. To check whether the current revision is published, see `isPublished`. |
| `request.icon` | `string` | No | The resource path for the icon. The icon must be an image set to [Open Use](https://create.roblox.com/docs/projects/assets/privacy). To create an Open Use image, set `creationContext.assetPrivacy` to `OpenUse` in [Create Asset](#Assets_CreateAsset). |
| `request.previews` | `Preview[]` | No | A list of previews, each with an asset path and alt text. Previews must be **Image** assets, except for Place assets, which can have one **GamePreviewVideo**, and for Model, MeshPart, and Plugin assets, which can have one **StorePreviewVideo**. Image previews must be set to [Open Use](https://create.roblox.com/docs/projects/assets/privacy). To create an Open Use image, set `creationContext.assetPrivacy` to `OpenUse` in [Create Asset](#Assets_CreateAsset). |
| `request.state` | [State](#state) | No |  |
| `request.facebookSocialLink` | [SocialLink](#sociallink) | No |  |
| `request.twitterSocialLink` | [SocialLink](#sociallink) | No |  |
| `request.youtubeSocialLink` | [SocialLink](#sociallink) | No |  |
| `request.twitchSocialLink` | [SocialLink](#sociallink) | No |  |
| `request.discordSocialLink` | [SocialLink](#sociallink) | No |  |
| `request.githubSocialLink` | [SocialLink](#sociallink) | No |  |
| `request.robloxSocialLink` | [SocialLink](#sociallink) | No |  |
| `request.guildedSocialLink` | [SocialLink](#sociallink) | No |  |
| `request.devForumSocialLink` | [SocialLink](#sociallink) | No |  |
| `request.tryAssetSocialLink` | [SocialLink](#sociallink) | No |  |
| `request.isPublished` | `boolean` | Output only | Whether the current revision of the asset is published. |

Send each property as its own form field, not as a JSON body. A JSON body can fail with 415. For `PATCH /assets/v1/assets/{assetId}`, a JSON body can also return 404 with an empty body even when the asset exists. Upload `fileContent` as a file. Send `request` as JSON text. See the **Code samples** below.

**Responses:**

- `200`: Returns the Operation ID for checking the update status / Returns the updated metadata fields. → `Operation`
- `400`: Invalid argument. Failed to parse the request or the file. → `AssetsUploadApi.Status`
- `401`: The API key is not valid for this operation / You don't have the authorization. → `AssetsUploadApi.Status`
- `403`: Doesn't have the required permission. → `AssetsUploadApi.Status`
- `500`: Server internal error / Unknown error. → `AssetsUploadApi.Status`

**Response fields** (`Operation`)

See [Operation](#operation) in Models.

**Response example:**
```json
{
  "path": "string",
  "operationId": "string",
  "done": false,
  "error": {
    "code": "string",
    "message": "string",
    "details": [
      "..."
    ]
  },
  "response": {
    "path": "string",
    "revisionId": "string",
    "revisionCreateTime": "2024-01-01T00:00:00Z",
    "assetId": "string",
    "displayName": "string",
    "description": "string",
    "assetType": "Image",
    "creationContext": {
      "creator": "...",
      "expectedPrice": 0,
      "creatingUniverseId": 0,
      "assetPrivacy": "Default"
    },
    "moderationResult": {
      "moderationState": "Reviewing"
    },
    "published": false,
    "icon": "string",
    "previews": [
      "..."
    ],
    "state": "Active",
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
    "githubSocialLink": {
      "title": "string",
      "uri": "string"
    },
    "robloxSocialLink": {
      "title": "string",
      "uri": "string"
    },
    "guildedSocialLink": {
      "title": "string",
      "uri": "string"
    },
    "devForumSocialLink": {
      "title": "string",
      "uri": "string"
    },
    "tryAssetSocialLink": {
      "title": "string",
      "uri": "string"
    },
    "isPublished": false
  }
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 120/minute, perOauth2Authorization: 120/minute, perIp: 120/minute

**Code samples:**

*Update Content Only and Create a New Version:*
```bash
curl --location --request PATCH 'https://apis.roblox.com/assets/v1/assets/{assetId}' \
--header 'x-api-key: {apiKey}' \
--form 'request="{\"assetId\": {assetId} }"' \
--form 'fileContent="@\"{file-path}\""'
```

*Update Content and Metadata:*
```bash
curl --location --request PATCH 'https://apis.roblox.com/assets/v1/assets/{assetId}?updateMask=description%2CdisplayName' \
--header 'x-api-key: {apiKey}' \
--form 'request="{
    \"assetType\": \"{assetType}\",
    \"assetId\": {assetId},
    \"displayName\": \"{new display name}\",
    \"description\": \"{new description}\",
    \"creationContext\": {
        \"creator\": {
            \"userId\": {userId}
        },
        \"expectedPrice\":{expectedPrice}
    },
}"' \
--form 'fileContent=@\"{file-path}\"'
```

*Update a List of Previews:*
```bash
curl --location --request PATCH 'https://apis.roblox.com/assets/v1/assets/{assetId}?updateMask=previews' \
--header 'x-api-key: {apiKey}' \
--form 'request="{\"assetId\": \"{assetId}\", \"previews\": [{\"asset\": \"assets/123\", \"altText\": \"Your alt text.\"}]}"'
```

*Update Social Links:*
```bash
curl --location --request PATCH 'https://apis.roblox.com/assets/v1/assets/{assetId}?updateMask=twitchSocialLink%2CgithubSocialLink' \
--header 'x-api-key: {apiKey}' \
--form 'request="{\"assetId\": \"{assetId}\", \"twitchSocialLink\": {\"title\": \"Optional title\", \"uri\": \"https://twitch.tv/your-channel\"}, \"githubSocialLink\": {\"title\": \"Optional title\", \"uri\": \"https://github.com/your-repo\"}}"'
```

### GET /assets/v1/assets/{assetId}/versions

List Asset Versions of an Asset

List all versions of a specific asset, with optional pagination.

A place ID is also its asset ID, so this lists a place's saved versions. Versions with `published` set to `true` were published.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `asset:read`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `assetId` | path | `integer` | Yes | The unique identifier of the asset. |
| `maxPageSize` | query | `integer` | No | Specifies the number of asset versions to include in the response. Valid values range from 1 to 50 (inclusive). Defaults to 8 when not provided. |
| `pageToken` | query | `string` | No | A token for pagination. The value is obtained from a previous request and allows for retrieving the next page of asset versions. |
| `filter` | query | `string` | No | This field may be set in order to filter the asset versions returned.  Supports the following subset of CEL: * Only `published == true` is supported (`published == false` and single `=` are not supported). |

**Responses:**

- `200`: Asset versions listed successfully. → `ListAssetVersionsResponse`
- `400`: Bad request - invalid parameters. → `AssetsUploadApi.Status`
- `403`: Forbidden - API key without Read scope or user doesn't have access. → `AssetsUploadApi.Status`
- `404`: Asset not found. → `AssetsUploadApi.Status`

**Response fields** (`ListAssetVersionsResponse`)

See [ListAssetVersionsResponse](#listassetversionsresponse) in Models.

**Response example:**
```json
{
  "assetVersions": [
    {
      "path": "string",
      "createTime": "2024-01-01T00:00:00Z",
      "creationContext": "...",
      "moderationResult": "...",
      "published": false
    }
  ],
  "nextPageToken": "string"
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `403`: Verify your API key has the required scopes listed above. `404`: Check the ID format and the path. The resource may not exist. 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 100/minute

**Code samples:**

*List Asset Versions:*
```bash
curl --location 'https://apis.roblox.com/assets/v1/assets/{assetid}/versions?pageToken=&maxPageSize=' \
--header 'x-api-key: {apiKey}'
```

### GET /assets/v1/assets/{assetId}/versions/{versionNumber}

Get Asset Version

Retrieve a specific asset version by the asset ID and the version number.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `asset:read`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `assetId` | path | `integer` | Yes | The unique identifier of the asset. |
| `versionNumber` | path | `integer` | Yes | The version number. |

**Responses:**

- `200`: Asset version retrieved successfully. → `AssetVersion`
- `403`: Forbidden - API key without Read scope or user doesn't have access. → `AssetsUploadApi.Status`
- `404`: Asset or Asset Version not found. → `AssetsUploadApi.Status`

**Response fields** (`AssetVersion`)

See [AssetVersion](#assetversion) in Models.

**Response example:**
```json
{
  "path": "string",
  "createTime": "2024-01-01T00:00:00Z",
  "creationContext": {
    "creator": {
      "userId": "string",
      "groupId": "string",
      "experienceId": "string"
    },
    "expectedPrice": 0,
    "creatingUniverseId": 0,
    "assetPrivacy": "Default"
  },
  "moderationResult": {
    "moderationState": "Reviewing"
  },
  "published": false
}
```

**Error handling:** `403`: Verify your API key has the required scopes listed above. `404`: Check the ID format and the path. The resource may not exist. 

**Rate Limits:** perApiKeyOwner: 600/minute, perOauth2Authorization: 600/minute, perIp: 600/minute

**Code samples:**

*Get Asset Version:*
```bash
curl --location 'https://apis.roblox.com/assets/v1/assets/{assetId}/versions/{versionNumber}' \
--header 'x-api-key: {apiKey}'
```

### POST /assets/v1/assets/{assetId}/versions:rollback

Rollback an asset to a previous version.

Rollback an asset to a specific previous version.

Provide the asset version path in the request body.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `asset:write`, `universe-places:write`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `assetId` | path | `integer` | Yes | The unique identifier of the asset. |

**Request Body:** `application/json` — Type: `RollbackAssetVersionRequest`

See [RollbackAssetVersionRequest](#rollbackassetversionrequest) in Models.

**Request example:**
```json
{
  "assetVersion": "string"
}
```

**Responses:**

- `200`: Asset rolled back successfully. → `AssetVersion`
- `400`: Bad request - invalid request body. → `AssetsUploadApi.Status`
- `403`: Forbidden - API key without Write scope or user doesn't have access. → `AssetsUploadApi.Status`
- `404`: Asset or Asset Version not found. → `AssetsUploadApi.Status`

**Response fields** (`AssetVersion`)

See [AssetVersion](#assetversion) in Models.

**Response example:**
```json
{
  "path": "string",
  "createTime": "2024-01-01T00:00:00Z",
  "creationContext": {
    "creator": {
      "userId": "string",
      "groupId": "string",
      "experienceId": "string"
    },
    "expectedPrice": 0,
    "creatingUniverseId": 0,
    "assetPrivacy": "Default"
  },
  "moderationResult": {
    "moderationState": "Reviewing"
  },
  "published": false
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `403`: Verify your API key has the required scopes listed above. `404`: Check the ID format and the path. The resource may not exist. 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 100/minute

**Code samples:**

*Rollback Asset Versions:*
```bash
curl --location 'https://apis.roblox.com/assets/v1/assets/{assetid}/versions:rollback' \
--header 'x-api-key: {apiKey}' \
--header 'Content-Type: application/json' \
--data '{\"assetVersion\":\"assets/{assetId}/versions/{versionNumber}\"}'
```

### POST /assets/v1/assets/{assetId}:archive

Archives the asset.

Archives the asset. Only `Audio`, `Decal`, `MeshPart`, and `Video` assets can be archived; other asset types (such as `Image`, `Model`, `Animation`, `Plugin`, and `Place`) cannot be archived and return `400`. Archived assets disappear from the website and are no longer usable or visible in Roblox experiences, but you can [restore](#Assets_RestoreAsset) them.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `asset:write`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `assetId` | path | `integer` | Yes | The unique identifier of the asset. |

**Responses:**

- `200`: Asset archived successfully. → `AssetsUploadApi.Asset`
- `400`: Bad request - invalid request or asset type cannot be archived. Only Audio, Decal, MeshPart, and Video assets can be archived. → `AssetsUploadApi.Status`
- `401`: The API key is not valid for this operation / You don't have the authorization. → `AssetsUploadApi.Status`
- `403`: Forbidden - API key without Write scope or user doesn't have access. → `AssetsUploadApi.Status`
- `404`: Asset not found. → `AssetsUploadApi.Status`

**Response fields** (`AssetsUploadApi.Asset`)

See [AssetsUploadApi.Asset](#assetsuploadapi-asset) in Models.

**Response example:**
```json
{
  "path": "string",
  "revisionId": "string",
  "revisionCreateTime": "2024-01-01T00:00:00Z",
  "assetId": "string",
  "displayName": "string",
  "description": "string",
  "assetType": "Image",
  "creationContext": {
    "creator": {
      "userId": "string",
      "groupId": "string",
      "experienceId": "string"
    },
    "expectedPrice": 0,
    "creatingUniverseId": 0,
    "assetPrivacy": "Default"
  },
  "moderationResult": {
    "moderationState": "Reviewing"
  },
  "published": false,
  "icon": "string",
  "previews": [
    {
      "asset": "string",
      "altText": "string"
    }
  ],
  "state": "Active",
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
  "githubSocialLink": {
    "title": "string",
    "uri": "string"
  },
  "robloxSocialLink": {
    "title": "string",
    "uri": "string"
  },
  "guildedSocialLink": {
    "title": "string",
    "uri": "string"
  },
  "devForumSocialLink": {
    "title": "string",
    "uri": "string"
  },
  "tryAssetSocialLink": {
    "title": "string",
    "uri": "string"
  },
  "isPublished": false
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. `404`: Check the ID format and the path. The resource may not exist. 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 100/minute

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/assets/v1/assets/{ASSETID}:archive"
```

### PATCH /assets/v1/assets/{assetId}:multipartUpload

Starts a multipart upload operation to update assets.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `asset:write`, `universe-places:write`, `universe:publish`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `assetId` | path | `integer` | Yes |  |

**Request Body:** `application/json` — Type: `MultipartUploadStartRequest`

See [MultipartUploadStartRequest](#multipartuploadstartrequest) in Models.

**Request example:**
```json
{
  "asset": {
    "path": "string",
    "assetId": "string",
    "displayName": "string",
    "description": "string",
    "assetType": "Image",
    "creationContext": {
      "creator": "...",
      "expectedPrice": 0,
      "assetPrivacy": "Default"
    },
    "published": false,
    "icon": "string",
    "previews": [
      "..."
    ],
    "state": "Active",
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
    "githubSocialLink": {
      "title": "string",
      "uri": "string"
    },
    "robloxSocialLink": {
      "title": "string",
      "uri": "string"
    },
    "guildedSocialLink": {
      "title": "string",
      "uri": "string"
    },
    "devForumSocialLink": {
      "title": "string",
      "uri": "string"
    },
    "tryAssetSocialLink": {
      "title": "string",
      "uri": "string"
    }
  },
  "file": {
    "contentType": "string",
    "filesize": 0,
    "md5Checksum": "string",
    "chunkPlan": [
      0
    ]
  },
  "additionalParameters": "..."
}
```

**Responses:**

- `200`: OK → `MultipartUploadStartResponse`
- `400`: Bad Request → `AssetsUploadApi.Status`
- `401`: Unauthorized → `AssetsUploadApi.Status`
- `403`: Forbidden → `AssetsUploadApi.Status`

**Response fields** (`MultipartUploadStartResponse`)

See [MultipartUploadStartResponse](#multipartuploadstartresponse) in Models.

**Response example:**
```json
{
  "operationPath": "string",
  "uploadUrls": [
    {
      "httpVerb": "string",
      "url": "string",
      "expirationTimeMs": "string",
      "chunkNum": "string",
      "contentStart": "string",
      "contentLength": "string"
    }
  ]
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 100/minute

**Example:**
```bash
curl -X PATCH -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/assets/v1/assets/{ASSETID}:multipartUpload" \
  -H "Content-Type: application/json" \
  -d '{"file":{"contentType":"string","filesize":0,"md5Checksum":"string","chunkPlan":[0]},"additionalParameters":"..."}'
```

### POST /assets/v1/assets/{assetId}:restore

Restores an archived asset.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `asset:write`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `assetId` | path | `integer` | Yes | The unique identifier of the asset. |

**Responses:**

- `200`: Asset restored successfully. → `AssetsUploadApi.Asset`
- `400`: Bad request - invalid request. → `AssetsUploadApi.Status`
- `401`: The API key is not valid for this operation / You don't have the authorization. → `AssetsUploadApi.Status`
- `403`: Forbidden - API key without Write scope or user doesn't have access. → `AssetsUploadApi.Status`
- `404`: Asset not found. → `AssetsUploadApi.Status`

**Response fields** (`AssetsUploadApi.Asset`)

See [AssetsUploadApi.Asset](#assetsuploadapi-asset) in Models.

**Response example:**
```json
{
  "path": "string",
  "revisionId": "string",
  "revisionCreateTime": "2024-01-01T00:00:00Z",
  "assetId": "string",
  "displayName": "string",
  "description": "string",
  "assetType": "Image",
  "creationContext": {
    "creator": {
      "userId": "string",
      "groupId": "string",
      "experienceId": "string"
    },
    "expectedPrice": 0,
    "creatingUniverseId": 0,
    "assetPrivacy": "Default"
  },
  "moderationResult": {
    "moderationState": "Reviewing"
  },
  "published": false,
  "icon": "string",
  "previews": [
    {
      "asset": "string",
      "altText": "string"
    }
  ],
  "state": "Active",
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
  "githubSocialLink": {
    "title": "string",
    "uri": "string"
  },
  "robloxSocialLink": {
    "title": "string",
    "uri": "string"
  },
  "guildedSocialLink": {
    "title": "string",
    "uri": "string"
  },
  "devForumSocialLink": {
    "title": "string",
    "uri": "string"
  },
  "tryAssetSocialLink": {
    "title": "string",
    "uri": "string"
  },
  "isPublished": false
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. `404`: Check the ID format and the path. The resource may not exist. 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 100/minute

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/assets/v1/assets/{ASSETID}:restore"
```

### POST /assets/v1/assets:multipartUpload

Starts a multipart upload operation to create assets.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `asset:write`

**Request Body:** `application/json` — Type: `MultipartUploadStartRequest`

See [MultipartUploadStartRequest](#multipartuploadstartrequest) in Models.

**Request example:**
```json
{
  "asset": {
    "path": "string",
    "assetId": "string",
    "displayName": "string",
    "description": "string",
    "assetType": "Image",
    "creationContext": {
      "creator": "...",
      "expectedPrice": 0,
      "assetPrivacy": "Default"
    },
    "published": false,
    "icon": "string",
    "previews": [
      "..."
    ],
    "state": "Active",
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
    "githubSocialLink": {
      "title": "string",
      "uri": "string"
    },
    "robloxSocialLink": {
      "title": "string",
      "uri": "string"
    },
    "guildedSocialLink": {
      "title": "string",
      "uri": "string"
    },
    "devForumSocialLink": {
      "title": "string",
      "uri": "string"
    },
    "tryAssetSocialLink": {
      "title": "string",
      "uri": "string"
    }
  },
  "file": {
    "contentType": "string",
    "filesize": 0,
    "md5Checksum": "string",
    "chunkPlan": [
      0
    ]
  },
  "additionalParameters": "..."
}
```

**Responses:**

- `200`: OK → `MultipartUploadStartResponse`
- `400`: Bad Request → `AssetsUploadApi.Status`
- `401`: Unauthorized → `AssetsUploadApi.Status`
- `403`: Forbidden → `AssetsUploadApi.Status`

**Response fields** (`MultipartUploadStartResponse`)

See [MultipartUploadStartResponse](#multipartuploadstartresponse) in Models.

**Response example:**
```json
{
  "operationPath": "string",
  "uploadUrls": [
    {
      "httpVerb": "string",
      "url": "string",
      "expirationTimeMs": "string",
      "chunkNum": "string",
      "contentStart": "string",
      "contentLength": "string"
    }
  ]
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 100/minute

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/assets/v1/assets:multipartUpload" \
  -H "Content-Type: application/json" \
  -d '{"file":{"contentType":"string","filesize":0,"md5Checksum":"string","chunkPlan":[0]},"additionalParameters":"..."}'
```

### GET /assets/v1/operations/{operationId}

Get the result of an asset creation or update.

Get the result of an asset creation or update using the returned Operation ID.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `asset:write`, `universe-places:write`, `universe:publish`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `operationId` | path | `string` | Yes | The unique identifier of the operation. |

**Responses:**

- `200`: Operation result retrieved successfully. → `Operation`
- `400`: Invalid argument. Failed to parse the request or the file. → `AssetsUploadApi.Status`
- `401`: The API key is not valid for this operation / You don't have the authorization. → `AssetsUploadApi.Status`
- `403`: Doesn't have the required permission. → `AssetsUploadApi.Status`
- `500`: Server internal error / Unknown error. → `AssetsUploadApi.Status`

**Response fields** (`Operation`)

See [Operation](#operation) in Models.

**Response example:**
```json
{
  "path": "string",
  "operationId": "string",
  "done": false,
  "error": {
    "code": "string",
    "message": "string",
    "details": [
      "..."
    ]
  },
  "response": {
    "path": "string",
    "revisionId": "string",
    "revisionCreateTime": "2024-01-01T00:00:00Z",
    "assetId": "string",
    "displayName": "string",
    "description": "string",
    "assetType": "Image",
    "creationContext": {
      "creator": "...",
      "expectedPrice": 0,
      "creatingUniverseId": 0,
      "assetPrivacy": "Default"
    },
    "moderationResult": {
      "moderationState": "Reviewing"
    },
    "published": false,
    "icon": "string",
    "previews": [
      "..."
    ],
    "state": "Active",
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
    "githubSocialLink": {
      "title": "string",
      "uri": "string"
    },
    "robloxSocialLink": {
      "title": "string",
      "uri": "string"
    },
    "guildedSocialLink": {
      "title": "string",
      "uri": "string"
    },
    "devForumSocialLink": {
      "title": "string",
      "uri": "string"
    },
    "tryAssetSocialLink": {
      "title": "string",
      "uri": "string"
    },
    "isPublished": false
  }
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 300/minute, perOauth2Authorization: 300/minute, perIp: 300/minute

**Code samples:**

*Get Operation:*
```bash
curl --location 'https://apis.roblox.com/assets/v1/operations/{operationId}' \
--header 'x-api-key: {apiKey}'
```

### DELETE /assets/v1/operations/{operationId}:multipartUpload

Abort a multipart asset upload.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `asset:write`, `universe-places:write`, `universe:publish`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `operationId` | path | `string` | Yes |  |

**Responses:**

- `200`: OK
- `400`: Bad Request → `AssetsUploadApi.Status`
- `401`: Unauthorized → `AssetsUploadApi.Status`
- `403`: Forbidden → `AssetsUploadApi.Status`

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 100/minute

**Example:**
```bash
curl -X DELETE -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/assets/v1/operations/{OPERATIONID}:multipartUpload"
```

### POST /assets/v1/operations/{operationId}:multipartUploadChunkComplete

Records a chunk upload complete.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `asset:write`, `universe-places:write`, `universe:publish`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `operationId` | path | `string` | Yes |  |

**Request Body:** `application/json` — Type: `MultipartUploadChunkCompleteRequest`

See [MultipartUploadChunkCompleteRequest](#multipartuploadchunkcompleterequest) in Models.

**Request example:**
```json
{
  "chunkNum": 0,
  "eTag": "string"
}
```

**Responses:**

- `200`: OK
- `400`: Bad Request → `AssetsUploadApi.Status`
- `401`: Unauthorized → `AssetsUploadApi.Status`
- `403`: Forbidden → `AssetsUploadApi.Status`

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 100/minute

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/assets/v1/operations/{OPERATIONID}:multipartUploadChunkComplete" \
  -H "Content-Type: application/json" \
  -d '{
  "chunkNum": 0,
  "eTag": "string"
}'
```

### POST /assets/v1/operations/{operationId}:multipartUploadComplete

Records a multipart upload complete and returns a URL to poll the status.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `asset:write`, `universe-places:write`, `universe:publish`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `operationId` | path | `string` | Yes |  |

**Responses:**

- `200`: OK → `Operation`
- `400`: Bad Request → `AssetsUploadApi.Status`
- `401`: Unauthorized → `AssetsUploadApi.Status`
- `403`: Forbidden → `AssetsUploadApi.Status`

**Response fields** (`Operation`)

See [Operation](#operation) in Models.

**Response example:**
```json
{
  "path": "string",
  "operationId": "string",
  "done": false,
  "error": {
    "code": "string",
    "message": "string",
    "details": [
      "..."
    ]
  },
  "response": {
    "path": "string",
    "revisionId": "string",
    "revisionCreateTime": "2024-01-01T00:00:00Z",
    "assetId": "string",
    "displayName": "string",
    "description": "string",
    "assetType": "Image",
    "creationContext": {
      "creator": "...",
      "expectedPrice": 0,
      "creatingUniverseId": 0,
      "assetPrivacy": "Default"
    },
    "moderationResult": {
      "moderationState": "Reviewing"
    },
    "published": false,
    "icon": "string",
    "previews": [
      "..."
    ],
    "state": "Active",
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
    "githubSocialLink": {
      "title": "string",
      "uri": "string"
    },
    "robloxSocialLink": {
      "title": "string",
      "uri": "string"
    },
    "guildedSocialLink": {
      "title": "string",
      "uri": "string"
    },
    "devForumSocialLink": {
      "title": "string",
      "uri": "string"
    },
    "tryAssetSocialLink": {
      "title": "string",
      "uri": "string"
    },
    "isPublished": false
  }
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 100/minute

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/assets/v1/operations/{OPERATIONID}:multipartUploadComplete"
```

### POST /cloud/v2/universes/{universe_id}:generateSpeechAsset

Generate Speech Asset

Generates an English speech audio asset from the specified text.

The response returns an `Operation` object that must be prefixed with
`/assets/v1`. For example, the URL to discover the result of the operation
could be
`https://apis.roblox.com/assets/v1/operations/8b42ef30-9c17-4526-b8cf-2ff0136ca94d`.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `universe:write`, `asset:read`, `asset:write`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universe_id` | path | `string` | Yes | The universe ID. |

**Request Body:** `application/json` — Type: `GenerateSpeechAssetRequest`

See [GenerateSpeechAssetRequest](#generatespeechassetrequest) in Models.

**Request example:**
```json
{
  "text": "string",
  "speechStyle": {
    "voiceId": "string",
    "pitch": 0,
    "speed": 0
  }
}
```

**Responses:**

- `200`: OK → `TextToSpeechService.Operation`

**Response fields** (`TextToSpeechService.Operation`)

See [TextToSpeechService.Operation](#texttospeechservice-operation) in Models.

**Response example:**
```json
{
  "path": "string",
  "metadata": "...",
  "done": false,
  "error": {
    "code": 0,
    "message": "string",
    "details": [
      "..."
    ]
  },
  "response": "..."
}
```

**Rate Limits:** perApiKeyOwner: 4/second, perOauth2Authorization: 4/second, perIp: 4/second

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud/v2/universes/{UNIVERSE_ID}:generateSpeechAsset" \
  -H "Content-Type: application/json" \
  -d '{
  "text": "string",
  "speechStyle": {
    "voiceId": "string",
    "pitch": 0,
    "speed": 0
  }
}'
```

### GET /cloud/v2/users/{user_id}/asset-quotas

List Asset Quotas

Returns a list of asset quotas.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `asset:read`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `user_id` | path | `integer` | Yes | The user ID. |
| `maxPageSize` | query | `integer` | No | The maximum number of asset quotas to return. The service might return fewer than this value. If unspecified, at most 10 asset quotas are returned. The maximum value is 100 and higher values are set to 100. |
| `pageToken` | query | `string` | No | A page token, received from a previous call, to retrieve a subsequent page.  When paginating, all other parameters provided to the subsequent call must match the call that provided the page token. |
| `filter` | query | `string` | No | This field may be set in order to filter the resources returned.  Supports the following subset of CEL: * Only the `quotaType` and `assetType` fields are supported. * Only the `==` and `&&` operator are supported.  For example:   `quotaType == RateLimitUpload && assetType == Audio` |

**Responses:**

- `200`: OK → `ListAssetQuotasResponse`
- `400`: Bad Request → `AssetsUploadApi.Status`
- `401`: Unauthorized → `AssetsUploadApi.Status`
- `403`: Forbidden → `AssetsUploadApi.Status`

**Response fields** (`ListAssetQuotasResponse`)

See [ListAssetQuotasResponse](#listassetquotasresponse) in Models.

**Response example:**
```json
{
  "assetQuotas": [
    {
      "path": "string",
      "quotaType": "RATE_LIMIT_UPLOAD",
      "assetType": "IMAGE",
      "usage": "string",
      "capacity": "string",
      "period": "MONTH",
      "usageResetTime": "2024-01-01T00:00:00Z"
    }
  ],
  "nextPageToken": "string"
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 60/minute, perOauth2Authorization: 60/minute, perIp: 60/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud/v2/users/{USER_ID}/asset-quotas"
```

### POST /creator-asset-tooling-api/v1/deep-copy

Creates a deep copy of an asset.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `creator-store-product:write`

**Request Body:** `application/json` — Type: `CreateDeepCopyRequest`

See [CreateDeepCopyRequest](#createdeepcopyrequest) in Models.

**Request example:**
```json
{
  "sourceAssetIdentifier": {
    "sourceAssetId": 0,
    "sourceAssetVersionNumber": 0
  },
  "destinationAssetName": "string"
}
```

**Responses:**

- `200`: OK → `CreateDeepCopyResponse`
- `400`: Bad Request → `CreatorAssetToolingApi.OperationErrorResponse`
- `409`: Conflict → `CreateDeepCopyResponse`

**Response fields** (`CreateDeepCopyResponse`)

See [CreateDeepCopyResponse](#createdeepcopyresponse) in Models.

**Response example:**
```json
{
  "operationType": "DeepCopy",
  "operationId": "string",
  "operationError": {
    "operationErrorCode": "UnknownError",
    "operationErrorMessage": "string"
  }
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. 

**Rate Limits:** perApiKeyOwner: 10/minute, perIpApiKeyOverride: 100/minute

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/creator-asset-tooling-api/v1/deep-copy" \
  -H "Content-Type: application/json" \
  -d '{
  "sourceAssetIdentifier": {
    "sourceAssetId": 0,
    "sourceAssetVersionNumber": 0
  },
  "destinationAssetName": "string"
}'
```

### POST /creator-asset-tooling-api/v1/dependencies

Gets the dependencies for an asset.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `asset-permissions:read`

**Request Body:** `application/json` — Type: `GetAssetDependenciesRequest`

See [GetAssetDependenciesRequest](#getassetdependenciesrequest) in Models.

**Request example:**
```json
{
  "sourceAssetIdentifier": {
    "sourceAssetId": 0,
    "sourceAssetVersionNumber": 0
  },
  "pageSize": 0,
  "pageToken": "string",
  "filter": {
    "childAssetType": "Image",
    "childAccessReason": "NoPermission"
  }
}
```

**Responses:**

- `200`: OK → `GetAssetDependenciesPageResponse`
- `400`: Bad Request → `CreatorAssetToolingApi.OperationErrorResponse`

**Response fields** (`GetAssetDependenciesPageResponse`)

See [GetAssetDependenciesPageResponse](#getassetdependenciespageresponse) in Models.

**Response example:**
```json
{
  "results": [
    {
      "assetId": "...",
      "accessStatus": "Restricted",
      "accessReason": "NoPermission"
    }
  ],
  "sourceAssetVersionNumber": 0,
  "hasMore": false,
  "nextPageToken": "string"
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. 

**Rate Limits:** perApiKeyOwner: 100/minute, perIpApiKeyOverride: 1000/minute

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/creator-asset-tooling-api/v1/dependencies" \
  -H "Content-Type: application/json" \
  -d '{
  "sourceAssetIdentifier": {
    "sourceAssetId": 0,
    "sourceAssetVersionNumber": 0
  },
  "pageSize": 0,
  "pageToken": "string",
  "filter": {
    "childAssetType": "Image",
    "childAccessReason": "NoPermission"
  }
}'
```

### POST /creator-asset-tooling-api/v1/status

Gets the status of an asset operation.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `creator-store-product:read`

**Request Body:** `application/json` — Type: `GetStatusRequest`

See [GetStatusRequest](#getstatusrequest) in Models.

**Request example:**
```json
{
  "operationType": "DeepCopy",
  "operationId": "string",
  "sourceAssetIdentifier": {
    "sourceAssetId": 0,
    "sourceAssetVersionNumber": 0
  }
}
```

**Responses:**

- `200`: OK → `GetDeepCopyOperationStatusResponse`
- `400`: Bad Request → `CreatorAssetToolingApi.OperationErrorResponse`

**Response fields** (`GetDeepCopyOperationStatusResponse`)

See [GetDeepCopyOperationStatusResponse](#getdeepcopyoperationstatusresponse) in Models.

**Response example:**
```json
{
  "status": "InProgress",
  "result": {
    "sourceAssetIdentifier": {
      "sourceAssetId": 0,
      "sourceAssetVersionNumber": 0
    },
    "destinationAssetId": 0
  },
  "operationError": {
    "operationErrorCode": "UnknownError",
    "operationErrorMessage": "string"
  }
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. 

**Rate Limits:** perApiKeyOwner: 60/minute, perIpApiKeyOverride: 100/minute

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/creator-asset-tooling-api/v1/status" \
  -H "Content-Type: application/json" \
  -d '{
  "operationType": "DeepCopy",
  "operationId": "string",
  "sourceAssetIdentifier": {
    "sourceAssetId": 0,
    "sourceAssetVersionNumber": 0
  }
}'
```

### GET /legacy-localization-tables/v1/localization-table/tables/{assetId}

Get table information by the assetId of the table.

**Auth:** API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `legacy-universe:manage`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `assetId` | path | `integer` | Yes | The asset id associated with the table. |

**Responses:**

- `200`: OK → `Roblox.LocalizationTables.Api.GetTableResponse`
- `400`: 12: Invalid asset id.
- `401`: 0: Authorization has been denied for this request.
- `403`: 2: You do not have permission to get this table.

**Response fields** (`Roblox.LocalizationTables.Api.GetTableResponse`)

See [Roblox.LocalizationTables.Api.GetTableResponse](#roblox-localizationtables-api-gettableresponse) in Models.

**Response example:**
```json
{
  "id": "string",
  "name": "string",
  "ownerType": "User",
  "ownerId": 0,
  "assetId": 0
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 100/minute, perOauth2Authorization: 100/minute, perIp: 500/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/legacy-localization-tables/v1/localization-table/tables/{ASSETID}"
```

### GET /studio-plugin-api/v1/plugins

Gets plugin details by ids.

Returns metadata for the requested third-party plugins.

**Auth:** API Key (`x-api-key` header)

**Scopes:** `studio.plugin:read`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `pluginIds` | query | `integer[]` | No | The plugin ids. |

**Responses:**

- `200`: OK → `PluginResponseApiListResponse`
- `400`: Bad Request

**Response fields** (`PluginResponseApiListResponse`)

See [PluginResponseApiListResponse](#pluginresponseapilistresponse) in Models.

**Response example:**
```json
{
  "data": [
    {
      "id": 0,
      "name": "string",
      "description": "string",
      "commentsEnabled": false,
      "versionId": 0,
      "created": "2024-01-01T00:00:00Z",
      "updated": "2024-01-01T00:00:00Z"
    }
  ]
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. 

**Rate Limits:** perApiKeyOwner: 100/minute, perIpApiKeyOverride: 100/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/studio-plugin-api/v1/plugins"
```

### GET /toolbox-service/v1/voting/vote

Used to check if the vote exists

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `feedback.vote:read`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `assetId` | query | `integer` | Yes | The ID of the asset on which the vote is cast upon |
| `assetType` | query | `CategoryType` | Yes | The type of the asset eg: Model, Plugin" Valid values: `3`, `10`, `13`, `24`, `38`, `40`, `62`, `73`, `300`, `301`, `302`, `1001`, `1002` |

**Responses:**

- `200`: OK → `GetVoteResponse`

**Response fields** (`GetVoteResponse`)

See [GetVoteResponse](#getvoteresponse) in Models.

**Response example:**
```json
{
  "userVote": false
}
```

**Rate Limits:** perApiKeyOwner: 300/minute, perIpApiKeyOverride: 5000/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/toolbox-service/v1/voting/vote?assetId={VALUE}&assetType={VALUE}"
```

### GET /toolbox-service/v2/assets/{id}

Get Creator Store Asset Details

Get details for a single Creator Store asset.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header) or OAuth 2.0 Bearer token

**Scopes:** `creator-store-product:read`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `id` | path | `integer` | Yes | The asset ID to retrieve details for. |

**Responses:**

- `200`: OK → `CreatorStoreAsset`
- `403`: Forbidden → `any`
- `404`: Not Found → `any`
- `429`: Too Many Requests → `any`

**Response fields** (`CreatorStoreAsset`)

See [CreatorStoreAsset](#creatorstoreasset) in Models.

**Response example:**
```json
{
  "voting": {
    "showVotes": false,
    "upVotes": 0,
    "downVotes": 0,
    "canVote": false,
    "userVote": false,
    "hasVoted": false,
    "voteCount": 0,
    "upVotePercent": 0
  },
  "creator": {
    "creator": "string",
    "userId": 0,
    "groupId": 0,
    "name": "string",
    "verified": false,
    "latestGroupUpdaterUserId": 0,
    "latestGroupUpdaterUserName": "string"
  },
  "creatorStoreProduct": {
    "purchasePrice": {
      "currencyCode": "string",
      "quantity": "..."
    },
    "purchasable": false
  },
  "asset": "..."
}
```

**Error handling:** `403`: Verify your API key has the required scopes listed above. `404`: Check the ID format and the path. The resource may not exist. `429`: Retry with exponential backoff (start at 1s). 

**Rate Limits:** perApiKeyOwner: 1000/minute, perOauth2Authorization: 1000/minute, perIp: 1000/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/toolbox-service/v2/assets/{ID}"
```

## Models

### GetAudioMetadataResponse

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `audioMetadataResults` | `AudioMetadataResult[]` | No |  |

### Status

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `code` | `integer` | No |  |
| `message` | `string` | No |  |
| `details` | `GoogleProtobufAny[]` | No |  |

### BatchGrantPermissionsRequest

Request object to grant one permission to multiple assets.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `subjectType` | `SubjectType` | No |  |
| `subjectId` | `string` | No | The subject ID to grant to. Must be empty for SubjectType 'All'. |
| `action` | `AssetAction` | No |  |
| `requests` | `AssetGrantRequest[]` | No | Array of asset grant requests (up to 50 assets per request). Cannot be provided at the same time as 'assetIds'. |
| `assetIds` | `integer[]` | No | [Deprecated] Use 'requests' instead. The list of asset IDs to grant this permission to (up to 50 assets per request). Cannot be provided at the same time as 'requests'. |
| `enableDeepAccessCheck` | `boolean` | No | [Do not use] An optional boolean to indicate if a deep access check should be done. This is not intended for public use. |

### BatchGrantPermissionsResponse

Response object to grant one permission to multiple assets.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `successAssetIds` | `integer[]` | No | The list of asset IDs that granted successfully. |
| `errors` | `GrantPermissionError[]` | No | The list of grants that had errors. |

### AssetPermissions.ErrorResponse

The error object for responses.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `error` | `AssetPermissions.Error` | No |  |

### AssetsUploadApi.Asset

Represents an asset.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `path` | `string` | No | The returned resource path of the asset. Format: `assets/{assetId}`. Example: `assets/2205400862`. |
| `revisionId` | `string` | Output only |  *(immutable)* Revision ID of the asset. Equivalent to `versionNumber`. Every change of the asset automatically commits a new version. The format is an integer string. Example: `1`. |
| `revisionCreateTime` | `string` | Output only | The creation timestamp of the current revision. |
| `assetId` | `string` | No | The unique identifier of the asset. Required for [Update Asset](#Assets_UpdateAsset). |
| `displayName` | `string` | No | Display name of the asset. Required for [Create Asset](#Assets_CreateAsset). |
| `description` | `string` | No | The description of the asset. Limit to 1000 characters. Required for [Create Asset](#Assets_CreateAsset). |
| `assetType` | `AssetsUploadApi.AssetType` | No | The asset type. Required for [Create Asset](#Assets_CreateAsset). |
| `creationContext` | `CreationContext` | No |  |
| `moderationResult` | `ModerationResult` | Output only |  |
| `published` | `boolean` | No | Whether to publish the asset version created by the request. To check whether the current revision is published, see `isPublished`. |
| `icon` | `string` | No | The resource path for the icon. The icon must be an image set to [Open Use](https://create.roblox.com/docs/projects/assets/privacy). To create an Open Use image, set `creationContext.assetPrivacy` to `OpenUse` in [Create Asset](#Assets_CreateAsset). |
| `previews` | `Preview[]` | No | A list of previews, each with an asset path and alt text. Previews must be **Image** assets, except for Place assets, which can have one **GamePreviewVideo**, and for Model, MeshPart, and Plugin assets, which can have one **StorePreviewVideo**. Image previews must be set to [Open Use](https://create.roblox.com/docs/projects/assets/privacy). To create an Open Use image, set `creationContext.assetPrivacy` to `OpenUse` in [Create Asset](#Assets_CreateAsset). |
| `state` | `State` | No |  |
| `facebookSocialLink` | `SocialLink` | No |  |
| `twitterSocialLink` | `SocialLink` | No |  |
| `youtubeSocialLink` | `SocialLink` | No |  |
| `twitchSocialLink` | `SocialLink` | No |  |
| `discordSocialLink` | `SocialLink` | No |  |
| `githubSocialLink` | `SocialLink` | No |  |
| `robloxSocialLink` | `SocialLink` | No |  |
| `guildedSocialLink` | `SocialLink` | No |  |
| `devForumSocialLink` | `SocialLink` | No |  |
| `tryAssetSocialLink` | `SocialLink` | No |  |
| `isPublished` | `boolean` | Output only | Whether the current revision of the asset is published. |

### Operation

This resource represents a long-running operation that is the result of a network API call.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `path` | `string` | No | The server-assigned resource path. The default format is `operations/{operation_id}`. |
| `operationId` | `string` | Yes |  |
| `done` | `boolean` | No | If `false`, the operation is still in progress. If `true`, the operation is completed. |
| `error` | `AssetsUploadApi.Status` | No |  |
| `response` | `AssetsUploadApi.Asset` | No |  |

### AssetsUploadApi.Status

The logical error model explaining the error status.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `code` | `string` | No | The error code. |
| `message` | `string` | No | The error message. |
| `details` | `ErrorInfo[]` | No |  |

### ListAssetVersionsResponse

A list of AssetVersions in the parent collection.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `assetVersions` | `AssetVersion[]` | Output only | The asset versions on this page. May be omitted when empty. |
| `nextPageToken` | `string` | No | Pass this token as `pageToken` to retrieve the next page. If omitted, there are no subsequent pages. |

### AssetVersion

An asset version.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `path` | `string` | No | The returned resource path of the asset version. Format: `assets/{assetId}/versions/{version}`. |
| `createTime` | `string` | Output only | The timestamp when the asset version was created. |
| `creationContext` | `CreationContext` | Output only |  |
| `moderationResult` | `ModerationResult` | Output only |  |
| `published` | `boolean` | No | Indicates whether the asset version is published. If omitted, the version is not published. |

### RollbackAssetVersionRequest

Request to roll back an asset to a previous version.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `assetVersion` | `string` | Yes | The asset version path in the format of `assets/{assetId}/versions/{versionNumber}`. |

### MultipartUploadStartRequest

Request of Roblox.AssetsManagement.AssetsUploadApi.MultipartUploadStartOperation

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `asset` | `AssetsUploadApi.Asset` | No |  |
| `file` | `File` | No |  |
| `additionalParameters` | `object` | No | Optional: Additional parameters to be sent with the request can be included here. |

### MultipartUploadStartResponse

Response of Roblox.AssetsManagement.AssetsUploadApi.MultipartUploadStartOperation

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `operationPath` | `string` | No | ID of the operation. |
| `uploadUrls` | `PreSignedUploadUrl[]` | No | A list of upload urls to upload chunks. |

### MultipartUploadChunkCompleteRequest

Request of Roblox.AssetsManagement.AssetsUploadApi.MultipartUploadChunkCompleteOperation

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `chunkNum` | `integer` | No | The number of this Chunk. |
| `eTag` | `string` | No | ETag of this chunk. |

### GenerateSpeechAssetRequest

Specifies the text from which to generate speech and the voice style.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `text` | `string` | Yes | The text to be translated. |
| `speechStyle` | `GenerateSpeechAssetRequest_GeneratedSpeechStyle` | No | The style of the generated speech. |

### TextToSpeechService.Operation

This resource represents a long-running operation that is the result of a
network API call.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `path` | `string` | No | The server-assigned path, which is only unique within the same service that originally returns it. If you use the default HTTP mapping, the `path` should be a resource path ending with `operations/{unique_id}`. |
| `metadata` | `object` | No | Service-specific metadata associated with the operation.  It typically contains progress information and common metadata such as create time. Some services might not provide such metadata.  Any method that returns a long-running operation should document the metadata type, if any. |
| `done` | `boolean` | No | If the value is `false`, it means the operation is still in progress. If `true`, the operation is completed, and either `error` or `response` is available. |
| `error` | `TextToSpeechService.Status` | No | The error result of the operation in case of failure or cancellation. |
| `response` | `object` | No | The normal response of the operation in case of success.  If the original method returns no data on success, such as `Delete`, the response is `google.protobuf.Empty`.  If the original method is standard `Get`/`Create`/`Update`, the response should be the resource.  For other methods, the response should have the type `XxxResponse`, where `Xxx` is the original method name.  For example, if the original method name is `TakeSnapshot()`, the inferred response type is `TakeSnapshotResponse`. |

### ListAssetQuotasResponse

A list of AssetQuotas in the parent collection.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `assetQuotas` | `AssetQuota[]` | Output only | The AssetQuotas from the specified User. |
| `nextPageToken` | `string` | No | A token that you can send as a `pageToken` parameter to retrieve the next page. If this field is omitted, there are no subsequent pages. |

### CreateDeepCopyRequest

Request model for creating a deep copy.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `sourceAssetIdentifier` | `ExternalSourceAssetIdentifier` | Yes | The CreatorAssetToolingApi.Models.Assets.ExternalSourceAssetIdentifier of the asset that the operation was initiated for. |
| `destinationAssetName` | `string` | No | The name that the destination asset will be given. If not specified, the source asset name will be used. |

### CreateDeepCopyResponse

Response for creating a deep copy operation.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `operationType` | `OperationType` | No | The type of operation that was created or attempted to be created. |
| `operationId` | `string` | No | The unique identifier for the operation. |
| `operationError` | `CreatorAssetToolingApi.OperationError` | No | The CreatorAssetToolingApi.Models.Responses.CreateDeepCopyResponse.OperationError, if the operation creation failed. |

### CreatorAssetToolingApi.OperationErrorResponse

The operation error object for responses.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `operationError` | `CreatorAssetToolingApi.OperationError` | No | The operation error object. |

### GetAssetDependenciesRequest

Request model for getting the dependencies of an asset with pagination.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `sourceAssetIdentifier` | `ExternalSourceAssetIdentifier` | Yes | The CreatorAssetToolingApi.Models.Assets.ExternalSourceAssetIdentifier of the asset that the dependencies should be returned for. |
| `pageSize` | `integer` | Yes | The maximum number of results per page (1-500). |
| `pageToken` | `string` | No | Cursor from a previous response for fetching the next page. Null for the first page. |
| `filter` | `AssetDependenciesChildFilter` | No | Optional filter. At most one field should be set. |

### GetAssetDependenciesPageResponse

Paginated response for the asset dependencies endpoint.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `results` | `GetAssetDependenciesResult[]` | Yes | The dependency results for the current page. |
| `sourceAssetVersionNumber` | `integer` | Yes | The version number of the source asset that the dependencies were fetched for. This is the resolved version (i.e., the latest published version if none was specified on the request). |
| `hasMore` | `boolean` | No | Whether there are more results after this page. |
| `nextPageToken` | `string` | No | Token to pass for the next page, or null if no more results. |

### GetStatusRequest

Request model for getting the status of an operation.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `operationType` | `OperationType` | No | The ID of the source target to copy from. |
| `operationId` | `string` | No | The Operation ID, if available. |
| `sourceAssetIdentifier` | `ExternalSourceAssetIdentifier` | No | The CreatorAssetToolingApi.Models.Assets.ExternalSourceAssetIdentifier of the asset that the operation status is being requested for.  Used as a fallback to identify the operation if the Operation ID is not available. |

### GetDeepCopyOperationStatusResponse

Response for a deep copy operation status query.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `status` | `OperationStatus` | Yes | The status of the operation. |
| `result` | `DeepCopiedAsset` | No | The result of the operation, if the operation succeeded. |
| `operationError` | `CreatorAssetToolingApi.OperationError` | No | The operation error, if the operation failed. |

### Roblox.LocalizationTables.Api.GetTableResponse

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | `string` | No |  |
| `name` | `string` | No |  |
| `ownerType` | `User \| Group` | No | Enum for valid OwnerTypes. |
| `ownerId` | `integer` | No |  |
| `assetId` | `integer` | No |  |

### PluginResponseApiListResponse

The API standard array response

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `data` | `PluginResponse[]` | No | The data of the array. |

### CategoryType

Category Type for querying.
Enum values match Roblox.Platform.Assets.AssetType.

Values: `3`, `10`, `13`, `24`, `38`, `40`, `62`, `73`, `300`, `301`, `302`, `1001`, `1002`

### GetVoteResponse

model for voting.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `userVote` | `boolean` | No | Gets or sets user vote. |

### CreatorStoreAsset

Representation of a creator store asset.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `voting` | `VotingModel` | No | The asset's voting details. |
| `creator` | `CreatorModelV2` | No | The asset creator's details. |
| `creatorStoreProduct` | `CreatorStoreProduct` | No | The asset's product details. |
| `asset` | `any` | Yes | The asset information. |

### ProblemDetails

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `type` | `string` | No |  |
| `title` | `string` | No |  |
| `status` | `integer` | No |  |
| `detail` | `string` | No |  |
| `instance` | `string` | No |  |

### HttpValidationProblemDetails

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `errors` | `object` | No |  |

### VotingModel

model for voting.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `showVotes` | `boolean` | No | Gets or sets show votes. |
| `upVotes` | `integer` | No | Gets or sets success. |
| `downVotes` | `integer` | No | Gets or sets down votes. |
| `canVote` | `boolean` | No | Gets or sets can vote. |
| `userVote` | `boolean` | No | Gets or sets user vote. |
| `hasVoted` | `boolean` | Output only | Gets UserVote. |
| `voteCount` | `integer` | No | The total number of votes |
| `upVotePercent` | `integer` | No | The percentage of total votes that have been UpVotes |

### CreatorModelV2

Model representing a creator.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `creator` | `string` | Yes | Deprecated: Please refer to the 'userId' and 'groupId' properties instead. The creator type and ID. E.g. user/123 or group/456. |
| `userId` | `integer` | No | The User ID of the creator. Required if the asset is individual-user-owned. |
| `groupId` | `integer` | No | The Group ID. Required if the asset is group-owned. |
| `name` | `string` | No | The creator's name. |
| `verified` | `boolean` | No | Whether the creator is verified. |
| `latestGroupUpdaterUserId` | `integer` | No | This value only exists for group-based creators and represents the User ID of the creator who most recently updated the asset. |
| `latestGroupUpdaterUserName` | `string` | No | This value only exists for group-based creators and represents the name of the creator who most recently updated the asset. |

### CreatorStoreProduct

The asset's creator store product information.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `purchasePrice` | `Money` | Yes | The price of the asset, including the currency code. |
| `purchasable` | `boolean` | Yes | Whether or not the asset can be purchased in the Creator Store. |

### Asset

Representation of an asset.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | `integer` | No | The unique identifier of the asset. |
| `name` | `string` | No | The name of the asset. |
| `description` | `string` | No | The description of the asset. |
| `assetTypeId` | `integer` | No | The type that the asset belongs to. |
| `socialLinks` | `SocialLinkModel[]` | No | The social links associated with the asset. |
| `previewAssets` | `PreviewAssetsModel` | No | The asset's preview asset ids grouped by asset type. |
| `createTime` | `string` | No | The time the asset was created. |
| `updateTime` | `string` | No | The time the asset was last updated. |
| `creatingUniverseId` | `integer` | No | Universe ID if the asset was created within a specific universe. |
| `categoryPath` | `string` | No | Category Path of the asset, if it exists. e.g. "3d__characters" |
| `revisionId` | `string` | No | The latest revision ID of the asset. The format is an integer string. A new revision is committed whenever the asset is changed in any way. Omitted when unknown. |

### Audio

Representation of an audio asset.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `durationSeconds` | `integer` | No | The duration of the audio file in seconds. |
| `audioType` | `SearchAudioTypeModel` | No | The type of audio (Music or SoundEffect). |
| `artist` | `string` | No | The audio artist. |
| `title` | `string` | No | The audio title. |

### Decal

Representation of a decal asset.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `textureId` | `integer` | No | The texture id of the decal. |
| `textureRevisionId` | `string` | No | The Version Number of the texture that this decal version references, as a string to match the Open Cloud Assets API. Omitted when unknown. |

### MeshPart

Representation of a mesh asset.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `meshId` | `integer` | No | The mesh id of the meshpart. |
| `textureId` | `integer` | No | The texture id of the meshpart. |
| `meshRevisionId` | `string` | No | The Version Number of the mesh that this meshpart version references, as a string to match the Open Cloud Assets API. Omitted when unknown. |
| `textureRevisionId` | `string` | No | The Version Number of the texture that this meshpart version references, as a string to match the Open Cloud Assets API. Omitted when unknown. |

### Model

Representation of a model asset.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `subTypes` | `ModelSubType[]` | No | The subtypes that the model belongs to. |
| `hasScripts` | `boolean` | No | Whether the model has scripts. |
| `scriptCount` | `integer` | No | The number of scripts that are in the model. |
| `objectMeshSummary` | `ObjectMeshSummary` | No | The summary of the meshes within the model, if they exist. |
| `instanceCounts` | `InstanceCounts` | No | The number of studio Instance types in the model. See [Instance](https://create.roblox.com/docs/reference/engine/classes/Instance). These are broken down into specific types, such as MeshPart, Part, Script, Tool, Animation, etc. |
| `capabilities` | `CreatorStoreCapabilitiesModel` | No | Script capabilities for the asset (sandboxing) |

### Music

Representation of a music asset.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `album` | `string` | No | The album the music belongs to. |
| `genre` | `string` | No | The genre of the music. |

### Plugin

Representation of a plugin asset.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `hasScripts` | `boolean` | No | Whether the plugin has scripts. |
| `scriptCount` | `integer` | No | The number of scripts that are in the plugin. |

### SoundEffect

Representation of a sound effect asset.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `category` | `string` | No | The sound effect category. |
| `subcategory` | `string` | No | The sound effect subcategory. |

### ModelSubType

The supported model subtypes.

Values: `Ad`, `MaterialPack`, `Package`

### ObjectMeshSummary

Provides a summary of the mesh characteristics of an object, such as triangle and vertex counts.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `triangles` | `integer` | No | The total number of triangles in the object's mesh. |
| `vertices` | `integer` | No | The total number of vertices in the object's mesh. |

### InstanceCounts

Represents the count of various instance types within an asset.
See [Instance](https://create.roblox.com/docs/reference/engine/classes/Instance).

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `script` | `integer` | No | The number of Script instances. |
| `meshPart` | `integer` | No | The number of MeshPart instances. |
| `animation` | `integer` | No | The number of Animation instances. |
| `decal` | `integer` | No | The number of Decal instances. |
| `audio` | `integer` | No | The number of Audio instances. |
| `tool` | `integer` | No | The number of Tool instances. |

### CreatorStoreCapabilitiesModel

Represents the capabilities that a model has (e.g. sandboxing).
Only present for model asset types; AMRS includes it in the response when available.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `shouldSandbox` | `boolean` | No | Controls whether the model will be sandboxed upon insertion when it has scripts. |

### SearchAudioTypeModel

Represents audio type values that will be properly displayed in Swagger UI.

Values: `Music`, `SoundEffect`, `Unknown`

### SocialLinkModel

Model for a Social Link.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `linkType` | `LinkType` | No | Gets or sets the link type. |
| `url` | `string` | No | Gets or sets the Url. |
| `title` | `string` | No | Gets or sets the title. |

### PreviewAssetsModel

Grouped preview asset ids for an item, separated by media type.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `imagePreviewAssets` | `integer[]` | No | Ordered list of image preview asset ids. |
| `videoPreviewAssets` | `integer[]` | No | Ordered list of video preview asset ids. |

### LinkType

Values: `0`, `1`, `2`, `3`, `4`, `5`, `6`, `7`, `8`, `9`, `10`

### Money

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `currencyCode` | `string` | No |  |
| `quantity` | `Decimal` | No |  |

### Decimal

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `significand` | `integer` | No |  |
| `exponent` | `integer` | No |  |

### PluginResponse

Represents information about a plugin.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | `integer` | No | The plugin Id. |
| `name` | `string` | No | The plugin name. |
| `description` | `string` | No | The plugin description. |
| `commentsEnabled` | `boolean` | No | Whether or not the plugin allows comments to be posted. |
| `versionId` | `integer` | No | plugin version id |
| `created` | `string` | No | The time the plugin was created. |
| `updated` | `string` | No | The last time the plugin was updated. |

### OperationStatus

Enum for operation status.

Values: `InProgress`, `Succeeded`, `PartiallySucceeded`, `Failed`

### DeepCopiedAsset

Represents the result of a successful deep copy operation.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `sourceAssetIdentifier` | `ExternalSourceAssetIdentifier` | Yes | The CreatorAssetToolingApi.Models.Assets.ExternalSourceAssetIdentifier of the source asset that was deeply copied. |
| `destinationAssetId` | `integer` | Yes | The ID of the destination asset that was created. |

### CreatorAssetToolingApi.OperationError

The operation error object for results.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `operationErrorCode` | `CreatorAssetToolingApi.ErrorCode` | Yes | The customized operation error code. |
| `operationErrorMessage` | `string` | No | The human-readable operation error message. |

### CreatorAssetToolingApi.ErrorCode

Enum for customized error code in error responses.

Values: `UnknownError`, `InvalidRequest`, `AssetNotFound`, `NotAuthorizedForOperation`, `AssetTypeNotEnabled`, `NotEnrolledInAssetPrivacy`, `NotAllowedToPublishSourceAsset`, `AssetNameModerated`, `UnableToDeepCopyAllExpectedDependencies`, `MaterialVariantPresent`, `BaseWrapPresent`, `OperationAlreadyInProgress`

### ExternalSourceAssetIdentifier

External representation of a source asset.
            
Unlike the CreatorAssetToolingApi.Models.Assets.InternalSourceAssetIdentifier, this representation does not require the version number.
If the version number is not specified, the latest version will be used.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `sourceAssetId` | `integer` | Yes | The ID of the asset that the operation was initiated for. |
| `sourceAssetVersionNumber` | `integer` | No | The version of the asset that the operation was initiated for. If not specified, the latest version will be used. |

### OperationType

Enum for operation type.

Values: `DeepCopy`

### GetAssetDependenciesResult

Individual asset dependency response object.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `assetId` | `AssetDetails` | Yes | The details of the dependent asset. |
| `accessStatus` | `AccessStatus` | Yes | The access status of the dependent asset. |
| `accessReason` | `ChildAccessReason` | No | The reason this child is accessed by the parent (relationship metadata from the dependency record). |

### AssetDetails

Representation of an asset's core details.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `assetId` | `integer` | Yes | The id of the asset. |
| `versionNumber` | `integer` | No | The version number of the asset. |
| `metadata` | `AssetMetadata` | Yes | The metadata of the asset. |

### AccessStatus

Enums for access status

Values: `Restricted`, `OpenUse`

### ChildAccessReason

Values: `Invalid`, `NoPermission`, `SameCreator`, `OpenUse`, `Shared`, `HasPermissionReasonUnspecified`

### AssetMetadata

Representation of an asset's core metadata.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `assetType` | `CreatorAssetToolingApi.AssetType` | Yes | The type of the asset. |
| `assetName` | `string` | Yes | The metadata of the asset. |
| `assetDescription` | `string` | Yes | The description of the asset. |
| `creator` | `CreatorAssetToolingApi.Creator` | Yes | The creator of the asset. |

### CreatorAssetToolingApi.AssetType

Values: `Invalid`, `Image`, `Tshirt`, `Audio`, `Mesh`, `Lua`, `Html`, `Text`, `Hat`, `Place`, `Model`, `Shirt`, `Pants`, `Decal`, `Avatar`, `Head`, `Face`, `Gear`, `Badge`, `GroupEmblem`, `Animation`, `Arms`, `Legs`, `Torso`, `RightArm`, `LeftArm`, `LeftLeg`, `RightLeg`, `Package`, `YoutubeVideo`, `GamePass`, `App`, `Code`, `Plugin`, `SolidModel`, `MeshPart`, `HairAccessory`, `FaceAccessory`, `NeckAccessory`, `ShoulderAccessory`, `FrontAccessory`, `BackAccessory`, `WaistAccessory`, `ClimbAnimation`, `DeathAnimation`, `FallAnimation`, `IdleAnimation`, `JumpAnimation`, `RunAnimation`, `SwimAnimation`, `WalkAnimation`, `PoseAnimation`, `LocalizationTableManifest`, `LocalizationTableTranslation`, `EmoteAnimation`, `Video`, `TexturePack`, `TshirtAccessory`, `ShirtAccessory`, `PantsAccessory`, `JacketAccessory`, `SweaterAccessory`, `ShortsAccessory`, `LeftShoeAccessory`, `RightShoeAccessory`, `DressSkirtAccessory`, `FontFamily`, `FontFace`, `MeshHiddenSurfaceRemoval`, `EyebrowAccessory`, `EyelashAccessory`, `MoodAnimation`, `DynamicHead`, `CodeSnippet`, `AdsVideo`, `OtaUpdate`, `Screenshot`, `RuntimePropertySet`, `StorePreviewVideo`, `GamePreviewVideo`, `CreatorExperienceConfig`

### CreatorAssetToolingApi.Creator

Representation of an asset creator.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `creatorId` | `integer` | Yes | The ID of the creator. |
| `creatorType` | `CreatorType` | Yes | The type of the creator. |

### CreatorType

Values: `Invalid`, `User`, `Group`

### AssetDependenciesChildFilter

Filter for the paginated GetAssetDependencies endpoint.
At most one field should be set per request.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `childAssetType` | `CreatorAssetToolingApi.AssetType` | No | Filter dependencies by the child asset type. |
| `childAccessReason` | `ChildAccessReason` | No | Filter dependencies by the child access reason. |

### AssetQuota

Represents a quota for an asset-related action.

For example, a user might be able to upload 100 audio files per month and
have uploaded 15 already. In this example:
- `quotaType` is `RATE_LIMIT_UPLOAD`
- `assetType` is `AUDIO`
- `usage` is `15`
- `capacity` is `100`
- `period` is `MONTH`
`usageResetTime` indicates when a new period begins and usage resets to 0.
This value **doesn't** necessarily correlate with the first day of a
calendar month or midnight on a given day. For more information on the
upload process, see the
[usage
guide](https://create.roblox.com/docs/en-us/cloud/open-cloud/usage-assets).

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `path` | `string` | No | The resource path of the asset quota.  Format: `users/{user_id}/asset-quotas/{asset_quota_id}` |
| `quotaType` | `QuotaType` | No | Type of quota.  Possible values:    \| Value \| Description \|   \| --- \| --- \|   \| UNSPECIFIED \| The default quota type. \|   \| RATE_LIMIT_UPLOAD \| Rate limit on how often one can upload an asset. \|   \| RATE_LIMIT_CREATOR_STORE_DISTRIBUTE \| Rate limit on how often one can distribute an asset on the Creator Store. \| |
| `assetType` | `Roblox.OpenCloud.Cloud.V2.AssetType` | No | The asset type the quota is for.  Possible values:    \| Value \| Description \|   \| --- \| --- \|   \| UNSPECIFIED \| The default asset type. \|   \| IMAGE \| Image \|   \| TSHIRT \| Tshirt \|   \| AUDIO \| Audio \|   \| MESH \| Mesh \|   \| LUA \| Lua \|   \| HAT \| Hat \|   \| PLACE \| Place \|   \| MODEL \| Model \|   \| SHIRT \| Classic Shirt \|   \| PANTS \| Classic Pants \|   \| DECAL \| Decal \|   \| HEAD \| Head \|   \| FACE \| Face \|   \| GEAR \| Gear \|   \| ANIMATION \| Animation \|   \| TORSO \| Torso \|   \| RIGHT_ARM \| Right Arm \|   \| LEFT_ARM \| Left Arm \|   \| LEFT_LEG \| Left Leg \|   \| RIGHT_LEG \| Right Leg \|   \| YOUTUBE_VIDEO \| YouTube Video \|   \| APP \| App \|   \| CODE \| Code \|   \| PLUGIN \| Plugin \|   \| SOLID_MODEL \| Solid Model \|   \| MESH_PART \| Mesh Part \|   \| HAIR_ACCESSORY \| Hair Accessory \|   \| FACE_ACCESSORY \| Face Accessory \|   \| NECK_ACCESSORY \| Neck Accessory \|   \| SHOULDER_ACCESSORY \| Shoulder Accessory \|   \| FRONT_ACCESSORY \| Front Accessory \|   \| BACK_ACCESSORY \| Back Accessory \|   \| WAIST_ACCESSORY \| Waist Accessory \|   \| CLIMB_ANIMATION \| Climb Animation \|   \| DEATH_ANIMATION \| Death Animation \|   \| FALL_ANIMATION \| Fall Animation \|   \| IDLE_ANIMATION \| Idle Animation \|   \| JUMP_ANIMATION \| Jump Animation \|   \| RUN_ANIMATION \| Run Animation \|   \| SWIM_ANIMATION \| Swim Animation \|   \| WALK_ANIMATION \| Walk Animation \|   \| POSE_ANIMATION \| Pose Animation \|   \| LOCALIZATION_TABLE_MANIFEST \| Localization Table Manifest \|   \| LOCALIZATION_TABLE_TRANSLATION \| Localization Table Translation \|   \| EMOTE_ANIMATION \| Emote Animation \|   \| VIDEO \| Video \|   \| TEXTURE_PACK \| Texture Pack \|   \| TSHIRT_ACCESSORY \| Tshirt Accessory \|   \| SHIRT_ACCESSORY \| Shirt Accessory \|   \| PANTS_ACCESSORY \| Pants Accessory \|   \| JACKET_ACCESSORY \| Jacket Accessory \|   \| SWEATER_ACCESSORY \| Sweater Accessory \|   \| SHORTS_ACCESSORY \| Shorts Accessory \|   \| LEFT_SHOE_ACCESSORY \| Left Shoe Accessory \|   \| RIGHT_SHOE_ACCESSORY \| Right Shoe Accessory \|   \| DRESS_SKIRT_ACCESSORY \| Dress Skirt Accessory \|   \| FONT_FAMILY \| Font Family \|   \| FONT_FACE \| Font Face \|   \| MESH_HIDDEN_SURFACE_REMOVAL \| Mesh Hidden Surface Removal \|   \| EYEBROW_ACCESSORY \| Eyebrow Accessory \|   \| EYELASH_ACCESSORY \| Eyelash Accessory \|   \| MOOD_ANIMATION \| Mood Animation \|   \| DYNAMIC_HEAD \| Dynamic Head \|   \| CODE_SNIPPET \| Code Snippet \|   \| ADS_VIDEO \| Ads Video \| |
| `usage` | `string` | No | The current usage of the quota. |
| `capacity` | `string` | No | The capacity of the quota. |
| `period` | `Period` | No | The period of time the quota is for.  Possible values:    \| Value \| Description \|   \| --- \| --- \|   \| UNSPECIFIED \| The default period, which is invalid. Specify another value. \|   \| MONTH \| Month \|   \| DAY \| Day \| |
| `usageResetTime` | `string` | No | The time the usage will reset for this quota. |

### QuotaType

Quota type.

Values: `UNSPECIFIED`, `RATE_LIMIT_UPLOAD`, `RATE_LIMIT_CREATOR_STORE_DISTRIBUTE`

### Roblox.OpenCloud.Cloud.V2.AssetType

Type of the Asset.

Values: `UNSPECIFIED`, `IMAGE`, `TSHIRT`, `AUDIO`, `MESH`, `LUA`, `HAT`, `PLACE`, `MODEL`, `SHIRT`, `PANTS`, `DECAL`, `HEAD`, `FACE`, `GEAR`, `ANIMATION`, `TORSO`, `RIGHT_ARM`, `LEFT_ARM`, `LEFT_LEG`, `RIGHT_LEG`, `YOUTUBE_VIDEO`, `APP`, `CODE`, `PLUGIN`, `SOLID_MODEL`, `MESH_PART`, `HAIR_ACCESSORY`, `FACE_ACCESSORY`, `NECK_ACCESSORY`, `SHOULDER_ACCESSORY`, `FRONT_ACCESSORY`, `BACK_ACCESSORY`, `WAIST_ACCESSORY`, `CLIMB_ANIMATION`, `DEATH_ANIMATION`, `FALL_ANIMATION`, `IDLE_ANIMATION`, `JUMP_ANIMATION`, `RUN_ANIMATION`, `SWIM_ANIMATION`, `WALK_ANIMATION`, `POSE_ANIMATION`, `LOCALIZATION_TABLE_MANIFEST`, `LOCALIZATION_TABLE_TRANSLATION`, `EMOTE_ANIMATION`, `VIDEO`, `TEXTURE_PACK`, `TSHIRT_ACCESSORY`, `SHIRT_ACCESSORY`, `PANTS_ACCESSORY`, `JACKET_ACCESSORY`, `SWEATER_ACCESSORY`, `SHORTS_ACCESSORY`, `LEFT_SHOE_ACCESSORY`, `RIGHT_SHOE_ACCESSORY`, `DRESS_SKIRT_ACCESSORY`, `FONT_FAMILY`, `FONT_FACE`, `MESH_HIDDEN_SURFACE_REMOVAL`, `EYEBROW_ACCESSORY`, `EYELASH_ACCESSORY`, `MOOD_ANIMATION`, `DYNAMIC_HEAD`, `CODE_SNIPPET`, `ADS_VIDEO`

### Period

Period of time the quota is for.

Values: `UNSPECIFIED`, `MONTH`, `DAY`

### TextToSpeechService.Status

The `Status` type defines a logical error model that is suitable for
different programming environments, including REST APIs and RPC APIs. It is
used by [gRPC](https://github.com/grpc). Each `Status` message contains
three pieces of data: error code, error message, and error details.

You can find out more about this error model and how to work with it in the
[API Design Guide](https://cloud.google.com/apis/design/errors).

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `code` | `integer` | No | The status code, which should be an enum value of [google.rpc.Code][google.rpc.Code]. |
| `message` | `string` | No | A developer-facing error message, which should be in English. Any user-facing error message should be localized and sent in the [google.rpc.Status.details][google.rpc.Status.details] field, or localized by the client. |
| `details` | `object[]` | No | A list of messages that carry the error details.  There is a common set of message types for APIs to use. |

### GenerateSpeechAssetRequest_GeneratedSpeechStyle

Information about the style of generated speech.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `voiceId` | `string` | No | An ID corresponding to the voice type specified. A mapping of voice type to ID number is available in the documentation. |
| `pitch` | `number` | No | The pitch of the generated speech. |
| `speed` | `number` | No | The speed of the generated speech. |

### PreSignedUploadUrl

A pre-signed upload URL which allows anyone with this URL to upload a file with limited HTTP method and file size.
            
Example curl command to upload with a pre-signed PUT url:
curl -v {pre-signed url} -T {filepath}

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `httpVerb` | `string` | No | HTTP Verb to use with the given url. |
| `url` | `string` | No | Pre signed url used to upload. |
| `expirationTimeMs` | `string` | No | Expiration of pre signed url. |
| `chunkNum` | `string` | No | Num of file chunk to upload corresponding to the ChunkPlan in the start request. |
| `contentStart` | `string` | No | Start position of this chunk. |
| `contentLength` | `string` | No | Length of this chunk. |

### File

A file to be uploaded

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `contentType` | `string` | No | MIME type of the file content. |
| `filesize` | `integer` | No | Size of the file. |
| `md5Checksum` | `string` | No | MD5 checksum of the file. |
| `chunkPlan` | `integer[]` | No | A list of chunk lengths. |

### CreationContext

The context of creation that is not part of the asset content, such as metadata and creator information. Required for [Create Asset](#Assets_CreateAsset).

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `creator` | `AssetsUploadApi.Creator` | No |  |
| `expectedPrice` | `integer` | No | Expected asset upload fee in Robux. When the actual price is more than expected, the operation fails with a 400 error. |
| `creatingUniverseId` | `integer` | Output only |  |
| `assetPrivacy` | `AssetPrivacy` | No | Desired privacy setting for the asset on creation. Only applies to asset types that support privacy override. |

### ModerationResult

The moderation result of the asset.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `moderationState` | `ModerationState` | No | The moderation state of the asset. Can be `Reviewing`, `Rejected`, or `Approved`. |

### ModerationState

The moderation state of the asset.

Values: `Unspecified`, `Reviewing`, `Rejected`, `Approved`

### AssetsUploadApi.Creator

Represents a creator. Only one creator ID is set, according to the creator type.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `userId` | `string` | No | The user ID as a decimal string. Set when the asset is owned by a user. |
| `groupId` | `string` | No | The group ID as a decimal string. Set when the asset is owned by a group. |
| `experienceId` | `string` | No |  |

### AssetPrivacy

The privacy setting of the asset. Requested asset privacy is only applicable to asset types that allow privacy override. For more details see [Asset Privacy](/docs/en-us/projects/assets/privacy.md).

Values: `Unspecified`, `Default`, `OpenUse`, `Restricted`

### ErrorInfo

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `reason` | `string` | No |  |
| `domain` | `string` | No |  |
| `metadata` | `object` | Output only |  |

### AssetsUploadApi.AssetType

Type of the Asset.

Values: `Unspecified`, `Image`, `Tshirt`, `Audio`, `Mesh`, `Lua`, `Html`, `Text`, `Hat`, `Place`, `Model`, `Shirt`, `Pants`, `Decal`, `Avatar`, `Head`, `Face`, `Gear`, `Badge`, `GroupEmblem`, `Animation`, `Arms`, `Legs`, `Torso`, `RightArm`, `LeftArm`, `LeftLeg`, `RightLeg`, `Package`, `YoutubeVideo`, `GamePass`, `App`, `Code`, `Plugin`, `SolidModel`, `MeshPart`, `HairAccessory`, `FaceAccessory`, `NeckAccessory`, `ShoulderAccessory`, `FrontAccessory`, `BackAccessory`, `WaistAccessory`, `ClimbAnimation`, `DeathAnimation`, `FallAnimation`, `IdleAnimation`, `JumpAnimation`, `RunAnimation`, `SwimAnimation`, `WalkAnimation`, `PoseAnimation`, `LocalizationTableManifest`, `LocalizationTableTranslation`, `EmoteAnimation`, `Video`, `TexturePack`, `TshirtAccessory`, `ShirtAccessory`, `PantsAccessory`, `JacketAccessory`, `SweaterAccessory`, `ShortsAccessory`, `LeftShoeAccessory`, `RightShoeAccessory`, `DressSkirtAccessory`, `FontFamily`, `FontFace`, `MeshHiddenSurfaceRemoval`, `EyebrowAccessory`, `EyelashAccessory`, `MoodAnimation`, `DynamicHead`, `CodeSnippet`, `AdsVideo`, `OtaUpdate`, `Screenshot`, `RuntimePropertySet`, `StorePreviewVideo`, `GamePreviewVideo`, `CreatorExperienceConfig`, `FaceMakeup`, `LipMakeup`, `EyeMakeup`, `VoxelFragment`, `AvatarBackground`, `TextDocument`, `Post`, `AnimatedImage`, `ComputeFunction`, `Voice`

### Preview

An asset preview.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `asset` | `string` | No | The preview asset path. |
| `altText` | `string` | No | Alt text for the preview asset. |

### State

Whether the asset is active or archived. Unspecified isn't used.

Values: `Unspecified`, `Active`, `Archived`

### SocialLink

A social media link for the asset. Maximum of three per asset. Object name can be any of: <ul><li>`facebookSocialLink`</li><li>`twitterSocialLink`</li><li>`youtubeSocialLink`</li><li>`twitchSocialLink`</li><li>`discordSocialLink`</li><li>`githubSocialLink`</li><li>`robloxSocialLink`</li><li>`guildedSocialLink`</li><li>`devForumSocialLink`</li></ul>For syntax, see the sample request under [Update Asset](#Assets_UpdateAsset).

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `title` | `string` | No | An optional title for the social media link. Not used on the Creator Hub. |
| `uri` | `string` | No | The URI for the social media link. Must match the expected format for the type of link. For example, the URI for a `twitchSocialLink` object must be of the format `https://twitch.tv/your-channel`. |

### AssetPermissions.Error

The error object for results.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `code` | `AssetPermissions.ErrorCode` | No |  |
| `message` | `string` | No | The human readable error message. |

### AssetPermissions.ErrorCode

Enums for customized error code in error responses.

Values: `UnknownError`, `InvalidRequest`, `AssetNotFound`, `CannotManageAsset`, `PublicAssetCannotBeGrantedTo`, `CannotManageSubject`, `SubjectNotFound`, `AssetTypeNotEnabled`, `PermissionLimitReached`, `DependenciesLimitReached`, `NotRequestable`, `RequesterNotAConnection`, `AlreadyPending`, `AlreadyHasAccess`, `RequestNotFound`, `InvalidRequestStatus`, `RateLimited`, `CallerNotOwner`, `BatchSizeLimitExceeded`

### GrantPermissionError

Single error for BatchGrantPermissionsResponse.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `assetId` | `integer` | No | Failed asset ID. |
| `code` | `AssetPermissions.ErrorCode` | No |  |

### SubjectType

Values: `Invalid`, `User`, `Group`, `GroupRoleset`, `All`, `Universe`, `CommunicationPlatformMessage`, `IpPlatform`

### AssetAction

Asset permission actions that can be granted.
            
Actions:
* Invalid - default value, not a valid action.
* Edit - grants the ability to edit and manage the asset.
* Use - grants the ability to use the asset.
* Download - grants the ability to download the asset.
* CopyFromRcc - grants the ability to copy the asset from RCC, used to enable AssetService:CreatePlaceAsync().
* UpdateFromRcc - grants the ability to update the asset from RCC, used to enable AssetService:UpdatePlaceAsync().
            
Valid AssetType - SubjectType - Action combinations:
* Animation - Group/User/Universe - Use
* Audio - Group/User/Universe - Use
* Decal - All/Group/User/Universe - Use
* Image - All/Group/User/Universe - Use
* Mesh - All/Group/User/Universe - Use
* MeshPart - Group/User/Universe - Use
* Model - User - Edit
  * Group/User/Universe - Use
* Place - All - Download
  * Universe - CopyFromRcc/UpdateFromRcc
* Video - Group/User/Universe - Use.

Values: `Invalid`, `Edit`, `Use`, `Download`, `CopyFromRcc`, `UpdateFromRcc`

### AssetGrantRequest

Asset grant requests with additional options to grant to dependencies.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `assetId` | `integer` | No | The asset ID to grant permission to. |
| `grantToDependencies` | `boolean` | No | Whether to extend the permission grant to dependencies of the asset. This will be done asynchronously after the main grant. |
| `parentVersionNumber` | `integer` | No | The version number of 'assetId' to use for determining asset dependencies. |

### GoogleProtobufAny

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `@type` | `string` | Yes |  |

### AudioMetadataResult

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `assetId` | `integer` | No |  |
| `resultStatus` | `ResultStatus` | No |  |
| `audioMetadata` | `AudioMetadata` | No |  |

### ResultStatus

Values: `RESULT_STATUS_INVALID`, `RESULT_STATUS_AVAILABLE`, `RESULT_STATUS_FAILED`, `RESULT_STATUS_DENIED`

### AudioMetadata

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `title` | `string` | No |  |
| `artist` | `string` | No |  |
| `audioType` | `AudioType` | No |  |
| `duration` | `integer` | No |  |
| `tags` | `string[]` | No |  |
| `musicAlbum` | `string` | No |  |
| `audioIsrc` | `string` | No |  |
| `audioCategory` | `string` | No |  |
| `audioSubcategory` | `string` | No |  |
| `audioImageAssetId` | `integer` | No |  |

### AudioType

Values: `AUDIO_TYPE_INVALID`, `AUDIO_TYPE_MUSIC`, `AUDIO_TYPE_SFX`