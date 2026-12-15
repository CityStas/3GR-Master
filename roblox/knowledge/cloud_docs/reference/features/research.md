---
name: "Research"
last_updated: 2026-12-14T17:58:11Z
type: feature
api_base_url: "https://apis.roblox.com"
endpoints: 4
auth: [api-key, oauth2, cookie]
description: "Query public platform data as a qualified researcher"
---

# Research

Query public platform data as a qualified researcher. Submit a structured query, check its status, and download its results once it completes. You can also retrieve your own researcher role grants.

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

- POST /vlop-api/v1/research/query — Submit a researcher query
- GET /vlop-api/v1/research/query/{job_id} — Get a researcher query's status
- GET /vlop-api/v1/research/query/{job_id}/result — Get a researcher query's result
- GET /vlop-api/v1/researcher/roles — Get the caller's researcher-role grants

## Endpoints

### POST /vlop-api/v1/research/query

Submit a researcher query

Submits a structured researcher query for asynchronous execution. The caller is authenticated by the API Gateway (API key or OAuth2) and must hold an active qualified researcher (QR) role grant; that entitlement governs the datasets, fields, and filters they may query. Vetted researcher (VR) data access is served through the data clean room, not this API. Returns a job id used to poll the query's status and fetch its result once it has completed.

**Auth:** API Key (`x-api-key` header)

**Scopes:** `research:query`

**Request Body:** `application/json` — Type: `internal_controller_http_controller.SubmitQueryRequest`

