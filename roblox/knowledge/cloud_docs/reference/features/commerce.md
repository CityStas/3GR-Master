---
name: "Commerce"
last_updated: 2026-12-14T17:58:11Z
type: feature
api_base_url: "https://apis.roblox.com"
endpoints: 7
auth: [api-key, oauth2, cookie]
description: "Manage physical commerce products for your experiences, including products with bundled virtual benefits"
---

# Commerce

Manage physical commerce products for your experiences, including products with bundled virtual benefits. [List](#Commerce_ListCommerceProducts) and [create](#Commerce_CreateCommerceProduct) products, [update a draft](#Commerce_UpdateCommerceProductDraft), [change its status](#Commerce_UpdateCommerceProductStatus), or [archive it](#Commerce_ArchiveCommerceProduct). [Update a draft product's image](#Commerce_UploadVirtualBenefitImage) and [retrieve virtual-benefit details](#Commerce_GetVirtualBenefit) as part of the product workflow.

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

- GET /commerce/v1/experiences/{experienceId}/commerce-products — List commerce products for an experience.
- POST /commerce/v1/experiences/{experienceId}/commerce-products — Create a commerce product for an experience.
- PUT /commerce/v1/experiences/{experienceId}/commerce-products/{commerceProductId} — Updates content on a draft commerce product.
- DELETE /commerce/v1/experiences/{experienceId}/commerce-products/{commerceProductId} — Archive a commerce product for an experience.
- POST /commerce/v1/experiences/{experienceId}/commerce-products/{commerceProductId}/image — Updates image on a draft commerce product.
- PUT /commerce/v1/experiences/{experienceId}/commerce-products/{commerceProductId}/status — Update the status of a commerce product for an experience.
- GET /commerce/v1/experiences/{experienceId}/commerce-products/virtual-benefits/{assetId} — Get the details of a virtual benefit by asset id.

## Endpoints

### GET /commerce/v1/experiences/{experienceId}/commerce-products

List commerce products for an experience.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `universe.commerce-product:read`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `experienceId` | path | `integer` | Yes |  |
| `limit` | query | `integer` | No |  |
| `cursor` | query | `string` | No |  |

**Responses:**

- `200`: OK → `CommerceApi_Models_Responses_ListCommerceProductsResponse`
- `400`: Bad Request → `CommerceApi_Models_Responses_ErrorResponse`
- `401`: Unauthorized → `CommerceApi_Models_Responses_ErrorResponse`
- `403`: Forbidden → `CommerceApi_Models_Responses_ErrorResponse`
- `404`: Not Found → `CommerceApi_Models_Responses_ErrorResponse`
- `409`: Conflict → `CommerceApi_Models_Responses_ErrorResponse`
- `500`: Internal Server Error → `CommerceApi_Models_Responses_ErrorResponse`

**Response fields** (`CommerceApi_Models_Responses_ListCommerceProductsResponse`)

See [CommerceApi_Models_Responses_ListCommerceProductsResponse](#commerceapi-models-responses-listcommerceproductsresponse) in Models.

**Response example:**
```json
{
  "commerceProducts": [
    {
      "id": "string",
      "commerceItem": "...",
      "commerceGrantables": "...",
      "bundlingFee": "...",
      "reviewTasks": "..."
    }
  ],
  "previousCursor": "string",
  "nextCursor": "string",
  "hasMore": false
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. `404`: Check the ID format and the path. The resource may not exist. 

**Rate Limits:** perApiKeyOwner: 120/minute, perIpApiKeyOverride: 300/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/commerce/v1/experiences/{EXPERIENCEID}/commerce-products"
```

### POST /commerce/v1/experiences/{experienceId}/commerce-products

Create a commerce product for an experience.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `universe.commerce-product:write`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `experienceId` | path | `integer` | Yes |  |

**Request Body:** `application/json` — Type: `CommerceApi_Models_Requests_CreateCommerceProductRequest`

See [CommerceApi_Models_Requests_CreateCommerceProductRequest](#commerceapi-models-requests-createcommerceproductrequest) in Models.

**Request example:**
```json
{
  "universeId": 0,
  "commerceItemId": "string",
  "grantables": [
    {
      "grantableType": 0,
      "assetId": "string"
    }
  ],
  "initialStatus": 0
}
```

**Responses:**

- `201`: Created → `CommerceApi_Models_Responses_CreateCommerceProductResponse`
- `400`: Bad Request → `CommerceApi_Models_Responses_ErrorResponse`
- `401`: Unauthorized → `CommerceApi_Models_Responses_ErrorResponse`
- `403`: Forbidden → `CommerceApi_Models_Responses_ErrorResponse`
- `404`: Not Found → `CommerceApi_Models_Responses_ErrorResponse`
- `409`: Conflict → `CommerceApi_Models_Responses_ErrorResponse`
- `500`: Internal Server Error → `CommerceApi_Models_Responses_ErrorResponse`

**Response fields** (`CommerceApi_Models_Responses_CreateCommerceProductResponse`)

See [CommerceApi_Models_Responses_CreateCommerceProductResponse](#commerceapi-models-responses-createcommerceproductresponse) in Models.

**Response example:**
```json
{
  "commerceProduct": {
    "id": "string",
    "commerceItem": {
      "id": "string",
      "merchantType": 0,
      "merchantItemId": "string",
      "merchantItemDisplayName": "string",
      "merchantItemDescription": "string",
      "defaultImageAssetId": 0,
      "lastSyncedPrice": "...",
      "variantCount": 0,
      "defaultImageSourceUrl": "string"
    },
    "commerceGrantables": [
      "..."
    ],
    "bundlingFee": {
      "bundlingFeeAmount": "...",
      "note": "string",
      "status": 0
    },
    "reviewTasks": [
      "..."
    ]
  }
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. `404`: Check the ID format and the path. The resource may not exist. 

**Rate Limits:** perApiKeyOwner: 30/minute, perIpApiKeyOverride: 120/minute

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/commerce/v1/experiences/{EXPERIENCEID}/commerce-products" \
  -H "Content-Type: application/json" \
  -d '{
  "universeId": 0,
  "commerceItemId": "string",
  "grantables": [
    {
      "grantableType": 0,
      "assetId": "string"
    }
  ],
  "initialStatus": 0
}'
```

### GET /commerce/v1/experiences/{experienceId}/commerce-products/virtual-benefits/{assetId}

Get the details of a virtual benefit by asset id.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `universe.commerce-product:read`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `experienceId` | path | `integer` | Yes |  |
| `assetId` | path | `string` | Yes |  |
| `benefitType` | query | `CommerceCommon_Enums_GrantableType` | No | Valid values: `0`, `1`, `2`, `3` |

**Responses:**

- `200`: OK → `CommerceApi_Models_Responses_GetVirtualBenefitResponse`
- `400`: Bad Request → `CommerceApi_Models_Responses_ErrorResponse`
- `401`: Unauthorized → `CommerceApi_Models_Responses_ErrorResponse`
- `403`: Forbidden → `CommerceApi_Models_Responses_ErrorResponse`
- `404`: Not Found → `CommerceApi_Models_Responses_ErrorResponse`
- `409`: Conflict → `CommerceApi_Models_Responses_ErrorResponse`
- `500`: Internal Server Error → `CommerceApi_Models_Responses_ErrorResponse`

**Response fields** (`CommerceApi_Models_Responses_GetVirtualBenefitResponse`)

See [CommerceApi_Models_Responses_GetVirtualBenefitResponse](#commerceapi-models-responses-getvirtualbenefitresponse) in Models.

**Response example:**
```json
{
  "status": 0,
  "commerceDigitalBenefit": {
    "id": "string",
    "grantableType": 0,
    "grantableAssetId": "string",
    "developerProductId": 0,
    "name": "string",
    "description": "string",
    "imageAssetId": 0
  }
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. `404`: Check the ID format and the path. The resource may not exist. 

**Rate Limits:** perApiKeyOwner: 30/minute, perIpApiKeyOverride: 120/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/commerce/v1/experiences/{EXPERIENCEID}/commerce-products/virtual-benefits/{ASSETID}"
```

### PUT /commerce/v1/experiences/{experienceId}/commerce-products/{commerceProductId}

Updates content on a draft commerce product.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `universe.commerce-product:write`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `experienceId` | path | `integer` | Yes |  |
| `commerceProductId` | path | `string` | Yes |  |

**Request Body:** `application/json` — Type: `CommerceApi_Models_Requests_UpdateCommerceProductDraftRequest`

See [CommerceApi_Models_Requests_UpdateCommerceProductDraftRequest](#commerceapi-models-requests-updatecommerceproductdraftrequest) in Models.

**Request example:**
```json
{
  "universeId": 0,
  "commerceProductId": {
    "id": 0
  },
  "grantables": [
    {
      "id": "string",
      "grantableType": 0,
      "grantableAssetId": "string",
      "developerProductId": 0,
      "name": "string",
      "description": "string",
      "imageAssetId": 0
    }
  ]
}
```

**Responses:**

- `204`: No Content
- `400`: Bad Request → `CommerceApi_Models_Responses_ErrorResponse`
- `401`: Unauthorized → `CommerceApi_Models_Responses_ErrorResponse`
- `403`: Forbidden → `CommerceApi_Models_Responses_ErrorResponse`
- `404`: Not Found → `CommerceApi_Models_Responses_ErrorResponse`
- `409`: Conflict → `CommerceApi_Models_Responses_ErrorResponse`
- `500`: Internal Server Error → `CommerceApi_Models_Responses_ErrorResponse`

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. `404`: Check the ID format and the path. The resource may not exist. 

**Rate Limits:** perApiKeyOwner: 30/minute, perIpApiKeyOverride: 120/minute

**Example:**
```bash
curl -X PUT -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/commerce/v1/experiences/{EXPERIENCEID}/commerce-products/{COMMERCEPRODUCTID}" \
  -H "Content-Type: application/json" \
  -d '{
  "universeId": 0,
  "commerceProductId": {
    "id": 0
  },
  "grantables": [
    {
      "id": "string",
      "grantableType": 0,
      "grantableAssetId": "string",
      "developerProductId": 0,
      "name": "string",
      "description": "string",
      "imageAssetId": 0
    }
  ]
}'
```

### DELETE /commerce/v1/experiences/{experienceId}/commerce-products/{commerceProductId}

Archive a commerce product for an experience.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `universe.commerce-product:write`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `experienceId` | path | `integer` | Yes |  |
| `commerceProductId` | path | `string` | Yes |  |

**Responses:**

- `204`: No Content
- `400`: Bad Request → `CommerceApi_Models_Responses_ErrorResponse`
- `401`: Unauthorized → `CommerceApi_Models_Responses_ErrorResponse`
- `403`: Forbidden → `CommerceApi_Models_Responses_ErrorResponse`
- `404`: Not Found → `CommerceApi_Models_Responses_ErrorResponse`
- `409`: Conflict → `CommerceApi_Models_Responses_ErrorResponse`
- `500`: Internal Server Error → `CommerceApi_Models_Responses_ErrorResponse`

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. `404`: Check the ID format and the path. The resource may not exist. 

**Rate Limits:** perApiKeyOwner: 30/minute, perIpApiKeyOverride: 120/minute

**Example:**
```bash
curl -X DELETE -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/commerce/v1/experiences/{EXPERIENCEID}/commerce-products/{COMMERCEPRODUCTID}"
```

### POST /commerce/v1/experiences/{experienceId}/commerce-products/{commerceProductId}/image

Updates image on a draft commerce product.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `universe.commerce-product:write`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `experienceId` | path | `integer` | Yes |  |
| `commerceProductId` | path | `string` | Yes |  |

**Request Body:** `multipart/form-data` — Type: `object`

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `UniverseId` | `integer` | No | Universe id. |
| `CommerceProductId.Id` | `integer` | No | The external commerce product id. |
| `CommerceProductId.ExternalId` | `string` | No | The full external commerce product id. |
| `ImageFile` | `string` | No | Image file. |

Send each property as its own form field, not as a JSON body. A JSON body can fail with 415. Upload `ImageFile` as a file. See the curl **Example** below.

**Responses:**

- `200`: OK → `CommerceApi_Models_Responses_UploadVirtualBenefitImageResponse`
- `400`: Bad Request → `CommerceApi_Models_Responses_ErrorResponse`
- `401`: Unauthorized → `CommerceApi_Models_Responses_ErrorResponse`
- `403`: Forbidden → `CommerceApi_Models_Responses_ErrorResponse`
- `404`: Not Found → `CommerceApi_Models_Responses_ErrorResponse`
- `409`: Conflict → `CommerceApi_Models_Responses_ErrorResponse`
- `500`: Internal Server Error → `CommerceApi_Models_Responses_ErrorResponse`

**Response fields** (`CommerceApi_Models_Responses_UploadVirtualBenefitImageResponse`)

See [CommerceApi_Models_Responses_UploadVirtualBenefitImageResponse](#commerceapi-models-responses-uploadvirtualbenefitimageresponse) in Models.

**Response example:**
```json
{
  "imageAssetId": 0
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. `404`: Check the ID format and the path. The resource may not exist. 

**Rate Limits:** perApiKeyOwner: 20/minute, perIpApiKeyOverride: 20/minute

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/commerce/v1/experiences/{EXPERIENCEID}/commerce-products/{COMMERCEPRODUCTID}/image" \
  -F "UniverseId=0" \
  -F "CommerceProductId.Id=0" \
  -F "CommerceProductId.ExternalId=string" \
  -F "ImageFile=@file.bin;type=application/octet-stream"
```

### PUT /commerce/v1/experiences/{experienceId}/commerce-products/{commerceProductId}/status

Update the status of a commerce product for an experience.

**Auth:** Cookie (`.ROBLOSECURITY`) or API Key (`x-api-key` header)

**Scopes:** `universe.commerce-product:write`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `experienceId` | path | `integer` | Yes |  |
| `commerceProductId` | path | `string` | Yes |  |

**Request Body:** `application/json` — Type: `CommerceApi_Models_Requests_UpdateCommerceProductStatusRequest`

See [CommerceApi_Models_Requests_UpdateCommerceProductStatusRequest](#commerceapi-models-requests-updatecommerceproductstatusrequest) in Models.

**Request example:**
```json
{
  "universeId": 0,
  "commerceProductId": {
    "id": 0
  },
  "newStatus": 0
}
```

**Responses:**

- `204`: No Content → `CommerceApi_Models_Responses_UpdateCommerceProductResponse`
- `400`: Bad Request → `CommerceApi_Models_Responses_ErrorResponse`
- `401`: Unauthorized → `CommerceApi_Models_Responses_ErrorResponse`
- `403`: Forbidden → `CommerceApi_Models_Responses_ErrorResponse`
- `404`: Not Found → `CommerceApi_Models_Responses_ErrorResponse`
- `409`: Conflict → `CommerceApi_Models_Responses_ErrorResponse`
- `500`: Internal Server Error → `CommerceApi_Models_Responses_ErrorResponse`

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. `404`: Check the ID format and the path. The resource may not exist. 

**Rate Limits:** perApiKeyOwner: 30/minute, perIpApiKeyOverride: 120/minute

**Example:**
```bash
curl -X PUT -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/commerce/v1/experiences/{EXPERIENCEID}/commerce-products/{COMMERCEPRODUCTID}/status" \
  -H "Content-Type: application/json" \
  -d '{
  "universeId": 0,
  "commerceProductId": {
    "id": 0
  },
  "newStatus": 0
}'
```

## Models

### CommerceApi_Models_Responses_ListCommerceProductsResponse

The response model for the ListCommerceProducts operation.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `commerceProducts` | `CommerceApi_Models_CommerceProductModel[]` | No | The commerce products between the previous and next selection cursors. |
| `previousCursor` | `string` | No | The previous selection cursor. |
| `nextCursor` | `string` | No | The next selection cursor. |
| `hasMore` | `boolean` | No | Indicates whether there are more results available. |

### CommerceApi_Models_Responses_ErrorResponse

This is the base class for all custom Exceptions that are thrown in this API.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `errorMessage` | `string` | No | The human readable error message. |
| `failureReason` | `CommerceApi_Models_Enums_FailureReason` | No | The FailureReason for the exception. This should be used by the frontend for translations. |
| `merchantPurchaseError` | `CommerceApi_Models_Responses_MerchantPurchaseError` | No | If necessary, server can include additional info about the errors to provide more context to the client. |

### CommerceApi_Models_Requests_CreateCommerceProductRequest

The request model for the CreateCommerceProduct operation.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `universeId` | `integer` | No | Universe id. |
| `commerceItemId` | `string` | No | Commerce item identifier. |
| `grantables` | `CommerceApi_Models_Requests_CreateCommerceGrantableRequest[]` | No | The commerce grantables to be bundled to the commerce item. |
| `initialStatus` | `CommerceCommon_Enums_ProductStatusType` | No | The status of the commerce product. |

### CommerceApi_Models_Responses_CreateCommerceProductResponse

The response model for the CreateCommerceProduct operation.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `commerceProduct` | `CommerceApi_Models_CommerceProductModel` | No | The commerce product that was created. |

### CommerceCommon_Enums_GrantableType

Values: `0`, `1`, `2`, `3`

### CommerceApi_Models_Responses_GetVirtualBenefitResponse

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `status` | `CommerceApi_Models_Responses_GetVirtualBenefitResponseStatusType` | No | The status of the GetVirtualBenefit operation. |
| `commerceDigitalBenefit` | `CommerceApi_Models_CommerceGrantableModel` | No | The virtual benefit that was retrieved. |

### CommerceApi_Models_Requests_UpdateCommerceProductDraftRequest

The request model for the CreateCommerceProduct operation.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `universeId` | `integer` | No | Universe id. |
| `commerceProductId` | `CommerceApi_Models_ExternalCommerceProductId` | No | Commerce product id. |
| `grantables` | `CommerceApi_Models_CommerceGrantableModel[]` | No | The commerce grantables to be bundled to the commerce item. |

### CommerceApi_Models_Responses_UploadVirtualBenefitImageResponse

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `imageAssetId` | `integer` | No | Image asset id. |

### CommerceApi_Models_Requests_UpdateCommerceProductStatusRequest

The request model for the UpdateCommerceProductStatus operation.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `universeId` | `integer` | No | Universe id. |
| `commerceProductId` | `CommerceApi_Models_ExternalCommerceProductId` | No | Commerce product id. |
| `newStatus` | `CommerceCommon_Enums_ProductStatusType` | No | New status of the commerce product after update. |

### CommerceApi_Models_ExternalCommerceProductId

Wrapper class for external commerce product id which can optionally include a prefix `COM-`.
i.e. COM-1234567890 or 1234567890

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | `integer` | No | The external commerce product id. |
| `externalId` | `string` | Output only | The full external commerce product id. |

### CommerceCommon_Enums_ProductStatusType

Values: `0`, `1`, `2`, `3`, `4`, `5`

### CommerceApi_Models_CommerceGrantableModel

Model for a commerce grantable.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | `string` | No | Id of the commerce grantable. |
| `grantableType` | `CommerceCommon_Enums_GrantableType` | No | The type of grantable. |
| `grantableAssetId` | `string` | No | Asset ID of the grantable. |
| `developerProductId` | `integer` | No | Set if the grantable is a developer product. This is the 'new' ID. |
| `name` | `string` | No | Name of the grantable. |
| `description` | `string` | No | Description of the grantable. |
| `imageAssetId` | `integer` | No | Asset ID of a previously uploaded image. |

### CommerceApi_Models_Responses_GetVirtualBenefitResponseStatusType

The status of the GetVirtualBenefit operation.

Values: `0`, `1`, `2`, `3`, `4`

### CommerceApi_Models_CommerceProductModel

Model for a commerce product.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | `string` | No | Id of the commerce product. |
| `commerceItem` | `CommerceApi_Models_CommerceItemModel` | No | The commerce item associated with the commerce product. |
| `commerceGrantables` | `CommerceApi_Models_CommerceGrantableModel[]` | No | The commerce grantables associated with the commerce product. |
| `bundlingFee` | `CommerceApi_Models_Responses_CommerceProductBundlingFeeModel` | No | The commerce product's bundling fee. |
| `reviewTasks` | `CommerceApi_Models_Responses_CommerceProductReviewTaskModel[]` | No | The violation associated with a moderated commerce product. |

### CommerceApi_Models_CommerceItemModel

Model for a commerce item.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | `string` | No | Id of the commerce item. |
| `merchantType` | `CommerceCommon_Enums_MerchantType` | No | The merchant type of the commerce item (e.g. Shopify, Amazon). |
| `merchantItemId` | `string` | No | The merchant's identifier for the commerce item. |
| `merchantItemDisplayName` | `string` | No | The merchant's display name for the commerce item. |
| `merchantItemDescription` | `string` | No | The merchant's description for the commerce item. |
| `defaultImageAssetId` | `integer` | No | THe default image asset ID for the commerce item. |
| `lastSyncedPrice` | `CommerceCommon_Models_Money` | No | The commerce item's price last synced from the merchant. |
| `variantCount` | `integer` | No | Number of variants for this item. |
| `defaultImageSourceUrl` | `string` | No | THe default image source url for the commerce item. |

### CommerceApi_Models_Responses_CommerceProductBundlingFeeModel

Represents a Roblox.Commerce.CommerceService.V1.CommerceProductBundlingFee.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `bundlingFeeAmount` | `CommerceCommon_Models_Money` | No | The bundling fee for the commerce product. |
| `note` | `string` | No | The optional note set by the bundler. |
| `status` | `Roblox_Commerce_CommerceService_V1_CommerceProductBundlingFeeStatus` | No | The status of the bundling fee. |

### CommerceApi_Models_Responses_CommerceProductReviewTaskModel

Model for a commerce product review task.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `reviewType` | `Roblox_Commerce_Shared_V1_ProductReviewType` | No |  |
| `reviewReferenceId` | `string` | No |  |

### Roblox_Commerce_Shared_V1_ProductReviewType

Values: `0`, `1`, `2`, `3`

### CommerceCommon_Models_Money

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `currencyCode` | `string` | No |  |
| `units` | `integer` | No |  |
| `nanos` | `integer` | No |  |

### Roblox_Commerce_CommerceService_V1_CommerceProductBundlingFeeStatus

Values: `0`, `1`, `2`, `3`

### CommerceCommon_Enums_MerchantType

Values: `0`, `1`, `2`

### CommerceApi_Models_Requests_CreateCommerceGrantableRequest

Create commerce grantable request associated with a create commerce product request.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `grantableType` | `CommerceCommon_Enums_GrantableType` | No | The type of grantable. |
| `assetId` | `string` | No | Asset ID of the grantable. |

### CommerceApi_Models_Enums_FailureReason

Failure reason that can be read by client to determine how to handle the error.

Values: `0`, `1`, `2`, `3`, `4`, `5`, `6`, `7`, `8`, `9`, `10`, `11`, `12`, `13`, `14`, `15`, `16`, `17`, `18`, `19`, `20`, `21`, `22`, `23`, `24`, `25`, `26`, `27`, `28`, `29`, `30`, `31`, `32`, `33`, `34`

### CommerceApi_Models_Responses_MerchantPurchaseError

Error response for merchant purchase flow.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `errorMessage` | `string` | No | The generic error message returned from merchant API. |
| `helpLink` | `string` | No | Generic help link for the error returned from merchant API. |
| `errorAttributes` | `CommerceApi_Models_Responses_MerchantErrorAttribute[]` | No | All available product images to display in the product detail page |

### CommerceApi_Models_Responses_MerchantErrorAttribute

Merchant error attributes with detailed error info.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `errorCode` | `CommerceCommon_Enums_MerchantPurchaseErrorCode` | No | Error code indicate the specific error returned from merchant API. Default_Payment_Method_Not_Set, Invalid_Payment_Method, etc. |
| `errorResolutionUrl` | `string` | No | Help link for the specific error returned from merchant API. Such as link to set up payment method, etc. |

### CommerceCommon_Enums_MerchantPurchaseErrorCode

Values: `0`, `1`, `2`, `3`, `4`, `5`, `6`, `7`, `8`