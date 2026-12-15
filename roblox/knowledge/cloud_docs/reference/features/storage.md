---
name: "Data and memory stores"
last_updated: 2026-12-14T17:58:11Z
type: feature
api_base_url: "https://apis.roblox.com"
endpoints: 40
legacy_endpoints: 14
auth: [api-key, oauth2, cookie]
description: "Manage persistent player data using standard data stores, ordered data stores, and memory stores"
---

# Data and memory stores

Manage persistent player data using standard data stores, ordered data stores, and memory stores. See the [Data Stores Guide](/docs/en-us/cloud/guides/data-stores.md) for implementation examples.

Common use cases include:

- **Player Data Management**: [Store](#Cloud_CreateDataStoreEntry__Using_Universes) and [retrieve](#Cloud_GetDataStoreEntry__Using_Universes_DataStores) player profiles, inventories, and progress
- **Leaderboards**: Use [ordered data stores](#Cloud_ListOrderedDataStoreEntries) to create global or per-experience leaderboards sorted by score
- **Customer Support Tools**: Build external portals to [view](#Cloud_GetDataStoreEntry__Using_Universes_DataStores) and [modify](#Cloud_UpdateDataStoreEntry__Using_Universes_DataStores) player data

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

Every endpoint in this feature. Endpoints marked *(legacy page)* are deprecated, have a recommended replacement, are served from a legacy domain instead of the base URL, or accept only cookie authentication. They are documented on [Data and memory stores (legacy)](/docs/cloud/reference/features/storage-legacy.md).

- GET /cloud/v2/universes/{universe_id}/data-stores — List Data Stores
- POST /cloud/v2/universes/{universe_id}/data-stores:snapshot — Snapshot Data Stores
- DELETE /cloud/v2/universes/{universe_id}/data-stores/{data_store_id} — Delete Data Store
- POST /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}:undelete — Undelete Data Store
- GET /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/entries — List Data Store Entries
- POST /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/entries — Create Data Store Entry
- GET /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/entries/{entry_id} — Get Data Store Entry
- PATCH /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/entries/{entry_id} — Update Data Store Entry
- DELETE /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/entries/{entry_id} — Delete Data Store Entry
- POST /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/entries/{entry_id}:increment — Increment Data Store Entry
- GET /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/entries/{entry_id}:listRevisions — List Data Store Entry Revisions
- GET /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/scopes/{scope_id}/entries — List Data Store Entries
- POST /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/scopes/{scope_id}/entries — Create Data Store Entry
- GET /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/scopes/{scope_id}/entries/{entry_id} — Get Data Store Entry
- PATCH /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/scopes/{scope_id}/entries/{entry_id} — Update Data Store Entry
- DELETE /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/scopes/{scope_id}/entries/{entry_id} — Delete Data Store Entry
- POST /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/scopes/{scope_id}/entries/{entry_id}:increment — Increment Data Store Entry
- GET /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/scopes/{scope_id}/entries/{entry_id}:listRevisions — List Data Store Entry Revisions
- POST /cloud/v2/universes/{universe_id}/memory-store:flush — Flush Memory Store
- GET /cloud/v2/universes/{universe_id}/memory-store/operations/{operation_id} — Get Memory Store Flush Operation
- POST /cloud/v2/universes/{universe_id}/memory-store/queues/{queue_id}/items — Create Memory Store Queue Item
- POST /cloud/v2/universes/{universe_id}/memory-store/queues/{queue_id}/items:discard — Discard Memory Store Queue Items
- GET /cloud/v2/universes/{universe_id}/memory-store/queues/{queue_id}/items:read — Read Memory Store Queue Items
- GET /cloud/v2/universes/{universe_id}/memory-store/sorted-maps/{sorted_map_id}/items — List Memory Store Sorted Map Items
- POST /cloud/v2/universes/{universe_id}/memory-store/sorted-maps/{sorted_map_id}/items — Create Memory Store Sorted Map Item
- GET /cloud/v2/universes/{universe_id}/memory-store/sorted-maps/{sorted_map_id}/items/{item_id} — Get Memory Store Sorted Map Item
- PATCH /cloud/v2/universes/{universe_id}/memory-store/sorted-maps/{sorted_map_id}/items/{item_id} — Update Memory Store Sorted Map Item
- DELETE /cloud/v2/universes/{universe_id}/memory-store/sorted-maps/{sorted_map_id}/items/{item_id} — Delete Memory Store Sorted Map Item
- GET /cloud/v2/universes/{universe_id}/ordered-data-stores/{ordered_data_store_id}/scopes/{scope_id}/entries — List Ordered Data Store Entries
- POST /cloud/v2/universes/{universe_id}/ordered-data-stores/{ordered_data_store_id}/scopes/{scope_id}/entries — Create Ordered Data Store Entry
- GET /cloud/v2/universes/{universe_id}/ordered-data-stores/{ordered_data_store_id}/scopes/{scope_id}/entries/{entry_id} — Get Ordered Data Store Entry
- PATCH /cloud/v2/universes/{universe_id}/ordered-data-stores/{ordered_data_store_id}/scopes/{scope_id}/entries/{entry_id} — Update Ordered Data Store Entry
- DELETE /cloud/v2/universes/{universe_id}/ordered-data-stores/{ordered_data_store_id}/scopes/{scope_id}/entries/{entry_id} — Delete Ordered Data Store Entry
- POST /cloud/v2/universes/{universe_id}/ordered-data-stores/{ordered_data_store_id}/scopes/{scope_id}/entries/{entry_id}:increment — Increment Ordered Data Store Entry
- GET /cloud/v2/universes/{universe}/memory-store/hash-maps/{hash-map}/items — List Keys
- POST /cloud/v2/universes/{universe}/memory-store/hash-maps/{hash-map}/items — Create Memory Store Hash Map Item
- POST /cloud/v2/universes/{universe}/memory-store/hash-maps/{hash-map}/items:batchGet — Batch Get Memory Store Hash Map Items
- GET /cloud/v2/universes/{universe}/memory-store/hash-maps/{hash-map}/items/{item} — Get Memory Store Hash Map Item
- PATCH /cloud/v2/universes/{universe}/memory-store/hash-maps/{hash-map}/items/{item} — Update Memory Store Hash Map Item
- DELETE /cloud/v2/universes/{universe}/memory-store/hash-maps/{hash-map}/items/{item} — Delete Memory Store Hash Map Item
- GET /datastores/v1/universes/{universeId}/standard-datastores — List data stores in an experience *(legacy page, use `GET /cloud/v2/universes/{universe_id}/data-stores`)*
- GET /datastores/v1/universes/{universeId}/standard-datastores/datastore/entries — List entries *(legacy page, use `GET /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/entries`, `GET /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/scopes/{scope_id}/entries`)*
- GET /datastores/v1/universes/{universeId}/standard-datastores/datastore/entries/entry — Get entry. *(legacy page, use `GET /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/entries/{entry_id}`, `GET /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/scopes/{scope_id}/entries/{entry_id}`)*
- POST /datastores/v1/universes/{universeId}/standard-datastores/datastore/entries/entry — Set entry. *(legacy page, use `PATCH /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/entries/{entry_id}`, `PATCH /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/scopes/{scope_id}/entries/{entry_id}`)*
- DELETE /datastores/v1/universes/{universeId}/standard-datastores/datastore/entries/entry — Delete entry. *(legacy page, use `DELETE /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/entries/{entry_id}`, `DELETE /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/scopes/{scope_id}/entries/{entry_id}`)*
- POST /datastores/v1/universes/{universeId}/standard-datastores/datastore/entries/entry/increment — Increment entry *(legacy page, use `POST /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/entries/{entry_id}:increment`, `POST /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/scopes/{scope_id}/entries/{entry_id}:increment`)*
- GET /datastores/v1/universes/{universeId}/standard-datastores/datastore/entries/entry/versions — List entry versions *(legacy page, use `GET /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/entries/{entry_id}:listRevisions`, `GET /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/scopes/{scope_id}/entries/{entry_id}:listRevisions`)*
- GET /datastores/v1/universes/{universeId}/standard-datastores/datastore/entries/entry/versions/version — Get entry version. *(legacy page, use `GET /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/entries/{entry_id}`, `GET /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/scopes/{scope_id}/entries/{entry_id}`)*
- GET /ordered-data-stores/v1/universes/{universeId}/orderedDataStores/{orderedDataStore}/scopes/{scope}/entries — List Ordered Data Store Entries *(legacy page, use `GET /cloud/v2/universes/{universe_id}/ordered-data-stores/{ordered_data_store_id}/scopes/{scope_id}/entries`)*
- POST /ordered-data-stores/v1/universes/{universeId}/orderedDataStores/{orderedDataStore}/scopes/{scope}/entries — Create Ordered Data Store Entry *(legacy page, use `POST /cloud/v2/universes/{universe_id}/ordered-data-stores/{ordered_data_store_id}/scopes/{scope_id}/entries`)*
- GET /ordered-data-stores/v1/universes/{universeId}/orderedDataStores/{orderedDataStore}/scopes/{scope}/entries/{entry} — Get Ordered Data Store Entry *(legacy page, use `GET /cloud/v2/universes/{universe_id}/ordered-data-stores/{ordered_data_store_id}/scopes/{scope_id}/entries/{entry_id}`)*
- PATCH /ordered-data-stores/v1/universes/{universeId}/orderedDataStores/{orderedDataStore}/scopes/{scope}/entries/{entry} — Update Ordered Data Store Entry *(legacy page, use `PATCH /cloud/v2/universes/{universe_id}/ordered-data-stores/{ordered_data_store_id}/scopes/{scope_id}/entries/{entry_id}`)*
- DELETE /ordered-data-stores/v1/universes/{universeId}/orderedDataStores/{orderedDataStore}/scopes/{scope}/entries/{entry} — Delete Ordered Data Store Entry *(legacy page, use `DELETE /cloud/v2/universes/{universe_id}/ordered-data-stores/{ordered_data_store_id}/scopes/{scope_id}/entries/{entry_id}`)*
- POST /ordered-data-stores/v1/universes/{universeId}/orderedDataStores/{orderedDataStore}/scopes/{scope}/entries/{entry}:increment — Increment Ordered Data Store Entry *(legacy page, use `POST /cloud/v2/universes/{universe_id}/ordered-data-stores/{ordered_data_store_id}/scopes/{scope_id}/entries/{entry_id}:increment`)*

## Endpoints

### GET /cloud/v2/universes/{universe_id}/data-stores

List Data Stores

Returns a list of data stores.

Data stores scheduled for permanent deletion are omitted from the results
by default (or when `showDeleted` is set to `false`). When this is the
case, the operation will check up to 512 data stores. If all checked data
stores are deleted, it will return an empty list with a page token to
continue iteration.

**Auth:** API Key (`x-api-key` header)

**Scopes:** `universe-datastores.control:list`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universe_id` | path | `string` | Yes | The universe ID. |
| `maxPageSize` | query | `integer` | No | The maximum number of data stores to return. The service might return fewer than this value. If unspecified, at most 10 data stores are returned. The maximum value is 100 and higher values are set to 100. |
| `pageToken` | query | `string` | No | A page token, received from a previous call, to retrieve a subsequent page.  When paginating, all other parameters provided to the subsequent call must match the call that provided the page token. |
| `filter` | query | `string` | No | This field may be set in order to filter the resources returned.  The `filter` field supports a very small subset of CEL:  * Only the `id` field is supported. * Only the `startsWith` function is available; no other operators nor   built-ins are supported.  Example filter: `id.startsWith("foo")` |
| `showDeleted` | query | `boolean` | No | If true, resources marked for pending deletion will be included in the results. |

**Responses:**

- `200`: OK → `ListDataStoresResponse`

**Response fields** (`ListDataStoresResponse`)

See [ListDataStoresResponse](#listdatastoresresponse) in Models.

**Response example:**
```json
{
  "dataStores": [
    {
      "path": "string",
      "createTime": "2024-01-01T00:00:00Z",
      "expireTime": "2024-01-01T00:00:00Z",
      "state": "ACTIVE",
      "id": "string"
    }
  ],
  "nextPageToken": "string"
}
```

**Rate Limits:** perApiKeyOwner: 1000000/minute
**Rate Limit Note:** Data stores requests are subject to additional throttling limits described in the [Open Cloud guide for data stores](https://create.roblox.com/docs/cloud/guides/data-stores/throttling).

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud/v2/universes/{UNIVERSE_ID}/data-stores"
```

### DELETE /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}

Delete Data Store

Schedules the specified data store for permanent deletion.

This operation assigns the data store an expiry time 30 days in the future,
at which point permanent deletion begins. To cancel, use the
`UndeleteDataStore` operation before the data store's expiry time.

Permanent deletion consists of deleting all of the entries in the data
store and then the data store resource itself. The data store is no longer
returned by the `ListDataStores` Open Cloud endpoint or
`ListDataStoresAsync` Luau API, and you can reuse the data store's name.

The duration of the permanent deletion process depends on the number of
entries in the data store. However, you can expect a data store with 1
million or fewer entries to be permanently deleted within 3 days.

Data stores scheduled for permanent deletion are returned by the
`ListDataStores` Open Cloud endpoint when the query parameter `showDeleted`
is set to `true`. In the return value, each data store will have a
`DELETED` state and an `expireTime` field.

Data stores scheduled for permanent deletion are immediately made
inaccessible, meaning attempts to read or write to their entries will fail.

Note: Due to caching in the backend service, attempts to read from or write
to entries in these data stores can continue to succeed for a limited time
after the deletion:
* `GetDataStoreEntry`: can succeed for up to 24 hours.
* All other endpoints: can succeed for several minutes.

If the data store is already in a `DELETED` state, this operation is a
no-op, and the data store is returned as-is.

**Auth:** API Key (`x-api-key` header)

**Scopes:** `universe-datastores.control:delete`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universe_id` | path | `string` | Yes | The universe ID. |
| `data_store_id` | path | `string` | Yes | The data-store ID. |

**Responses:**

- `200`: OK → `DataStore`

**Response fields** (`DataStore`)

See [DataStore](#datastore) in Models.

**Response example:**
```json
{
  "path": "string",
  "createTime": "2024-01-01T00:00:00Z",
  "expireTime": "2024-01-01T00:00:00Z",
  "state": "ACTIVE",
  "id": "string"
}
```

**Rate Limits:** perApiKeyOwner: 1000000/minute
**Rate Limit Note:** Data stores requests are subject to additional throttling limits described in the [Open Cloud guide for data stores](https://create.roblox.com/docs/cloud/guides/data-stores/throttling).

**Example:**
```bash
curl -X DELETE -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud/v2/universes/{UNIVERSE_ID}/data-stores/{DATA_STORE_ID}"
```

### GET /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/entries

List Data Store Entries

Returns a list of entries from a data store.

Only the `path` and `id` fields are populated; use `GetDataStoreEntry`
to retrieve other fields.

Specify the wildcard scope (`-`) to list entries from all scopes.

**Auth:** API Key (`x-api-key` header)

**Scopes:** `universe-datastores.objects:list`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universe_id` | path | `string` | Yes | The universe ID. |
| `data_store_id` | path | `string` | Yes | The data-store ID. |
| `maxPageSize` | query | `integer` | No | The maximum number of data store entries to return. The service might return fewer than this value. If unspecified, at most 10 data store entries are returned. The maximum value is 256 and higher values are set to 256. |
| `pageToken` | query | `string` | No | A page token, received from a previous call, to retrieve a subsequent page.  When paginating, all other parameters provided to the subsequent call must match the call that provided the page token. |
| `filter` | query | `string` | No | This field may be set in order to filter the resources returned.  The `filter` field supports a very small subset of CEL:  * Only the `id` field is supported. * Only the `startsWith` function is available; no other operators nor   built-ins are supported.  Example filter: `id.startsWith("foo")` |
| `showDeleted` | query | `boolean` | No | If true, resources marked for pending deletion will be included in the results. |

**Responses:**

- `200`: OK → `ListDataStoreEntriesResponse`

**Response fields** (`ListDataStoreEntriesResponse`)

See [ListDataStoreEntriesResponse](#listdatastoreentriesresponse) in Models.

**Response example:**
```json
{
  "dataStoreEntries": [
    {
      "path": "string",
      "createTime": "2024-01-01T00:00:00Z",
      "revisionId": "string",
      "revisionCreateTime": "2024-01-01T00:00:00Z",
      "state": "ACTIVE",
      "etag": "string",
      "value": "...",
      "id": "string",
      "users": "...",
      "attributes": "..."
    }
  ],
  "nextPageToken": "string"
}
```

**Rate Limits:** perApiKeyOwner: 1000000/minute
**Rate Limit Note:** Data stores requests are subject to additional throttling limits described in the [Open Cloud guide for data stores](https://create.roblox.com/docs/cloud/guides/data-stores/throttling).

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud/v2/universes/{UNIVERSE_ID}/data-stores/{DATA_STORE_ID}/entries"
```

### POST /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/entries

Create Data Store Entry

Creates an entry with the provided ID and value.

Returns a 400 Bad Request if the entry exists.

**Auth:** API Key (`x-api-key` header)

**Scopes:** `universe-datastores.objects:create`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universe_id` | path | `string` | Yes | The universe ID. |
| `data_store_id` | path | `string` | Yes | The data-store ID. |
| `id` | query | `string` | No | The ID to use for the data store entry, which will become the final component of the data store entry's resource path.  This value should be a 1-50 character string. We strongly recommend using only lowercase letters, numeric digits, and hyphens. |

**Request Body:** `application/json` — Type: `DataStoreEntry`

See [DataStoreEntry](#datastoreentry) in Models.

**Request example:**
```json
{
  "path": "string",
  "etag": "string",
  "value": "...",
  "users": [
    "string"
  ],
  "attributes": "..."
}
```

**Responses:**

- `200`: OK → `DataStoreEntry`

**Response fields** (`DataStoreEntry`)

See [DataStoreEntry](#datastoreentry) in Models.

**Response example:**
```json
{
  "path": "string",
  "createTime": "2024-01-01T00:00:00Z",
  "revisionId": "string",
  "revisionCreateTime": "2024-01-01T00:00:00Z",
  "state": "ACTIVE",
  "etag": "string",
  "value": "...",
  "id": "string",
  "users": [
    "string"
  ],
  "attributes": "..."
}
```

**Rate Limits:** perApiKeyOwner: 1000000/minute
**Rate Limit Note:** Data stores requests are subject to additional throttling limits described in the [Open Cloud guide for data stores](https://create.roblox.com/docs/cloud/guides/data-stores/throttling).

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud/v2/universes/{UNIVERSE_ID}/data-stores/{DATA_STORE_ID}/entries" \
  -H "Content-Type: application/json" \
  -d '{
  "path": "string",
  "etag": "string",
  "value": "...",
  "users": [
    "string"
  ],
  "attributes": "..."
}'
```

### GET /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/entries/{entry_id}

Get Data Store Entry

Gets the specified entry.

To get the entry at a specific revision, add `@<revisionId>` to the end of
the path.

For example, to get `my-entry` at the revision ID
`08DC3D3F43F9FCC1.0000000001.08DC3D3F43F9FCC1.01`, use the path
`/cloud/v2/universes/1234/data-stores/5678/entries/my-entry@08DC3D3F43F9FCC1.0000000001.08DC3D3F43F9FCC1.01`.

If your entry ID contains one or more `@` characters, and you want to get
the latest version rather than at any specific revision, append the special
revision ID `@latest` to the end of the path. Otherwise, the segment of the
entry ID after the last `@` will be interpreted as a revision ID.

For example, to get the latest revision of `my-entry`, use the path
`/cloud/v2/universes/1234/data-stores/5678/entries/my@entry@latest`.

To get the entry that was current at a specific time, add
`@latest:<timestamp>` to the end of the path, where `<timestamp>` is
RFC-3339 formatted. The given timestamp must be after
the Unix epoch (1/1/1970) and not more than ten minutes in the future.

For example, to get the revision of `my-entry` that was current on
12/2/2024 at 06:00 UTC, use the path
`/cloud/v2/universes/1234/data-stores/5678/entries/my-entry@latest:2024-12-02T06:00:00Z`.

**Auth:** API Key (`x-api-key` header)

**Scopes:** `universe-datastores.objects:read`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universe_id` | path | `string` | Yes | The universe ID. |
| `data_store_id` | path | `string` | Yes | The data-store ID. |
| `entry_id` | path | `string` | Yes | The entry ID. |

**Responses:**

- `200`: OK → `DataStoreEntry`

**Response fields** (`DataStoreEntry`)

See [DataStoreEntry](#datastoreentry) in Models.

**Response example:**
```json
{
  "path": "string",
  "createTime": "2024-01-01T00:00:00Z",
  "revisionId": "string",
  "revisionCreateTime": "2024-01-01T00:00:00Z",
  "state": "ACTIVE",
  "etag": "string",
  "value": "...",
  "id": "string",
  "users": [
    "string"
  ],
  "attributes": "..."
}
```

**Rate Limits:** perApiKeyOwner: 1000000/minute
**Rate Limit Note:** Data stores requests are subject to additional throttling limits described in the [Open Cloud guide for data stores](https://create.roblox.com/docs/cloud/guides/data-stores/throttling).

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud/v2/universes/{UNIVERSE_ID}/data-stores/{DATA_STORE_ID}/entries/{ENTRY_ID}"
```

### PATCH /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/entries/{entry_id}

Update Data Store Entry

Updates the value, attributes, and users of an entry.

Updating specific revisions of the entry is **unsupported**. If you specify
a revision ID in the path and `allow_missing` is `true`, the update request
will instead create a new entry with the `@<revisionId>` suffix as part of
the key.

Partial update is **unsupported**. If attributes or users are not
provided when updating the value, they will be cleared. Value must always
be provided when updating an entry.

**Auth:** API Key (`x-api-key` header)

**Scopes:** `universe-datastores.objects:update`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universe_id` | path | `string` | Yes | The universe ID. |
| `data_store_id` | path | `string` | Yes | The data-store ID. |
| `entry_id` | path | `string` | Yes | The entry ID. |
| `allowMissing` | query | `boolean` | No | If set to true, and the data store entry is not found, a data store entry is created. |

**Request Body:** `application/json` — Type: `DataStoreEntry`

See [DataStoreEntry](#datastoreentry) in Models.

**Request example:**
```json
{
  "path": "string",
  "etag": "string",
  "value": "...",
  "users": [
    "string"
  ],
  "attributes": "..."
}
```

**Responses:**

- `200`: OK → `DataStoreEntry`

**Response fields** (`DataStoreEntry`)

See [DataStoreEntry](#datastoreentry) in Models.

**Response example:**
```json
{
  "path": "string",
  "createTime": "2024-01-01T00:00:00Z",
  "revisionId": "string",
  "revisionCreateTime": "2024-01-01T00:00:00Z",
  "state": "ACTIVE",
  "etag": "string",
  "value": "...",
  "id": "string",
  "users": [
    "string"
  ],
  "attributes": "..."
}
```

**Rate Limits:** perApiKeyOwner: 1000000/minute
**Rate Limit Note:** Data stores requests are subject to additional throttling limits described in the [Open Cloud guide for data stores](https://create.roblox.com/docs/cloud/guides/data-stores/throttling).

**Example:**
```bash
curl -X PATCH -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud/v2/universes/{UNIVERSE_ID}/data-stores/{DATA_STORE_ID}/entries/{ENTRY_ID}" \
  -H "Content-Type: application/json" \
  -d '{
  "path": "string",
  "etag": "string",
  "value": "...",
  "users": [
    "string"
  ],
  "attributes": "..."
}'
```

### DELETE /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/entries/{entry_id}

Delete Data Store Entry

Marks the specified entry for deletion.

Entries are not be deleted immediately; instead, the `state` field will
be set to `DELETED`. Permanent deletion occurs after 30 days.

On success, returns 200 OK. If the entry doesn't exist, returns
404 Not Found.

**Auth:** API Key (`x-api-key` header)

**Scopes:** `universe-datastores.objects:delete`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universe_id` | path | `string` | Yes | The universe ID. |
| `data_store_id` | path | `string` | Yes | The data-store ID. |
| `entry_id` | path | `string` | Yes | The entry ID. |

**Responses:**

- `200`: OK

**Rate Limits:** perApiKeyOwner: 1000000/minute
**Rate Limit Note:** Data stores requests are subject to additional throttling limits described in the [Open Cloud guide for data stores](https://create.roblox.com/docs/cloud/guides/data-stores/throttling).

**Example:**
```bash
curl -X DELETE -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud/v2/universes/{UNIVERSE_ID}/data-stores/{DATA_STORE_ID}/entries/{ENTRY_ID}"
```

### POST /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/entries/{entry_id}:increment

Increment Data Store Entry

Increments the value of the specified entry. Both the existing value and
the increment amount must be integers.

If the entry doesn't exist, creates an entry with the specified value.

Incrementing specific revisions of the entry is **unsupported**. If you
specify a revision ID in the path, the increment request will create a new
entry with the `@<revisionId>` suffix as part of the key.

Known issue: the value may be incremented past the valid range of  values.
When this happens, the returned value will be clamped to the valid range,
but the backend may persist the original value. This behavior is maintained
for backwards compatibility reasons, but may change in a future version of
this API.

**Auth:** API Key (`x-api-key` header)

**Scopes:** `universe-datastores.objects:create`, `universe-datastores.objects:update`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universe_id` | path | `string` | Yes | The universe ID. |
| `data_store_id` | path | `string` | Yes | The data-store ID. |
| `entry_id` | path | `string` | Yes | The entry ID. |

**Request Body:** `application/json` — Type: `IncrementDataStoreEntryRequest`

See [IncrementDataStoreEntryRequest](#incrementdatastoreentryrequest) in Models.

**Request example:**
```json
{
  "amount": 0,
  "users": [
    "string"
  ],
  "attributes": "..."
}
```

**Responses:**

- `200`: OK → `DataStoreEntry`

**Response fields** (`DataStoreEntry`)

See [DataStoreEntry](#datastoreentry) in Models.

**Response example:**
```json
{
  "path": "string",
  "createTime": "2024-01-01T00:00:00Z",
  "revisionId": "string",
  "revisionCreateTime": "2024-01-01T00:00:00Z",
  "state": "ACTIVE",
  "etag": "string",
  "value": "...",
  "id": "string",
  "users": [
    "string"
  ],
  "attributes": "..."
}
```

**Rate Limits:** perApiKeyOwner: 1000000/minute
**Rate Limit Note:** Data stores requests are subject to additional throttling limits described in the [Open Cloud guide for data stores](https://create.roblox.com/docs/cloud/guides/data-stores/throttling).

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud/v2/universes/{UNIVERSE_ID}/data-stores/{DATA_STORE_ID}/entries/{ENTRY_ID}:increment" \
  -H "Content-Type: application/json" \
  -d '{
  "amount": 0,
  "users": [
    "string"
  ],
  "attributes": "..."
}'
```

### GET /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/entries/{entry_id}:listRevisions

List Data Store Entry Revisions

List revisions of the data store entry.

This method returns partial data store entries.

In particular, only the `path`, `id`, `createTime`, `revisionCreateTime`,
`revisionId`, `etag`, and `state` fields are populated. Both the `path` and
`id` fields will have an `@<version>` suffix.

In order to get the full entry at a revision, you can use the provided
`path` field with the `GetDataStoreEntry` method, i.e. `GET
/cloud/v2/universes/1234/data-stores/5678/entries/my-entry@<version>`.

**Auth:** API Key (`x-api-key` header)

**Scopes:** `universe-datastores.versions:list`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universe_id` | path | `string` | Yes | The universe ID. |
| `data_store_id` | path | `string` | Yes | The data-store ID. |
| `entry_id` | path | `string` | Yes | The entry ID. |
| `maxPageSize` | query | `integer` | No | The maximum number of revisions to return per page.  The service might return fewer than the maximum number of revisions. If unspecified, at most 10 revisions are returned. The maximum value is 100 values and higher values are set to 100. |
| `pageToken` | query | `string` | No | A page token, received from a previous call, to retrieve a subsequent page.  When paginating, all other parameters provided to the subsequent call must match the call that provided the page token. |
| `filter` | query | `string` | No | Supports the following subset of CEL:  * Only the `&&`, `<=`, and `>=` operators are supported. * Only the `revision_create_time` field is supported.  For example:    `"revision_create_time >= 2000-01-01T00:00:00Z && revision_create_time <=   2001-01-01T00:00:00Z"` |

**Responses:**

- `200`: OK → `ListDataStoreEntryRevisionsResponse`

**Response fields** (`ListDataStoreEntryRevisionsResponse`)

See [ListDataStoreEntryRevisionsResponse](#listdatastoreentryrevisionsresponse) in Models.

**Response example:**
```json
{
  "dataStoreEntries": [
    {
      "path": "string",
      "createTime": "2024-01-01T00:00:00Z",
      "revisionId": "string",
      "revisionCreateTime": "2024-01-01T00:00:00Z",
      "state": "ACTIVE",
      "etag": "string",
      "value": "...",
      "id": "string",
      "users": "...",
      "attributes": "..."
    }
  ],
  "nextPageToken": "string"
}
```

**Rate Limits:** perApiKeyOwner: 1000000/minute
**Rate Limit Note:** Data stores requests are subject to additional throttling limits described in the [Open Cloud guide for data stores](https://create.roblox.com/docs/cloud/guides/data-stores/throttling).

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud/v2/universes/{UNIVERSE_ID}/data-stores/{DATA_STORE_ID}/entries/{ENTRY_ID}:listRevisions"
```

### GET /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/scopes/{scope_id}/entries

List Data Store Entries

Returns a list of entries from a data store.

Only the `path` and `id` fields are populated; use `GetDataStoreEntry`
to retrieve other fields.

Specify the wildcard scope (`-`) to list entries from all scopes.

**Auth:** API Key (`x-api-key` header)

**Scopes:** `universe-datastores.objects:list`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universe_id` | path | `string` | Yes | The universe ID. |
| `data_store_id` | path | `string` | Yes | The data-store ID. |
| `scope_id` | path | `string` | Yes | The scope ID. |
| `maxPageSize` | query | `integer` | No | The maximum number of data store entries to return. The service might return fewer than this value. If unspecified, at most 10 data store entries are returned. The maximum value is 256 and higher values are set to 256. |
| `pageToken` | query | `string` | No | A page token, received from a previous call, to retrieve a subsequent page.  When paginating, all other parameters provided to the subsequent call must match the call that provided the page token. |
| `filter` | query | `string` | No | This field may be set in order to filter the resources returned.  The `filter` field supports a very small subset of CEL:  * Only the `id` field is supported. * Only the `startsWith` function is available; no other operators nor   built-ins are supported.  Example filter: `id.startsWith("foo")` |
| `showDeleted` | query | `boolean` | No | If true, resources marked for pending deletion will be included in the results. |

**Responses:**

- `200`: OK → `ListDataStoreEntriesResponse`

**Response fields** (`ListDataStoreEntriesResponse`)

See [ListDataStoreEntriesResponse](#listdatastoreentriesresponse) in Models.

**Response example:**
```json
{
  "dataStoreEntries": [
    {
      "path": "string",
      "createTime": "2024-01-01T00:00:00Z",
      "revisionId": "string",
      "revisionCreateTime": "2024-01-01T00:00:00Z",
      "state": "ACTIVE",
      "etag": "string",
      "value": "...",
      "id": "string",
      "users": "...",
      "attributes": "..."
    }
  ],
  "nextPageToken": "string"
}
```

**Rate Limits:** perApiKeyOwner: 1000000/minute
**Rate Limit Note:** Data stores requests are subject to additional throttling limits described in the [Open Cloud guide for data stores](https://create.roblox.com/docs/cloud/guides/data-stores/throttling).

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud/v2/universes/{UNIVERSE_ID}/data-stores/{DATA_STORE_ID}/scopes/{SCOPE_ID}/entries"
```

### POST /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/scopes/{scope_id}/entries

Create Data Store Entry

Creates an entry with the provided ID and value.

Returns a 400 Bad Request if the entry exists.

**Auth:** API Key (`x-api-key` header)

**Scopes:** `universe-datastores.objects:create`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universe_id` | path | `string` | Yes | The universe ID. |
| `data_store_id` | path | `string` | Yes | The data-store ID. |
| `scope_id` | path | `string` | Yes | The scope ID. |
| `id` | query | `string` | No | The ID to use for the data store entry, which will become the final component of the data store entry's resource path.  This value should be a 1-50 character string. We strongly recommend using only lowercase letters, numeric digits, and hyphens. |

**Request Body:** `application/json` — Type: `DataStoreEntry`

See [DataStoreEntry](#datastoreentry) in Models.

**Request example:**
```json
{
  "path": "string",
  "etag": "string",
  "value": "...",
  "users": [
    "string"
  ],
  "attributes": "..."
}
```

**Responses:**

- `200`: OK → `DataStoreEntry`

**Response fields** (`DataStoreEntry`)

See [DataStoreEntry](#datastoreentry) in Models.

**Response example:**
```json
{
  "path": "string",
  "createTime": "2024-01-01T00:00:00Z",
  "revisionId": "string",
  "revisionCreateTime": "2024-01-01T00:00:00Z",
  "state": "ACTIVE",
  "etag": "string",
  "value": "...",
  "id": "string",
  "users": [
    "string"
  ],
  "attributes": "..."
}
```

**Rate Limits:** perApiKeyOwner: 1000000/minute
**Rate Limit Note:** Data stores requests are subject to additional throttling limits described in the [Open Cloud guide for data stores](https://create.roblox.com/docs/cloud/guides/data-stores/throttling).

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud/v2/universes/{UNIVERSE_ID}/data-stores/{DATA_STORE_ID}/scopes/{SCOPE_ID}/entries" \
  -H "Content-Type: application/json" \
  -d '{
  "path": "string",
  "etag": "string",
  "value": "...",
  "users": [
    "string"
  ],
  "attributes": "..."
}'
```

### GET /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/scopes/{scope_id}/entries/{entry_id}

Get Data Store Entry

Gets the specified entry.

To get the entry at a specific revision, add `@<revisionId>` to the end of
the path.

For example, to get `my-entry` at the revision ID
`08DC3D3F43F9FCC1.0000000001.08DC3D3F43F9FCC1.01`, use the path
`/cloud/v2/universes/1234/data-stores/5678/entries/my-entry@08DC3D3F43F9FCC1.0000000001.08DC3D3F43F9FCC1.01`.

If your entry ID contains one or more `@` characters, and you want to get
the latest version rather than at any specific revision, append the special
revision ID `@latest` to the end of the path. Otherwise, the segment of the
entry ID after the last `@` will be interpreted as a revision ID.

For example, to get the latest revision of `my-entry`, use the path
`/cloud/v2/universes/1234/data-stores/5678/entries/my@entry@latest`.

To get the entry that was current at a specific time, add
`@latest:<timestamp>` to the end of the path, where `<timestamp>` is
RFC-3339 formatted. The given timestamp must be after
the Unix epoch (1/1/1970) and not more than ten minutes in the future.

For example, to get the revision of `my-entry` that was current on
12/2/2024 at 06:00 UTC, use the path
`/cloud/v2/universes/1234/data-stores/5678/entries/my-entry@latest:2024-12-02T06:00:00Z`.

**Auth:** API Key (`x-api-key` header)

**Scopes:** `universe-datastores.objects:read`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universe_id` | path | `string` | Yes | The universe ID. |
| `data_store_id` | path | `string` | Yes | The data-store ID. |
| `scope_id` | path | `string` | Yes | The scope ID. |
| `entry_id` | path | `string` | Yes | The entry ID. |

**Responses:**

- `200`: OK → `DataStoreEntry`

**Response fields** (`DataStoreEntry`)

See [DataStoreEntry](#datastoreentry) in Models.

**Response example:**
```json
{
  "path": "string",
  "createTime": "2024-01-01T00:00:00Z",
  "revisionId": "string",
  "revisionCreateTime": "2024-01-01T00:00:00Z",
  "state": "ACTIVE",
  "etag": "string",
  "value": "...",
  "id": "string",
  "users": [
    "string"
  ],
  "attributes": "..."
}
```

**Rate Limits:** perApiKeyOwner: 1000000/minute
**Rate Limit Note:** Data stores requests are subject to additional throttling limits described in the [Open Cloud guide for data stores](https://create.roblox.com/docs/cloud/guides/data-stores/throttling).

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud/v2/universes/{UNIVERSE_ID}/data-stores/{DATA_STORE_ID}/scopes/{SCOPE_ID}/entries/{ENTRY_ID}"
```

### PATCH /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/scopes/{scope_id}/entries/{entry_id}

Update Data Store Entry

Updates the value, attributes, and users of an entry.

Updating specific revisions of the entry is **unsupported**. If you specify
a revision ID in the path and `allow_missing` is `true`, the update request
will instead create a new entry with the `@<revisionId>` suffix as part of
the key.

Partial update is **unsupported**. If attributes or users are not
provided when updating the value, they will be cleared. Value must always
be provided when updating an entry.

**Auth:** API Key (`x-api-key` header)

**Scopes:** `universe-datastores.objects:update`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universe_id` | path | `string` | Yes | The universe ID. |
| `data_store_id` | path | `string` | Yes | The data-store ID. |
| `scope_id` | path | `string` | Yes | The scope ID. |
| `entry_id` | path | `string` | Yes | The entry ID. |
| `allowMissing` | query | `boolean` | No | If set to true, and the data store entry is not found, a data store entry is created. |

**Request Body:** `application/json` — Type: `DataStoreEntry`

See [DataStoreEntry](#datastoreentry) in Models.

**Request example:**
```json
{
  "path": "string",
  "etag": "string",
  "value": "...",
  "users": [
    "string"
  ],
  "attributes": "..."
}
```

**Responses:**

- `200`: OK → `DataStoreEntry`

**Response fields** (`DataStoreEntry`)

See [DataStoreEntry](#datastoreentry) in Models.

**Response example:**
```json
{
  "path": "string",
  "createTime": "2024-01-01T00:00:00Z",
  "revisionId": "string",
  "revisionCreateTime": "2024-01-01T00:00:00Z",
  "state": "ACTIVE",
  "etag": "string",
  "value": "...",
  "id": "string",
  "users": [
    "string"
  ],
  "attributes": "..."
}
```

**Rate Limits:** perApiKeyOwner: 1000000/minute
**Rate Limit Note:** Data stores requests are subject to additional throttling limits described in the [Open Cloud guide for data stores](https://create.roblox.com/docs/cloud/guides/data-stores/throttling).

**Example:**
```bash
curl -X PATCH -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud/v2/universes/{UNIVERSE_ID}/data-stores/{DATA_STORE_ID}/scopes/{SCOPE_ID}/entries/{ENTRY_ID}" \
  -H "Content-Type: application/json" \
  -d '{
  "path": "string",
  "etag": "string",
  "value": "...",
  "users": [
    "string"
  ],
  "attributes": "..."
}'
```

### DELETE /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/scopes/{scope_id}/entries/{entry_id}

Delete Data Store Entry

Marks the specified entry for deletion.

Entries are not be deleted immediately; instead, the `state` field will
be set to `DELETED`. Permanent deletion occurs after 30 days.

On success, returns 200 OK. If the entry doesn't exist, returns
404 Not Found.

**Auth:** API Key (`x-api-key` header)

**Scopes:** `universe-datastores.objects:delete`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universe_id` | path | `string` | Yes | The universe ID. |
| `data_store_id` | path | `string` | Yes | The data-store ID. |
| `scope_id` | path | `string` | Yes | The scope ID. |
| `entry_id` | path | `string` | Yes | The entry ID. |

**Responses:**

- `200`: OK

**Rate Limits:** perApiKeyOwner: 1000000/minute
**Rate Limit Note:** Data stores requests are subject to additional throttling limits described in the [Open Cloud guide for data stores](https://create.roblox.com/docs/cloud/guides/data-stores/throttling).

**Example:**
```bash
curl -X DELETE -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud/v2/universes/{UNIVERSE_ID}/data-stores/{DATA_STORE_ID}/scopes/{SCOPE_ID}/entries/{ENTRY_ID}"
```

### POST /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/scopes/{scope_id}/entries/{entry_id}:increment

Increment Data Store Entry

Increments the value of the specified entry. Both the existing value and
the increment amount must be integers.

If the entry doesn't exist, creates an entry with the specified value.

Incrementing specific revisions of the entry is **unsupported**. If you
specify a revision ID in the path, the increment request will create a new
entry with the `@<revisionId>` suffix as part of the key.

Known issue: the value may be incremented past the valid range of  values.
When this happens, the returned value will be clamped to the valid range,
but the backend may persist the original value. This behavior is maintained
for backwards compatibility reasons, but may change in a future version of
this API.

**Auth:** API Key (`x-api-key` header)

**Scopes:** `universe-datastores.objects:create`, `universe-datastores.objects:update`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universe_id` | path | `string` | Yes | The universe ID. |
| `data_store_id` | path | `string` | Yes | The data-store ID. |
| `scope_id` | path | `string` | Yes | The scope ID. |
| `entry_id` | path | `string` | Yes | The entry ID. |

**Request Body:** `application/json` — Type: `IncrementDataStoreEntryRequest`

See [IncrementDataStoreEntryRequest](#incrementdatastoreentryrequest) in Models.

**Request example:**
```json
{
  "amount": 0,
  "users": [
    "string"
  ],
  "attributes": "..."
}
```

**Responses:**

- `200`: OK → `DataStoreEntry`

**Response fields** (`DataStoreEntry`)

See [DataStoreEntry](#datastoreentry) in Models.

**Response example:**
```json
{
  "path": "string",
  "createTime": "2024-01-01T00:00:00Z",
  "revisionId": "string",
  "revisionCreateTime": "2024-01-01T00:00:00Z",
  "state": "ACTIVE",
  "etag": "string",
  "value": "...",
  "id": "string",
  "users": [
    "string"
  ],
  "attributes": "..."
}
```

**Rate Limits:** perApiKeyOwner: 1000000/minute
**Rate Limit Note:** Data stores requests are subject to additional throttling limits described in the [Open Cloud guide for data stores](https://create.roblox.com/docs/cloud/guides/data-stores/throttling).

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud/v2/universes/{UNIVERSE_ID}/data-stores/{DATA_STORE_ID}/scopes/{SCOPE_ID}/entries/{ENTRY_ID}:increment" \
  -H "Content-Type: application/json" \
  -d '{
  "amount": 0,
  "users": [
    "string"
  ],
  "attributes": "..."
}'
```

### GET /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/scopes/{scope_id}/entries/{entry_id}:listRevisions

List Data Store Entry Revisions

List revisions of the data store entry.

This method returns partial data store entries.

In particular, only the `path`, `id`, `createTime`, `revisionCreateTime`,
`revisionId`, `etag`, and `state` fields are populated. Both the `path` and
`id` fields will have an `@<version>` suffix.

In order to get the full entry at a revision, you can use the provided
`path` field with the `GetDataStoreEntry` method, i.e. `GET
/cloud/v2/universes/1234/data-stores/5678/entries/my-entry@<version>`.

**Auth:** API Key (`x-api-key` header)

**Scopes:** `universe-datastores.versions:list`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universe_id` | path | `string` | Yes | The universe ID. |
| `data_store_id` | path | `string` | Yes | The data-store ID. |
| `scope_id` | path | `string` | Yes | The scope ID. |
| `entry_id` | path | `string` | Yes | The entry ID. |
| `maxPageSize` | query | `integer` | No | The maximum number of revisions to return per page.  The service might return fewer than the maximum number of revisions. If unspecified, at most 10 revisions are returned. The maximum value is 100 values and higher values are set to 100. |
| `pageToken` | query | `string` | No | A page token, received from a previous call, to retrieve a subsequent page.  When paginating, all other parameters provided to the subsequent call must match the call that provided the page token. |
| `filter` | query | `string` | No | Supports the following subset of CEL:  * Only the `&&`, `<=`, and `>=` operators are supported. * Only the `revision_create_time` field is supported.  For example:    `"revision_create_time >= 2000-01-01T00:00:00Z && revision_create_time <=   2001-01-01T00:00:00Z"` |

**Responses:**

- `200`: OK → `ListDataStoreEntryRevisionsResponse`

**Response fields** (`ListDataStoreEntryRevisionsResponse`)

See [ListDataStoreEntryRevisionsResponse](#listdatastoreentryrevisionsresponse) in Models.

**Response example:**
```json
{
  "dataStoreEntries": [
    {
      "path": "string",
      "createTime": "2024-01-01T00:00:00Z",
      "revisionId": "string",
      "revisionCreateTime": "2024-01-01T00:00:00Z",
      "state": "ACTIVE",
      "etag": "string",
      "value": "...",
      "id": "string",
      "users": "...",
      "attributes": "..."
    }
  ],
  "nextPageToken": "string"
}
```

**Rate Limits:** perApiKeyOwner: 1000000/minute
**Rate Limit Note:** Data stores requests are subject to additional throttling limits described in the [Open Cloud guide for data stores](https://create.roblox.com/docs/cloud/guides/data-stores/throttling).

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud/v2/universes/{UNIVERSE_ID}/data-stores/{DATA_STORE_ID}/scopes/{SCOPE_ID}/entries/{ENTRY_ID}:listRevisions"
```

### POST /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}:undelete

Undelete Data Store

Restore the data store

**Auth:** API Key (`x-api-key` header)

**Scopes:** `universe-datastores.control:delete`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universe_id` | path | `string` | Yes | The universe ID. |
| `data_store_id` | path | `string` | Yes | The data-store ID. |

**Request Body:** `application/json` — Type: `UndeleteDataStoreRequest`

See [UndeleteDataStoreRequest](#undeletedatastorerequest) in Models.

**Request example:**
```json
{}
```

**Responses:**

- `200`: OK → `DataStore`

**Response fields** (`DataStore`)

See [DataStore](#datastore) in Models.

**Response example:**
```json
{
  "path": "string",
  "createTime": "2024-01-01T00:00:00Z",
  "expireTime": "2024-01-01T00:00:00Z",
  "state": "ACTIVE",
  "id": "string"
}
```

**Rate Limits:** perApiKeyOwner: 1000000/minute
**Rate Limit Note:** Data stores requests are subject to additional throttling limits described in the [Open Cloud guide for data stores](https://create.roblox.com/docs/cloud/guides/data-stores/throttling).

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud/v2/universes/{UNIVERSE_ID}/data-stores/{DATA_STORE_ID}:undelete" \
  -H "Content-Type: application/json" \
  -d '{}'
```

### POST /cloud/v2/universes/{universe_id}/data-stores:snapshot

Snapshot Data Stores

Takes a new snapshot of the data stores in an experience.

After a snapshot, the next write to every key in the experience will
create a versioned backup of the previous data, regardless of the time of
the last write.

In effect, all data current at the time of the snapshot is guaranteed to be
available as a versioned backup for at least 30 days.

Snapshots can be taken once per UTC day, per experience. If the latest
snapshot was taken within the same UTC day, this operation is a no-op and
the time of the latest snapshot will be returned.

For more information on using snapshots, see the [Data
stores](https://create.roblox.com/docs/cloud-services/data-stores#snapshots)
Engine guide.

**Auth:** API Key (`x-api-key` header)

**Scopes:** `universe-datastores.control:snapshot`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universe_id` | path | `string` | Yes | The universe ID. |

**Request Body:** `application/json` — Type: `SnapshotDataStoresRequest`

See [SnapshotDataStoresRequest](#snapshotdatastoresrequest) in Models.

**Request example:**
```json
{}
```

**Responses:**

- `200`: OK → `SnapshotDataStoresResponse`

**Response fields** (`SnapshotDataStoresResponse`)

See [SnapshotDataStoresResponse](#snapshotdatastoresresponse) in Models.

**Response example:**
```json
{
  "newSnapshotTaken": false,
  "latestSnapshotTime": "2024-01-01T00:00:00Z"
}
```

**Rate Limits:** perApiKeyOwner: 60/minute, perIp: 120/minute
**Rate Limit Note:** Data stores requests are subject to additional throttling limits described in the [Open Cloud guide for data stores](https://create.roblox.com/docs/cloud/guides/data-stores/throttling).

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud/v2/universes/{UNIVERSE_ID}/data-stores:snapshot" \
  -H "Content-Type: application/json" \
  -d '{}'
```

### GET /cloud/v2/universes/{universe_id}/memory-store/operations/{operation_id}

Get Memory Store Flush Operation

Retrieves the status of the operation to [flush the memory stores of a universe](https://create.roblox.com/docs/cloud/reference/features/storage#Cloud_FlushMemoryStore).

**Auth:** API Key (`x-api-key` header)

**Scopes:** `memory-store:get`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universe_id` | path | `integer` | Yes | The universe ID. |
| `operation_id` | path | `string` | Yes | The operation ID. |
| `scope` | query | `LIVE \| TEST` | No | The scope of the memory store flush operation.              Possible values:                \| Value \| Description \|   \| --- \| --- \|   \| LIVE \|  Flush the live memory store scope. This is the default. \|   \| TEST \| Flush the test memory store scope. \| Valid values: `LIVE`, `TEST` |

**Responses:**

- `200`: OK → `MemoryStoreFlushOperation`

**Response fields** (`MemoryStoreFlushOperation`)

See [MemoryStoreFlushOperation](#memorystoreflushoperation) in Models.

**Response example:**
```json
{
  "path": "string",
  "done": false
}
```

**Rate Limits:** perApiKeyOwner: 1000000/minute, perIp: 1000/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud/v2/universes/{UNIVERSE_ID}/memory-store/operations/{OPERATION_ID}"
```

### POST /cloud/v2/universes/{universe_id}/memory-store/queues/{queue_id}/items

Create Memory Store Queue Item

Creates a new queue item.
            
`ttl` is optional. If omitted, the item expires after 45 days (3888000 seconds).
If set, it must be a number ending in `s`, greater than 0 and at most `3888000s`.
The response reports expiration as `expireTime`, not `ttl`.
            
If a numerical `priority` is set, the item will be inserted into the queue
based on the priority value. The higher the value, the closer to the front
of the queue the item will be. If priority values are the same then the
item will be inserted after existing values with the same priority.

**Auth:** API Key (`x-api-key` header)

**Scopes:** `memory-store.queue:add`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universe_id` | path | `integer` | Yes | The universe ID. |
| `queue_id` | path | `string` | Yes | The queue ID. |

**Request Body:** `application/json` — Type: `CreateMemoryStoreQueueItemRequest`

See [CreateMemoryStoreQueueItemRequest](#creatememorystorequeueitemrequest) in Models.

**Request example:**
```json
{
  "data": "...",
  "ttl": "string",
  "priority": 0
}
```

**Responses:**

- `200`: OK → `MemoryStoreQueueItem`

**Response fields** (`MemoryStoreQueueItem`)

See [MemoryStoreQueueItem](#memorystorequeueitem) in Models.

**Response example:**
```json
{
  "path": "string",
  "data": "...",
  "priority": 0,
  "expireTime": "2024-01-01T00:00:00Z",
  "ttl": "string"
}
```

**Rate Limits:** perApiKeyOwner: 1000000/minute, perIp: 1000/minute

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud/v2/universes/{UNIVERSE_ID}/memory-store/queues/{QUEUE_ID}/items" \
  -H "Content-Type: application/json" \
  -d '{
  "data": "...",
  "ttl": "string",
  "priority": 0
}'
```

### POST /cloud/v2/universes/{universe_id}/memory-store/queues/{queue_id}/items:discard

Discard Memory Store Queue Items

Discards read items from the front of the queue.
            
Takes a `readId` from a previous `Read` operation.

**Auth:** API Key (`x-api-key` header)

**Scopes:** `memory-store.queue:discard`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universe_id` | path | `integer` | Yes | The universe ID. |
| `queue_id` | path | `string` | Yes | The queue ID. |

**Request Body:** `application/json` — Type: `DiscardMemoryStoreQueueItemsRequest`

See [DiscardMemoryStoreQueueItemsRequest](#discardmemorystorequeueitemsrequest) in Models.

**Request example:**
```json
{
  "readId": "string"
}
```

**Responses:**

- `200`: OK

**Rate Limits:** perApiKeyOwner: 1000000/minute, perIp: 1000/minute

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud/v2/universes/{UNIVERSE_ID}/memory-store/queues/{QUEUE_ID}/items:discard" \
  -H "Content-Type: application/json" \
  -d '{
  "readId": "string"
}'
```

### GET /cloud/v2/universes/{universe_id}/memory-store/queues/{queue_id}/items:read

Read Memory Store Queue Items

Returns the specified number of items at the front of the queue.

**Auth:** API Key (`x-api-key` header)

**Scopes:** `memory-store.queue:dequeue`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universe_id` | path | `integer` | Yes | The universe ID. |
| `queue_id` | path | `string` | Yes | The queue ID. |
| `count` | query | `integer` | No | The number of items to read from the queue If unspecified, 1 item will be returned. The maximum value is 100; values above 100 are rejected. |
| `allOrNothing` | query | `boolean` | No | If `allOrNothing` is true and fewer than `count` items are available, the request returns a 404.              If `allOrNothing` is false, the request returns up to `count` items. The request returns a 404 when no items are available. |
| `invisibilityWindow` | query | `string` | No | Invisibility window for items read, in seconds.              Items read are invisible in subsequent reads during the invisibility window duration.              It must be a non-negative whole number of seconds ending with `s`, such as `0s` or `30s`.              Defaults to `30s`. |

**Responses:**

- `200`: OK → `ReadMemoryStoreQueueItemsResponse`

**Response fields** (`ReadMemoryStoreQueueItemsResponse`)

See [ReadMemoryStoreQueueItemsResponse](#readmemorystorequeueitemsresponse) in Models.

**Response example:**
```json
{
  "queueItems": [
    {
      "path": "string",
      "data": "...",
      "priority": 0,
      "expireTime": "2024-01-01T00:00:00Z",
      "ttl": "string"
    }
  ],
  "id": "string"
}
```

**Rate Limits:** perApiKeyOwner: 1000000/minute, perIp: 1000/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud/v2/universes/{UNIVERSE_ID}/memory-store/queues/{QUEUE_ID}/items:read"
```

### GET /cloud/v2/universes/{universe_id}/memory-store/sorted-maps/{sorted_map_id}/items

List Memory Store Sorted Map Items

Gets and returns items in the map with a given order and filter.

**Auth:** API Key (`x-api-key` header)

**Scopes:** `memory-store.sorted-map:read`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universe_id` | path | `integer` | Yes | The universe ID. |
| `sorted_map_id` | path | `string` | Yes | The sorted-map ID. |
| `maxPageSize` | query | `integer` | No | The maximum number of memory store sorted map items to return. The service might return fewer than this value. If unspecified, at most 1 memory store sorted map items are returned. The maximum value is 200 and higher values are set to 200. |
| `pageToken` | query | `string` | No | A page token, received from a previous call, to retrieve a subsequent page.              When paginating, `orderBy` and `filter` must match the call that provided the page token. `maxPageSize` may change. |
| `orderBy` | query | `string` | No | If specified, results are ordered in the specified direction.              Values must be either `asc` (the default) or `desc`.              Example: "desc" |
| `filter` | query | `string` | No | This field may be set in order to filter the resources returned.              Filtering conforms to Common Expression Language (CEL). Only the `id` and `sortKey` fields are supported. In terms of operators, only `<`, `>` and `&&` are allowed.              Example: `id > "key-001" && id < "key-100"` |

**Responses:**

- `200`: OK → `ListMemoryStoreSortedMapItemsResponse`

**Response fields** (`ListMemoryStoreSortedMapItemsResponse`)

See [ListMemoryStoreSortedMapItemsResponse](#listmemorystoresortedmapitemsresponse) in Models.

**Response example:**
```json
{
  "items": [
    {
      "path": "string",
      "value": "...",
      "etag": "string",
      "expireTime": "2024-01-01T00:00:00Z",
      "ttl": "string",
      "id": "string",
      "stringSortKey": "string",
      "numericSortKey": 0
    }
  ],
  "nextPageToken": "string"
}
```

**Rate Limits:** perApiKeyOwner: 1000000/minute, perIp: 1000/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud/v2/universes/{UNIVERSE_ID}/memory-store/sorted-maps/{SORTED_MAP_ID}/items"
```

### POST /cloud/v2/universes/{universe_id}/memory-store/sorted-maps/{sorted_map_id}/items

Create Memory Store Sorted Map Item

Creates the specified map item if it doesn't exist.

**Auth:** API Key (`x-api-key` header)

**Scopes:** `memory-store.sorted-map:write`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universe_id` | path | `integer` | Yes | The universe ID. |
| `sorted_map_id` | path | `string` | Yes | The sorted-map ID. |
| `id` | query | `string` | Yes | The ID to use for the memory store sorted map item, which will become the final component of the memory store sorted map item's resource path.              This value should be a 1-128 character string that supports alphanumeric and special characters. This id is case sensitive. The id must be url encoded if it contains any url breaking special characters. |

**Request Body:** `application/json` — Type: `MemoryStoreSortedMapItem`

See [MemoryStoreSortedMapItem](#memorystoresortedmapitem) in Models.

**Request example:**
```json
{
  "path": "string",
  "value": "...",
  "etag": "string",
  "ttl": "string",
  "id": "string",
  "stringSortKey": "string",
  "numericSortKey": 0
}
```

**Responses:**

- `200`: OK → `MemoryStoreSortedMapItem`

**Response fields** (`MemoryStoreSortedMapItem`)

See [MemoryStoreSortedMapItem](#memorystoresortedmapitem) in Models.

**Response example:**
```json
{
  "path": "string",
  "value": "...",
  "etag": "string",
  "expireTime": "2024-01-01T00:00:00Z",
  "ttl": "string",
  "id": "string",
  "stringSortKey": "string",
  "numericSortKey": 0
}
```

**Rate Limits:** perApiKeyOwner: 1000000/minute, perIp: 1000/minute

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud/v2/universes/{UNIVERSE_ID}/memory-store/sorted-maps/{SORTED_MAP_ID}/items?id={VALUE}" \
  -H "Content-Type: application/json" \
  -d '{
  "path": "string",
  "value": "...",
  "etag": "string",
  "ttl": "string",
  "id": "string",
  "stringSortKey": "string",
  "numericSortKey": 0
}'
```

### GET /cloud/v2/universes/{universe_id}/memory-store/sorted-maps/{sorted_map_id}/items/{item_id}

Get Memory Store Sorted Map Item

Gets and returns the value of the given key in the map.

**Auth:** API Key (`x-api-key` header)

**Scopes:** `memory-store.sorted-map:read`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universe_id` | path | `integer` | Yes | The universe ID. |
| `sorted_map_id` | path | `string` | Yes | The sorted-map ID. |
| `item_id` | path | `string` | Yes | The item ID. |

**Responses:**

- `200`: OK → `MemoryStoreSortedMapItem`

**Response fields** (`MemoryStoreSortedMapItem`)

See [MemoryStoreSortedMapItem](#memorystoresortedmapitem) in Models.

**Response example:**
```json
{
  "path": "string",
  "value": "...",
  "etag": "string",
  "expireTime": "2024-01-01T00:00:00Z",
  "ttl": "string",
  "id": "string",
  "stringSortKey": "string",
  "numericSortKey": 0
}
```

**Rate Limits:** perApiKeyOwner: 1000000/minute, perIp: 1000/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud/v2/universes/{UNIVERSE_ID}/memory-store/sorted-maps/{SORTED_MAP_ID}/items/{ITEM_ID}"
```

### PATCH /cloud/v2/universes/{universe_id}/memory-store/sorted-maps/{sorted_map_id}/items/{item_id}

Update Memory Store Sorted Map Item

Updates the specified map item. A provided sort key replaces the stored sort key.
Omitting both `stringSortKey` and `numericSortKey` clears the stored sort key.
Sending both is invalid.

**Auth:** API Key (`x-api-key` header)

**Scopes:** `memory-store.sorted-map:write`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universe_id` | path | `integer` | Yes | The universe ID. |
| `sorted_map_id` | path | `string` | Yes | The sorted-map ID. |
| `item_id` | path | `string` | Yes | The item ID. |
| `allowMissing` | query | `boolean` | No | If set to true, and the memory store sorted map item is not found, a memory store sorted map item is created. |

**Request Body:** `application/json` — Type: `MemoryStoreSortedMapItem`

See [MemoryStoreSortedMapItem](#memorystoresortedmapitem) in Models.

**Request example:**
```json
{
  "path": "string",
  "value": "...",
  "etag": "string",
  "ttl": "string",
  "id": "string",
  "stringSortKey": "string",
  "numericSortKey": 0
}
```

**Responses:**

- `200`: OK → `MemoryStoreSortedMapItem`

**Response fields** (`MemoryStoreSortedMapItem`)

See [MemoryStoreSortedMapItem](#memorystoresortedmapitem) in Models.

**Response example:**
```json
{
  "path": "string",
  "value": "...",
  "etag": "string",
  "expireTime": "2024-01-01T00:00:00Z",
  "ttl": "string",
  "id": "string",
  "stringSortKey": "string",
  "numericSortKey": 0
}
```

**Rate Limits:** perApiKeyOwner: 1000000/minute, perIp: 1000/minute

**Example:**
```bash
curl -X PATCH -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud/v2/universes/{UNIVERSE_ID}/memory-store/sorted-maps/{SORTED_MAP_ID}/items/{ITEM_ID}" \
  -H "Content-Type: application/json" \
  -d '{
  "path": "string",
  "value": "...",
  "etag": "string",
  "ttl": "string",
  "id": "string",
  "stringSortKey": "string",
  "numericSortKey": 0
}'
```

### DELETE /cloud/v2/universes/{universe_id}/memory-store/sorted-maps/{sorted_map_id}/items/{item_id}

Delete Memory Store Sorted Map Item

Deletes the specified item from the map.

**Auth:** API Key (`x-api-key` header)

**Scopes:** `memory-store.sorted-map:write`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universe_id` | path | `integer` | Yes | The universe ID. |
| `sorted_map_id` | path | `string` | Yes | The sorted-map ID. |
| `item_id` | path | `string` | Yes | The item ID. |

**Responses:**

- `200`: OK

**Rate Limits:** perApiKeyOwner: 1000000/minute, perIp: 1000/minute

**Example:**
```bash
curl -X DELETE -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud/v2/universes/{UNIVERSE_ID}/memory-store/sorted-maps/{SORTED_MAP_ID}/items/{ITEM_ID}"
```

### POST /cloud/v2/universes/{universe_id}/memory-store:flush

Flush Memory Store

Asynchronously flush all data structures in the universe.
            
Unlike some other endpoints, the flush response `path` already
includes the `cloud/v2` prefix. Poll the operation at
`https://apis.roblox.com/{path}` without adding another prefix.

**Auth:** API Key (`x-api-key` header)

**Scopes:** `memory-store:flush`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universe_id` | path | `integer` | Yes | The universe ID. |
| `scope` | query | `LIVE \| TEST` | No | The scope of the memory store to flush.              Possible values:                \| Value \| Description \|   \| --- \| --- \|   \| LIVE \|  Flush the live memory store scope. This is the default. \|   \| TEST \| Flush the test memory store scope. \| Valid values: `LIVE`, `TEST` |

**Responses:**

- `200`: OK → `MemoryStoreFlushOperation`

**Response fields** (`MemoryStoreFlushOperation`)

See [MemoryStoreFlushOperation](#memorystoreflushoperation) in Models.

**Response example:**
```json
{
  "path": "string",
  "done": false
}
```

**Rate Limits:** perApiKeyOwner: 1000000/minute, perIp: 1000/minute

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud/v2/universes/{UNIVERSE_ID}/memory-store:flush"
```

### GET /cloud/v2/universes/{universe_id}/ordered-data-stores/{ordered_data_store_id}/scopes/{scope_id}/entries

List Ordered Data Store Entries

Returns a list of entries from an ordered data store.

**Auth:** API Key (`x-api-key` header)

**Scopes:** `universe.ordered-data-store.scope.entry:read`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universe_id` | path | `string` | Yes | The universe ID. |
| `ordered_data_store_id` | path | `string` | Yes | The ordered-data-store ID. |
| `scope_id` | path | `string` | Yes | The scope ID. |
| `maxPageSize` | query | `integer` | No | The maximum number of ordered data store entries to return. The service might return fewer than this value. If unspecified, at most 10 ordered data store entries are returned. The maximum value is 100 and higher values are set to 100. |
| `pageToken` | query | `string` | No | A page token, received from a previous call, to retrieve a subsequent page.  When paginating, all other parameters provided to the subsequent call must match the call that provided the page token. |
| `orderBy` | query | `string` | No | If specified, results are ordered according to the specified fields.  Values must be a comma-separated list of fields, with an optional, per-field " desc" suffix to sort by descending rather than ascending values. You can access subfields with a `.` operator.  Results may be ordered by the following fields: value.  Example: "value desc" |
| `filter` | query | `string` | No | This field may be set in order to filter the resources returned.  We support two comparison operators for this operation: `<=` and `>=`.These comparison operators act as a minValue and maxValue for the values returned. If filtering is needed for a value between a minValue and maxValue the user can use the logical operator `&&`. All tokens in the filter expression must be separated by a single space.  Example filters: `entry <= 10`; `entry >= 10 && entry <= 30` |

**Responses:**

- `200`: OK → `ListOrderedDataStoreEntriesResponse`

**Response fields** (`ListOrderedDataStoreEntriesResponse`)

See [ListOrderedDataStoreEntriesResponse](#listordereddatastoreentriesresponse) in Models.

**Response example:**
```json
{
  "orderedDataStoreEntries": [
    {
      "path": "string",
      "value": 0,
      "id": "string"
    }
  ],
  "nextPageToken": "string"
}
```

**Rate Limits:** perApiKeyOwner: 1000000/minute
**Rate Limit Note:** Ordered data stores requests are subject to additional throttling limits described in the [Open Cloud guide for data stores](https://create.roblox.com/docs/cloud/guides/data-stores/throttling).

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud/v2/universes/{UNIVERSE_ID}/ordered-data-stores/{ORDERED_DATA_STORE_ID}/scopes/{SCOPE_ID}/entries"
```

### POST /cloud/v2/universes/{universe_id}/ordered-data-stores/{ordered_data_store_id}/scopes/{scope_id}/entries

Create Ordered Data Store Entry

Creates an entry with the provided ID and value.

Returns a 400 Bad Request if the entry exists.

**Auth:** API Key (`x-api-key` header)

**Scopes:** `universe.ordered-data-store.scope.entry:write`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universe_id` | path | `string` | Yes | The universe ID. |
| `ordered_data_store_id` | path | `string` | Yes | The ordered-data-store ID. |
| `scope_id` | path | `string` | Yes | The scope ID. |
| `id` | query | `string` | No | The ID to use for the ordered data store entry, which will become the final component of the ordered data store entry's resource path.  This value should be A 1-63 character string. We strongly recommend using only lowercase letters, numeric digits, and hyphens. |

**Request Body:** `application/json` — Type: `OrderedDataStoreEntry`

See [OrderedDataStoreEntry](#ordereddatastoreentry) in Models.

**Request example:**
```json
{
  "path": "string",
  "value": 0
}
```

**Responses:**

- `200`: OK → `OrderedDataStoreEntry`

**Response fields** (`OrderedDataStoreEntry`)

See [OrderedDataStoreEntry](#ordereddatastoreentry) in Models.

**Response example:**
```json
{
  "path": "string",
  "value": 0,
  "id": "string"
}
```

**Rate Limits:** perApiKeyOwner: 1000000/minute
**Rate Limit Note:** Ordered data stores requests are subject to additional throttling limits described in the [Open Cloud guide for data stores](https://create.roblox.com/docs/cloud/guides/data-stores/throttling).

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud/v2/universes/{UNIVERSE_ID}/ordered-data-stores/{ORDERED_DATA_STORE_ID}/scopes/{SCOPE_ID}/entries" \
  -H "Content-Type: application/json" \
  -d '{
  "path": "string",
  "value": 0
}'
```

### GET /cloud/v2/universes/{universe_id}/ordered-data-stores/{ordered_data_store_id}/scopes/{scope_id}/entries/{entry_id}

Get Ordered Data Store Entry

Gets the specified entry.

**Auth:** API Key (`x-api-key` header)

**Scopes:** `universe.ordered-data-store.scope.entry:read`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universe_id` | path | `string` | Yes | The universe ID. |
| `ordered_data_store_id` | path | `string` | Yes | The ordered-data-store ID. |
| `scope_id` | path | `string` | Yes | The scope ID. |
| `entry_id` | path | `string` | Yes | The entry ID. |

**Responses:**

- `200`: OK → `OrderedDataStoreEntry`

**Response fields** (`OrderedDataStoreEntry`)

See [OrderedDataStoreEntry](#ordereddatastoreentry) in Models.

**Response example:**
```json
{
  "path": "string",
  "value": 0,
  "id": "string"
}
```

**Rate Limits:** perApiKeyOwner: 1000000/minute
**Rate Limit Note:** Ordered data stores requests are subject to additional throttling limits described in the [Open Cloud guide for data stores](https://create.roblox.com/docs/cloud/guides/data-stores/throttling).

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud/v2/universes/{UNIVERSE_ID}/ordered-data-stores/{ORDERED_DATA_STORE_ID}/scopes/{SCOPE_ID}/entries/{ENTRY_ID}"
```

### PATCH /cloud/v2/universes/{universe_id}/ordered-data-stores/{ordered_data_store_id}/scopes/{scope_id}/entries/{entry_id}

Update Ordered Data Store Entry

Updates the value of an entry.

**Auth:** API Key (`x-api-key` header)

**Scopes:** `universe.ordered-data-store.scope.entry:write`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universe_id` | path | `string` | Yes | The universe ID. |
| `ordered_data_store_id` | path | `string` | Yes | The ordered-data-store ID. |
| `scope_id` | path | `string` | Yes | The scope ID. |
| `entry_id` | path | `string` | Yes | The entry ID. |
| `allowMissing` | query | `boolean` | No | If set to true, and the ordered data store entry is not found, a ordered data store entry is created. |

**Request Body:** `application/json` — Type: `OrderedDataStoreEntry`

See [OrderedDataStoreEntry](#ordereddatastoreentry) in Models.

**Request example:**
```json
{
  "path": "string",
  "value": 0
}
```

**Responses:**

- `200`: OK → `OrderedDataStoreEntry`

**Response fields** (`OrderedDataStoreEntry`)

See [OrderedDataStoreEntry](#ordereddatastoreentry) in Models.

**Response example:**
```json
{
  "path": "string",
  "value": 0,
  "id": "string"
}
```

**Rate Limits:** perApiKeyOwner: 1000000/minute
**Rate Limit Note:** Ordered data stores requests are subject to additional throttling limits described in the [Open Cloud guide for data stores](https://create.roblox.com/docs/cloud/guides/data-stores/throttling).

**Example:**
```bash
curl -X PATCH -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud/v2/universes/{UNIVERSE_ID}/ordered-data-stores/{ORDERED_DATA_STORE_ID}/scopes/{SCOPE_ID}/entries/{ENTRY_ID}" \
  -H "Content-Type: application/json" \
  -d '{
  "path": "string",
  "value": 0
}'
```

### DELETE /cloud/v2/universes/{universe_id}/ordered-data-stores/{ordered_data_store_id}/scopes/{scope_id}/entries/{entry_id}

Delete Ordered Data Store Entry

Deletes the specified entry.

On success, returns 200 OK. If the entry doesn't exist, returns
404 Not Found.

**Auth:** API Key (`x-api-key` header)

**Scopes:** `universe.ordered-data-store.scope.entry:write`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universe_id` | path | `string` | Yes | The universe ID. |
| `ordered_data_store_id` | path | `string` | Yes | The ordered-data-store ID. |
| `scope_id` | path | `string` | Yes | The scope ID. |
| `entry_id` | path | `string` | Yes | The entry ID. |

**Responses:**

- `200`: OK

**Rate Limits:** perApiKeyOwner: 1000000/minute
**Rate Limit Note:** Ordered data stores requests are subject to additional throttling limits described in the [Open Cloud guide for data stores](https://create.roblox.com/docs/cloud/guides/data-stores/throttling).

**Example:**
```bash
curl -X DELETE -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud/v2/universes/{UNIVERSE_ID}/ordered-data-stores/{ORDERED_DATA_STORE_ID}/scopes/{SCOPE_ID}/entries/{ENTRY_ID}"
```

### POST /cloud/v2/universes/{universe_id}/ordered-data-stores/{ordered_data_store_id}/scopes/{scope_id}/entries/{entry_id}:increment

Increment Ordered Data Store Entry

Increments the value of the specified entry. Both the existing value and
the increment amount must be integers.

If the entry doesn't exist, creates an entry with the specified value.

Known issue: the value may be incremented past the valid range of  values.
When this happens, the returned value will be clamped to the valid range,
but the backend may persist the original value. This behavior is maintained
for backwards compatibility reasons, but may change in a future version of
this API.

**Auth:** API Key (`x-api-key` header)

**Scopes:** `universe.ordered-data-store.scope.entry:write`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universe_id` | path | `string` | Yes | The universe ID. |
| `ordered_data_store_id` | path | `string` | Yes | The ordered-data-store ID. |
| `scope_id` | path | `string` | Yes | The scope ID. |
| `entry_id` | path | `string` | Yes | The entry ID. |

**Request Body:** `application/json` — Type: `IncrementOrderedDataStoreEntryRequest`

See [IncrementOrderedDataStoreEntryRequest](#incrementordereddatastoreentryrequest) in Models.

**Request example:**
```json
{
  "amount": 0
}
```

**Responses:**

- `200`: OK → `OrderedDataStoreEntry`

**Response fields** (`OrderedDataStoreEntry`)

See [OrderedDataStoreEntry](#ordereddatastoreentry) in Models.

**Response example:**
```json
{
  "path": "string",
  "value": 0,
  "id": "string"
}
```

**Rate Limits:** perApiKeyOwner: 1000000/minute
**Rate Limit Note:** Ordered data stores requests are subject to additional throttling limits described in the [Open Cloud guide for data stores](https://create.roblox.com/docs/cloud/guides/data-stores/throttling).

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud/v2/universes/{UNIVERSE_ID}/ordered-data-stores/{ORDERED_DATA_STORE_ID}/scopes/{SCOPE_ID}/entries/{ENTRY_ID}:increment" \
  -H "Content-Type: application/json" \
  -d '{
  "amount": 0
}'
```

### GET /cloud/v2/universes/{universe}/memory-store/hash-maps/{hash-map}/items

List Keys

Lists the keys in the map with pagination. Each returned item has only `path` and `id`; use
Batch Get Memory Store Hash Map Items to fetch values.
            
A page can be empty while `nextPageToken` is still set, so keep paging until `nextPageToken` is
omitted. Listing isn't a point-in-time snapshot and can return the same key more than once, so
de-duplicate keys on the client.
            
Each page scans up to 5 partitions of the map and costs one request unit per partition scanned.
            
See the [Open Cloud hash maps guide](https://create.roblox.com/docs/cloud/guides/memory-stores/hash-map#read-an-entire-hash-map) for an example that reads every item.

**Auth:** API Key (`x-api-key` header)

**Scopes:** `memory-store.hash-map:read`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universe` | path | `integer` | Yes | The universe ID. |
| `hash-map` | path | `string` | Yes | The hash-map ID. |
| `maxPageSize` | query | `integer` | No | The approximate maximum number of keys to return. A page might contain fewer or slightly more keys than this value. If unspecified, at most 1 key is returned. The maximum value is 200 and higher values are set to 200. |
| `pageToken` | query | `string` | No | A page token, received from a previous call, to retrieve a subsequent page. |

**Responses:**

- `200`: OK → `ListMemoryStoreHashMapItemsResponse`

**Response fields** (`ListMemoryStoreHashMapItemsResponse`)

See [ListMemoryStoreHashMapItemsResponse](#listmemorystorehashmapitemsresponse) in Models.

**Response example:**
```json
{
  "items": [
    {
      "path": "string",
      "value": "...",
      "etag": "string",
      "expireTime": "2024-01-01T00:00:00Z",
      "ttl": "string",
      "id": "string"
    }
  ],
  "nextPageToken": "string"
}
```

**Rate Limits:** perApiKeyOwner: 1000000/minute, perIp: 1000/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud/v2/universes/{UNIVERSE}/memory-store/hash-maps/{HASH-MAP}/items"
```

### POST /cloud/v2/universes/{universe}/memory-store/hash-maps/{hash-map}/items

Create Memory Store Hash Map Item

Creates the specified map item if it doesn't exist. Fails if an item with the same ID already exists;
use Update with `allowMissing` to create or overwrite.
            
See the [Open Cloud hash maps guide](https://create.roblox.com/docs/cloud/guides/memory-stores/hash-map) for examples.

**Auth:** API Key (`x-api-key` header)

**Scopes:** `memory-store.hash-map:write`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universe` | path | `integer` | Yes | The universe ID. |
| `hash-map` | path | `string` | Yes | The hash-map ID. |
| `id` | query | `string` | Yes | The ID to use for the memory store hash map item, which will become the final component of the memory store hash map item's resource path.              This value should be a 1-128 character string that supports alphanumeric and special characters. This id is case sensitive. The id must be url encoded if it contains any url breaking special characters. |

**Request Body:** `application/json` — Type: `MemoryStoreHashMapItem`

See [MemoryStoreHashMapItem](#memorystorehashmapitem) in Models.

**Request example:**
```json
{
  "path": "string",
  "value": "...",
  "etag": "string",
  "ttl": "string",
  "id": "string"
}
```

**Responses:**

- `200`: OK → `MemoryStoreHashMapItem`

**Response fields** (`MemoryStoreHashMapItem`)

See [MemoryStoreHashMapItem](#memorystorehashmapitem) in Models.

**Response example:**
```json
{
  "path": "string",
  "value": "...",
  "etag": "string",
  "expireTime": "2024-01-01T00:00:00Z",
  "ttl": "string",
  "id": "string"
}
```

**Rate Limits:** perApiKeyOwner: 1000000/minute, perIp: 1000/minute

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud/v2/universes/{UNIVERSE}/memory-store/hash-maps/{HASH-MAP}/items?id={VALUE}" \
  -H "Content-Type: application/json" \
  -d '{
  "path": "string",
  "value": "...",
  "etag": "string",
  "ttl": "string",
  "id": "string"
}'
```

### GET /cloud/v2/universes/{universe}/memory-store/hash-maps/{hash-map}/items/{item}

Get Memory Store Hash Map Item

Gets and returns the value of the given key in the map.
            
See the [Open Cloud hash maps guide](https://create.roblox.com/docs/cloud/guides/memory-stores/hash-map) for examples.

**Auth:** API Key (`x-api-key` header)

**Scopes:** `memory-store.hash-map:read`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universe` | path | `integer` | Yes | The universe ID. |
| `hash-map` | path | `string` | Yes | The hash-map ID. |
| `item` | path | `string` | Yes | The item ID. |

**Responses:**

- `200`: OK → `MemoryStoreHashMapItem`

**Response fields** (`MemoryStoreHashMapItem`)

See [MemoryStoreHashMapItem](#memorystorehashmapitem) in Models.

**Response example:**
```json
{
  "path": "string",
  "value": "...",
  "etag": "string",
  "expireTime": "2024-01-01T00:00:00Z",
  "ttl": "string",
  "id": "string"
}
```

**Rate Limits:** perApiKeyOwner: 1000000/minute, perIp: 1000/minute

**Example:**
```bash
curl -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud/v2/universes/{UNIVERSE}/memory-store/hash-maps/{HASH-MAP}/items/{ITEM}"
```

### PATCH /cloud/v2/universes/{universe}/memory-store/hash-maps/{hash-map}/items/{item}

Update Memory Store Hash Map Item

Updates the value and TTL of the specified map item. If `etag` is provided in the body, the update
only succeeds if it matches the item's current `etag`.
            
See the [Open Cloud hash maps guide](https://create.roblox.com/docs/cloud/guides/memory-stores/hash-map) for examples.

**Auth:** API Key (`x-api-key` header)

**Scopes:** `memory-store.hash-map:write`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universe` | path | `integer` | Yes | The universe ID. |
| `hash-map` | path | `string` | Yes | The hash-map ID. |
| `item` | path | `string` | Yes | The item ID. |
| `allowMissing` | query | `boolean` | No | If set to true, and the memory store hash map item is not found, a memory store hash map item is created. Can't be combined with `etag`. |

**Request Body:** `application/json` — Type: `MemoryStoreHashMapItem`

See [MemoryStoreHashMapItem](#memorystorehashmapitem) in Models.

**Request example:**
```json
{
  "path": "string",
  "value": "...",
  "etag": "string",
  "ttl": "string",
  "id": "string"
}
```

**Responses:**

- `200`: OK → `MemoryStoreHashMapItem`

**Response fields** (`MemoryStoreHashMapItem`)

See [MemoryStoreHashMapItem](#memorystorehashmapitem) in Models.

**Response example:**
```json
{
  "path": "string",
  "value": "...",
  "etag": "string",
  "expireTime": "2024-01-01T00:00:00Z",
  "ttl": "string",
  "id": "string"
}
```

**Rate Limits:** perApiKeyOwner: 1000000/minute, perIp: 1000/minute

**Example:**
```bash
curl -X PATCH -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud/v2/universes/{UNIVERSE}/memory-store/hash-maps/{HASH-MAP}/items/{ITEM}" \
  -H "Content-Type: application/json" \
  -d '{
  "path": "string",
  "value": "...",
  "etag": "string",
  "ttl": "string",
  "id": "string"
}'
```

### DELETE /cloud/v2/universes/{universe}/memory-store/hash-maps/{hash-map}/items/{item}

Delete Memory Store Hash Map Item

Deletes the specified item from the map.
            
See the [Open Cloud hash maps guide](https://create.roblox.com/docs/cloud/guides/memory-stores/hash-map) for examples.

**Auth:** API Key (`x-api-key` header)

**Scopes:** `memory-store.hash-map:write`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universe` | path | `integer` | Yes | The universe ID. |
| `hash-map` | path | `string` | Yes | The hash-map ID. |
| `item` | path | `string` | Yes | The item ID. |

**Responses:**

- `200`: OK

**Rate Limits:** perApiKeyOwner: 1000000/minute, perIp: 1000/minute

**Example:**
```bash
curl -X DELETE -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud/v2/universes/{UNIVERSE}/memory-store/hash-maps/{HASH-MAP}/items/{ITEM}"
```

### POST /cloud/v2/universes/{universe}/memory-store/hash-maps/{hash-map}/items:batchGet

Batch Get Memory Store Hash Map Items

Retrieves the items for 1-200 keys. Keys that are not found or have expired are omitted from the response.
            
Costs one request unit per requested key, including keys that aren't found and duplicate keys.
            
See the [Open Cloud hash maps guide](https://create.roblox.com/docs/cloud/guides/memory-stores/hash-map#read-an-entire-hash-map) for an example that reads every item.

**Auth:** API Key (`x-api-key` header)

**Scopes:** `memory-store.hash-map:read`

**Parameters:**

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `universe` | path | `integer` | Yes | The universe ID. |
| `hash-map` | path | `string` | Yes | The hash-map ID. |

**Request Body:** `application/json` — Type: `BatchGetMemoryStoreHashMapItemsRequest`

See [BatchGetMemoryStoreHashMapItemsRequest](#batchgetmemorystorehashmapitemsrequest) in Models.

**Request example:**
```json
{
  "keys": [
    "string"
  ]
}
```

**Responses:**

- `200`: OK → `BatchGetMemoryStoreHashMapItemsResponse`

**Response fields** (`BatchGetMemoryStoreHashMapItemsResponse`)

See [BatchGetMemoryStoreHashMapItemsResponse](#batchgetmemorystorehashmapitemsresponse) in Models.

**Response example:**
```json
{
  "items": [
    {
      "path": "string",
      "value": "...",
      "etag": "string",
      "expireTime": "2024-01-01T00:00:00Z",
      "ttl": "string",
      "id": "string"
    }
  ]
}
```

**Rate Limits:** perApiKeyOwner: 1000000/minute, perIp: 1000/minute

**Example:**
```bash
curl -X POST -H "x-api-key: $ROBLOX_API_KEY" \
  "https://apis.roblox.com/cloud/v2/universes/{UNIVERSE}/memory-store/hash-maps/{HASH-MAP}/items:batchGet" \
  -H "Content-Type: application/json" \
  -d '{
  "keys": [
    "string"
  ]
}'
```

## Models

### ListDataStoresResponse

A list of DataStores in the parent collection.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `dataStores` | `DataStore[]` | No | The DataStores from the specified Universe. |
| `nextPageToken` | `string` | No | A token that you can send as a `pageToken` parameter to retrieve the next page. If this field is omitted, there are no subsequent pages. |

### DataStore

Represents a data store.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `path` | `string` | No | The resource path of the data store.  Format: `universes/{universe_id}/data-stores/{data_store_id}` |
| `createTime` | `string` | Output only | The timestamp when the data store was created. |
| `expireTime` | `string` | Output only | The timestamp when the data store will expire (or did expire).  This field is set when the data store is soft-deleted and indicates when it will be permanently removed. |
| `state` | `STATE_UNSPECIFIED \| ACTIVE \| DELETED` | Output only | The state of the data store.  Possible values:    \| Value \| Description \|   \| --- \| --- \|   \| STATE_UNSPECIFIED \| The default value. This value is used if the state is omitted. \|   \| ACTIVE \| The data store is active. \|   \| DELETED \| The data store is deleted.  After the expiration time passes, it will be permanently deleted. \| |
| `id` | `string` | Output only | The ID of the data store. Matches the last segment of the path. |

### ListDataStoreEntriesResponse

A list of DataStoreEntries in the parent collection.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `dataStoreEntries` | `DataStoreEntry[]` | No | The DataStoreEntries from the specified DataStore or DataStoreScope. |
| `nextPageToken` | `string` | No | A token that you can send as a `pageToken` parameter to retrieve the next page. If this field is omitted, there are no subsequent pages. |

### DataStoreEntry

A key-value entry in a data store.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `path` | `string` | No | The resource path of the data store entry.  Formats: * `universes/{universe_id}/data-stores/{data_store_id}/entries/{data_store_entry_id}` * `universes/{universe_id}/data-stores/{data_store_id}/scopes/{data_store_scope_id}/entries/{data_store_entry_id}` |
| `createTime` | `string` | Output only | The timestamp when the data store entry was created. |
| `revisionId` | `string` | Output only |  *(immutable)* The revision ID of the data store entry.  A new revision is committed whenever the data store entry is changed in any way.  The format is an arbitrary string. Example: "foo" |
| `revisionCreateTime` | `string` | Output only | The timestamp when the revision was created. |
| `state` | `STATE_UNSPECIFIED \| ACTIVE \| DELETED` | Output only | The state of the data store entry.  Possible values:    \| Value \| Description \|   \| --- \| --- \|   \| STATE_UNSPECIFIED \| The default value. This value is used if the state is omitted. \|   \| ACTIVE \| The data store entry is active.  The default state of a newly created data store entry. \|   \| DELETED \| The data store entry is deleted.  At some point in the future, it will be permanently deleted. \| |
| `etag` | `string` | No | This checksum is computed by the server based on the value of other fields, and may be sent on update and delete requests (and potentially on certain custom methods) to ensure the client has an up-to-date value before proceeding. |
| `value` | `GoogleProtobufValue` | No | The value of the entry.  When a stored value contains a non-finite Luau number that JSON can't represent, Open Cloud responses replace the number with a tagged JSON object:  * Positive infinity: `{"m": null, "t": "numeric", "v": "inf"}` * Negative infinity: `{"m": null, "t": "numeric", "v": "-inf"}` * NaN: `{"m": null, "t": "numeric", "v": "nan"}` |
| `id` | `string` | Output only | The resource ID of the entry.  This matches the last segment of the resource path, and is provided only for convenience. |
| `users` | `string[]` | No | Users associated with the entry.  Each value must be a user resource path in the format `users/{user_id}`, not a bare user ID. |
| `attributes` | `object` | No | An arbitrary set of attributes associated with the entry. |

### IncrementDataStoreEntryRequest

Increments the entry value.

If the value is not numeric, this request fails.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `amount` | `number` | No | The amount by which to increment the entry value. Both the existing value and the increment amount must be integers. |
| `users` | `string[]` | No | Users associated with the entry.  Each value must be a user resource path in the format `users/{user_id}`, not a bare user ID.  If this is not provided, existing user IDs are cleared. |
| `attributes` | `object` | No | An arbitrary set of attributes associated with the entry.  If this is not provided, existing attributes are cleared. |

### ListDataStoreEntryRevisionsResponse

A list of revisions of a data store entry.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `dataStoreEntries` | `DataStoreEntry[]` | No | The revisions of the data_store_entry. |
| `nextPageToken` | `string` | No | A token that you send as a `pageToken` parameter to retrieve the next page. If this field is omitted, there are no subsequent pages. |

### UndeleteDataStoreRequest

Restore the data store

| Property | Type | Required | Description |
|----------|------|----------|-------------|

### SnapshotDataStoresRequest

Takes a new snapshot for the given experience.

| Property | Type | Required | Description |
|----------|------|----------|-------------|

### SnapshotDataStoresResponse

Returns whether a new snapshot was taken and the time of the latest snapshot
after the operation (regardless of whether a new snapshot was taken).

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `newSnapshotTaken` | `boolean` | No | Whether a new snapshot was taken by this operation. (Only one snapshot can be taken per experience per UTC day.) |
| `latestSnapshotTime` | `string` | No | The time of the latest snapshot after the operation (regardless of whether a new snapshot was created). This time is always returned in UTC. |

### MemoryStoreFlushOperation

This resource represents a long-running operation that is the result of a
network API call.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `path` | `string` | No | The server-assigned path, which is only unique within the same service that originally returns it. If you use the default HTTP mapping, the `path` should be a resource path ending with `operations/{unique_id}`. |
| `done` | `boolean` | No | If the value is `false`, it means the operation is still in progress. If `true`, the operation is completed. |

### CreateMemoryStoreQueueItemRequest

Represents an item within a queue structure.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `data` | `any` | No | The value of the queue item. |
| `ttl` | `string` | No | The TTL for the item. |
| `priority` | `number` | No | The priority of the queue item. |

### MemoryStoreQueueItem

Represents an item within a queue structure.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `path` | `string` | No | The resource path of the memory store queue item.              Format: `cloud/v2/universes/{universe_id}/memory-store/queues/{memory_store_queue_id}/items/{memory_store_queue_item_id}` |
| `data` | `any` | No | The value of the queue item. |
| `priority` | `number` | No | The priority of the queue item. |
| `expireTime` | `string` | Output only | The expiration time of the item. |
| `ttl` | `string` | No | The TTL for the item. |

### DiscardMemoryStoreQueueItemsRequest

Discards read items from the front of the queue.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `readId` | `string` | No | The `id` of the previous read operation for which to discard read items. |

### ReadMemoryStoreQueueItemsResponse

Returns the specified number of items at the front of the queue.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `queueItems` | `MemoryStoreQueueItem[]` | No | The items read from the queue |
| `id` | `string` | No | An identifier of the read operation              This can be passed to `:discard` as `readId` in order to mark the items as processed. |

### ListMemoryStoreSortedMapItemsResponse

A list of MemoryStoreSortedMapItems in the parent collection.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `items` | `MemoryStoreSortedMapItem[]` | No | The MemoryStoreSortedMapItems from the specified MemoryStoreSortedMap. |
| `nextPageToken` | `string` | No | A token that you can send as a `pageToken` parameter to retrieve the next page. If this field is omitted, there are no subsequent pages. |

### MemoryStoreSortedMapItem

Represents an item within a sorted map structure.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `path` | `string` | No | The resource path of the memory store sorted map item.              Format: `cloud/v2/universes/{universe_id}/memory-store/sorted-maps/{memory_store_sorted_map_id}/items/{memory_store_sorted_map_item_id}` |
| `value` | `any` | No | The value of the item. |
| `etag` | `string` | No | The server generated tag of an item.              When updating an item, if `etag` is provided, the update only succeeds if it matches the current tag of the item. |
| `expireTime` | `string` | Output only | The expiration time of the item. |
| `ttl` | `string` | No | Required on create and update. It must be a number ending in `s`, greater than 0 and at most `3888000s`. The response reports expiration as `expireTime`, not `ttl`. |
| `id` | `string` | No | The name of the item. |
| `stringSortKey` | `string` | No | The item will be sorted lexicographically according to this string. |
| `numericSortKey` | `number` | No | The item will be sorted according to this number. |

### ListOrderedDataStoreEntriesResponse

A list of OrderedDataStoreEntries in the parent collection.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `orderedDataStoreEntries` | `OrderedDataStoreEntry[]` | No | The OrderedDataStoreEntries from the specified OrderedDataStoreScope. |
| `nextPageToken` | `string` | No | A token that you can send as a `pageToken` parameter to retrieve the next page. If this field is omitted, there are no subsequent pages. |

### OrderedDataStoreEntry

A key-value entry in an ordered data store.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `path` | `string` | No | The resource path of the ordered data store entry.  Format: `universes/{universe_id}/ordered-data-stores/{ordered_data_store_id}/scopes/{ordered_data_store_scope_id}/entries/{ordered_data_store_entry_id}` |
| `value` | `number` | No | The value of the entry.  Always rounded to the nearest integer. |
| `id` | `string` | Output only | The name of the entry. |

### IncrementOrderedDataStoreEntryRequest

Increments the entry value.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `amount` | `number` | No | The amount by which to increment the entry value. Both the existing value and the increment amount must be integers. |

### ListMemoryStoreHashMapItemsResponse

A page of keys from a memory store hash map.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `items` | `MemoryStoreHashMapItem[]` | No | The items on this page. Only `path` and `id` are set. |
| `nextPageToken` | `string` | No | A token that you can send as a pageToken parameter to retrieve the next page. If this field is omitted, there are no subsequent pages. |

### MemoryStoreHashMapItem

Represents an item within a hash map structure.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `path` | `string` | No | The resource path of the memory store hash map item.              Format: `cloud/v2/universes/{universe_id}/memory-store/hash-maps/{memory_store_hash_map_id}/items/{memory_store_hash_map_item_id}` |
| `value` | `any` | No | The value of the item. Any JSON value except null: a number, a string, a boolean, an object, or an array. The size limit is 32 KB. |
| `etag` | `string` | No | The server generated tag of an item.              When updating an item, if `etag` is provided, the update only succeeds if it matches the current tag of the item. It can't be combined with `allowMissing`. |
| `expireTime` | `string` | Output only | The expiration time of the item. |
| `ttl` | `string` | No | Required on create and update. It must be a number ending in `s`, greater than 0 and at most `3888000s`. The response reports expiration as `expireTime`, not `ttl`. |
| `id` | `string` | No | The key of the item. Case sensitive. |

### BatchGetMemoryStoreHashMapItemsRequest

Request to retrieve multiple hash map items by key.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `keys` | `string[]` | No | The keys of the items to retrieve. Must contain 1-200 keys. |

### BatchGetMemoryStoreHashMapItemsResponse

The hash map items retrieved for the requested keys. Keys that are not
found are omitted from the response.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `items` | `MemoryStoreHashMapItem[]` | No | The retrieved hash map items. |