See [internal_controller_http_controller.SubmitQueryRequest](#internal-controller-http-controller-submitqueryrequest) in Models.

**Request example:**
```json
{
  "dataset": "string",
  "fields": [
    "string"
  ],
  "query": "..."
}
```

**Responses:**

- `200`: OK → `internal_controller_http_controller.SubmitQueryResponse`
- `400`: Bad Request → `internal_controller_http_controller.ErrorBody`
- `401`: Unauthorized → `internal_controller_http_controller.ErrorBody`
- `403`: Forbidden → `internal_controller_http_controller.ErrorBody`
- `429`: Too Many Requests → `internal_controller_http_controller.ErrorBody`
- `500`: Internal Server Error → `internal_controller_http_controller.ErrorBody`
- `502`: Bad Gateway → `internal_controller_http_controller.ErrorBody`

**Response fields** (`internal_controller_http_controller.SubmitQueryResponse`)

See [internal_controller_http_controller.SubmitQueryResponse](#internal-controller-http-controller-submitqueryresponse) in Models.

**Response example:**
```json
{
  "data": {
    "id": "string",
    "state": "string"
  }
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. `429`: Retry with exponential backoff (start at 1s). 

**Rate Limits:** perApiKeyOwner: 10/minute, perIp: 60/minute

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/vlop-api/v1/research/query" \
  -H "Content-Type: application/json" \
  -d '{
  "dataset": "string",
  "fields": [
    "string"
  ],
  "query": "..."
}'
```

### GET /vlop-api/v1/research/query/{job_id}

Get a researcher query's status

Returns the current lifecycle state of a query job. The caller must hold an active qualified researcher (QR) role grant, and only the researcher who submitted the job may read it.

**Auth:** API Key (`x-api-key` header)

**Scopes:** `research:query`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `job_id` | path | `string` | Yes | Query job id |

**Responses:**

- `200`: OK → `internal_controller_http_controller.QueryStatusResponse`
- `400`: Bad Request → `internal_controller_http_controller.ErrorBody`
- `401`: Unauthorized → `internal_controller_http_controller.ErrorBody`
- `403`: Forbidden → `internal_controller_http_controller.ErrorBody`
- `404`: Not Found → `internal_controller_http_controller.ErrorBody`
- `500`: Internal Server Error → `internal_controller_http_controller.ErrorBody`
- `502`: Bad Gateway → `internal_controller_http_controller.ErrorBody`

**Response fields** (`internal_controller_http_controller.QueryStatusResponse`)

See [internal_controller_http_controller.QueryStatusResponse](#internal-controller-http-controller-querystatusresponse) in Models.

**Response example:**
```json
{
  "data": {
    "job_id": "string",
    "state": "string"
  }
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. `404`: Check the ID format and the path. The resource may not exist. 

**Rate Limits:** perApiKeyOwner: 60/minute, perIp: 60/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/vlop-api/v1/research/query/{JOB_ID}"
```

### GET /vlop-api/v1/research/query/{job_id}/result

Get a researcher query's result

Returns presigned download links for a completed query job. The output is split across several files, so all of them must be fetched to have the complete extract; the links expire (see url_expires_at) and can be re-requested from this endpoint until the result stops being downloadable (see expires_at). While the job is still SUBMITTED or RUNNING (or ended without a result) it returns the current state and no links, so the client can poll. The caller must hold an active qualified researcher (QR) role grant, and only the researcher who submitted the job may read it.

**Auth:** API Key (`x-api-key` header)

**Scopes:** `research:query`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `job_id` | path | `string` | Yes | Query job id |

**Responses:**

- `200`: OK → `internal_controller_http_controller.QueryResultResponse`
- `400`: Bad Request → `internal_controller_http_controller.ErrorBody`
- `401`: Unauthorized → `internal_controller_http_controller.ErrorBody`
- `403`: Forbidden → `internal_controller_http_controller.ErrorBody`
- `404`: Not Found → `internal_controller_http_controller.ErrorBody`
- `500`: Internal Server Error → `internal_controller_http_controller.ErrorBody`
- `502`: Bad Gateway → `internal_controller_http_controller.ErrorBody`
- `503`: Service Unavailable → `internal_controller_http_controller.ErrorBody`

**Response fields** (`internal_controller_http_controller.QueryResultResponse`)

See [internal_controller_http_controller.QueryResultResponse](#internal-controller-http-controller-queryresultresponse) in Models.

**Response example:**
```json
{
  "data": {
    "expires_at": "string",
    "files": [
      "..."
    ],
    "format": "string",
    "job_id": "string",
    "row_count": 0,
    "state": "string",
    "url_expires_at": "string"
  }
}
```

**Error handling:** `400`: The request has an invalid argument. Check the field named in the error message against the parameter and request body tables above. `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. `404`: Check the ID format and the path. The resource may not exist. 

**Rate Limits:** perApiKeyOwner: 60/minute, perIp: 60/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/vlop-api/v1/research/query/{JOB_ID}/result"
```

### GET /vlop-api/v1/researcher/roles

Get the caller's researcher-role grants

Returns every DSA researcher-role grant held by the authenticated caller, newest first: the tier (QR qualified / VR vetted), its state (APPROVED or REVOKED), when it was granted, and when access ends. Holding no grants is not an error; the list is simply empty. Grants are written by Safety Platform decisions, so this is a read-only view of them. expires_at is the expiry recorded from the approval decision and is returned only for an APPROVED grant; it is absent for a REVOKED grant, whose access has already ended, and for a grant recorded with no expiry. An APPROVED grant whose expires_at has passed no longer authorizes the query API.

**Auth:** API Key (`x-api-key` header)

**Scopes:** `research.role:read`

**Responses:**

- `200`: OK → `internal_controller_http_controller.ResearcherRolesResponse`
- `401`: Unauthorized → `internal_controller_http_controller.ErrorBody`
- `403`: Forbidden → `internal_controller_http_controller.ErrorBody`
- `500`: Internal Server Error → `internal_controller_http_controller.ErrorBody`
- `502`: Bad Gateway → `internal_controller_http_controller.ErrorBody`

**Response fields** (`internal_controller_http_controller.ResearcherRolesResponse`)

See [internal_controller_http_controller.ResearcherRolesResponse](#internal-controller-http-controller-researcherrolesresponse) in Models.

**Response example:**
```json
{
  "data": {
    "roles": [
      "..."
    ]
  }
}
```

**Error handling:** `401`: Check that your API key/token is valid and not expired. `403`: Verify your API key has the required scopes listed above. 

**Rate Limits:** perApiKeyOwner: 60/minute, perIp: 60/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/vlop-api/v1/researcher/roles"
```

## Models

### internal_controller_http_controller.SubmitQueryRequest

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `dataset` | `string` | Yes |  |
| `fields` | `string[]` | No | Fields is the projection; omitted means the dataset's default fields. |
| `query` | `object` | No | Query is the filter DSL ({and\|or\|not:[{operation,field_name,field_values}]}). |

### internal_controller_http_controller.SubmitQueryResponse

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `data` | `internal_controller_http_controller.SubmitQueryData` | No |  |

### internal_controller_http_controller.ErrorBody

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `error` | `string` | No |  |

### internal_controller_http_controller.QueryStatusResponse

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `data` | `internal_controller_http_controller.QueryStatusData` | No |  |

### internal_controller_http_controller.QueryResultResponse

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `data` | `internal_controller_http_controller.QueryResultData` | No |  |

### internal_controller_http_controller.ResearcherRolesResponse

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `data` | `internal_controller_http_controller.ResearcherRolesData` | No |  |

### internal_controller_http_controller.ResearcherRolesData

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `roles` | `internal_controller_http_controller.ResearcherRoleData[]` | No | Roles is every grant held by the caller; empty when they hold none. |

### internal_controller_http_controller.ResearcherRoleData

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `expires_at` | `string` | No | ExpiresAt is when an APPROVED grant's access ends, RFC 3339; absent when the grant has no expiry. |
| `granted_at` | `string` | No | GrantedAt is when the grant was first recorded, RFC 3339. |
| `role` | `string` | No | Role is the granted tier: QR (qualified) or VR (vetted). |
| `state` | `string` | No | State is the grant's lifecycle state. |

### internal_controller_http_controller.QueryResultData

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `expires_at` | `string` | No | ExpiresAt is when the result stops being downloadable at all, RFC 3339. |
| `files` | `internal_controller_http_controller.ResultFile[]` | No | Files are the result objects, one presigned URL each. All must be fetched to have the complete extract. Empty when the query matched no rows. |
| `format` | `string` | No | Format is the encoding of every file. |
| `job_id` | `string` | No | JobID is the public id of the query job. |
| `row_count` | `integer` | No | RowCount is the total across all files, so a client can verify it reassembled the complete extract. |
| `state` | `string` | No | State is the job's current lifecycle state. |
| `url_expires_at` | `string` | No | URLExpiresAt is when these links stop working, RFC 3339; never later than ExpiresAt. Re-request this endpoint for fresh links until then. |

### internal_controller_http_controller.ResultFile

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `download_url` | `string` | No | DownloadURL is the time-limited presigned link to this file. |
| `name` | `string` | No | Name is the object's file name under the job's result prefix. |

### internal_controller_http_controller.QueryStatusData

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `job_id` | `string` | No | JobID is the public id of the query job. |
| `state` | `string` | No | State is the job's current lifecycle state. |

### internal_controller_http_controller.SubmitQueryData

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | `string` | No | ID is the public job id used to poll status and fetch results. |
| `state` | `string` | No | State is the job's lifecycle state; a freshly submitted job is SUBMITTED. |