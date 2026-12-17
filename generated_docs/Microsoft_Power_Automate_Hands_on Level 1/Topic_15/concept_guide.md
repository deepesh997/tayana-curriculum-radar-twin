# Lesson 15: Pagination
## Concept Guide • Topic 15: Pagination

---

### Overview

When workflows process large business datasets (such as listing thousands of files in OneDrive or querying customer rows in databases), they are subject to API limits. By default, Power Automate connector cards limit the size of data returned in a single query.

To build production-grade workflows that process entire datasets without skipping records, developers must understand **Pagination** and how to configure custom threshold boundaries.

---

### 1. Default API Threshold Limits

Every cloud connector has a default page size limit. When you call an action to list items, the API returns a single "page" of results:
* **OneDrive list files:** Limits output to the first **100** files.
* **SharePoint Get items:** Limits output to the first **100** or **500** items.
* **SQL Server Get rows:** Limits output to the first **500** rows.

If your database or directory contains more items than these limits, the remaining records are ignored by default. The workflow does not throw an error; it simply behaves as if the hidden items do not exist.

---

### 2. How Pagination Works

To bypass default limits, Power Automate connectors use **Pagination**.
* When Pagination is turned **On** in the card settings, you define a custom **Threshold** value (e.g. 5,000).
* During runtime, if the dataset size exceeds a single page, the connector engine automatically scans the response headers for a `"@odata.nextLink"` URL parameter.
* The engine queries the next-link URL repeatedly in the background, downloading successive pages of data, until it has compiled the entire dataset up to your defined threshold limit.

```mermaid
sequenceDiagram
    participant Flow as Flow Engine
    participant API as OneDrive/SharePoint APIs
    
    Flow->>API: Fetch Items (Page 1)
    API-->>Flow: Returns 100 items + @odata.nextLink
    Flow->>API: Fetch Items (Page 2 using nextLink)
    API-->>Flow: Returns 100 items + @odata.nextLink
    Flow->>API: Fetch Items (Page 3 using nextLink)
    API-->>Flow: Returns 50 items (No nextLink)
    Note over Flow: Compiles all 250 items into a single array
```

---

### 3. Setting Custom Threshold Limits

Trainees configure the threshold limit inside the card settings panel:
* **Min Value:** 100.
* **Max Value:** Up to **100,000** (depending on the connector type).
* **Quota Considerations:** Querying very large thresholds (e.g. 50,000 rows) increases the number of API calls made under the hood. This can trigger rate throttling (HTTP 429) or consume your tenant's daily API call quotas. Always set the threshold strictly to the size of your expected business transactions.
