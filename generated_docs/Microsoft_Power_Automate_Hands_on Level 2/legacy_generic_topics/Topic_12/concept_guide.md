# Concept Guide: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 12: Build a Multi-Source Business Data Integration Workflow

---

### 1. Introduction

Enterprise organizations rarely store all their data in one place. Employee records may exist in an HR SharePoint Online repository, a legacy Excel file, a CRM built on Dataverse, a project-tracking SharePoint list, and data exposed by an external vendor API. When business intelligence, compliance reporting, or operational dashboards require a unified view, someone must consolidate that data — and doing it manually every day is neither scalable nor reliable.

**Multi-Source Data Integration** is the practice of automatically collecting data from multiple independent systems, normalizing it to a common structure, validating its quality, and persisting a consolidated dataset for downstream consumption. Power Automate's broad connector library — SharePoint Online, Excel Online, Dataverse, SharePoint, and HTTP — makes it an effective enterprise integration platform for these scenarios.

This guide explains the core concepts behind multi-source integration: connector patterns, data normalization, fan-out fetch architecture, validation strategies, and resilient error handling that keeps the pipeline running even when one source is temporarily unavailable.

---

### 2. Enterprise Data Integration Fundamentals

#### 2.1 The Integration Problem
When data lives in multiple systems, each system has its own:
*   **Schema**: Different field names for the same concept (e.g., `EmployeeID`, `EmpNo`, `pa_EmployeeID`, `StaffRef`).
*   **Data types**: Dates as strings in Excel vs. proper date objects in SharePoint Online.
*   **Access protocols**: SharePoint OData queries, OData filters, REST API calls, SharePoint CAML queries.
*   **Update frequency**: Real-time in SharePoint, daily exports in Excel, event-driven in Dataverse.

The integration workflow must bridge all of these differences transparently.

#### 2.2 Integration Patterns
Three common patterns apply to Power Automate integrations:

| Pattern | Description | When to Use |
| :--- | :--- | :--- |
| **Fan-Out Fetch** | Fetch from multiple sources in a single flow run; process each independently | Scheduled batch consolidation (this topic) |
| **Event-Driven** | Trigger on a change in one system; push to others | Real-time synchronization (Topic 7 pattern) |
| **Delta / Incremental** | Fetch only records changed since the last run | High-volume systems to reduce API load |

This topic implements the **Fan-Out Fetch** pattern: one scheduled trigger initiates sequential fetches from five sources.

---

### 3. Data Source Connectors

Each of the five data sources uses a distinct connector and action:

#### 3.1 SharePoint Online — Get rows (V2)
*   **Connector**: SharePoint Online (Premium).
*   **Action**: **Get rows (V2)** — retrieves all rows from a specified table or view.
*   **Key options**: Filter Query (WHERE clause), Order By, Top Count (limit rows).
*   **Output**: An array of row objects, each containing column values as named properties.
*   **Authentication**: SharePoint Online login, Azure AD, or Windows (with gateway for on-premises).

#### 3.2 Excel Online (Business) — List rows present in a table
*   **Connector**: Excel Online (Business) — requires the file to be stored in OneDrive for Business or SharePoint.
*   **Action**: **List rows present in a table** — retrieves all rows from a named Excel table.
*   **Prerequisites**: The Excel data must be formatted as a **Table** (Insert → Table in Excel), not just a range.
*   **Output**: An array of row objects with column header names as property keys.

#### 3.3 Microsoft Dataverse — List rows
*   **Connector**: Microsoft Dataverse (formerly Common Data Service).
*   **Action**: **List rows** — retrieves records from a Dataverse table using OData query options.
*   **Key options**: Filter rows (`OData $filter`), Select columns (`$select`), Top count.
*   **Output**: An array of entity records with schema-name properties (e.g., `pa_employeeid`).

#### 3.4 SharePoint Online — Get items
*   **Connector**: SharePoint Online.
*   **Action**: **Get items** — retrieves list items from a SharePoint list.
*   **Key options**: Filter Query (OData), Top (limit), Order By.
*   **Output**: An array of SharePoint list item objects with column internal names as properties.

#### 3.5 HTTP — GET Request (REST API)
*   **Connector**: HTTP (Premium).
*   **Action**: **HTTP** — sends an authenticated or unauthenticated HTTP request to a REST endpoint.
*   **Output**: Raw response body (string); must be parsed with **Parse JSON** to access individual fields.
*   **Use case**: Any external system that exposes a REST API but has no dedicated Power Automate connector.

---

### 4. Data Normalization

#### 4.1 What is Normalization?
**Data normalization** in integration means transforming records from different source schemas into a single, agreed-upon **target schema**. This is done inside **Apply to each** loops using the **Compose** action or directly in connector action field mappings.

**Example — mapping four sources to a common schema:**

| Target Field | SharePoint Source | Excel Source | Dataverse Source | SharePoint Source |
| :--- | :--- | :--- | :--- | :--- |
| `UnifiedID` | `EmployeeID` | `EmployeeID` | `pa_EmployeeID` | `Title` |
| `FullName` | `FullName` | `Name` | `pa_Name` | `EmployeeName` |
| `Department` | `Department` | `Role` | `pa_Team` | `Office` |
| `Source` | `"SharePoint"` (literal) | `"Excel"` (literal) | `"Dataverse"` (literal) | `"SharePoint"` (literal) |
| `SyncTime` | `utcNow()` | `utcNow()` | `utcNow()` | `utcNow()` |

The **Source** field is always a literal string tag applied during normalization — it tells downstream consumers which system the record originated from.

#### 4.2 Using Compose for Normalization
The **Compose** action (Data Operations) is useful for constructing a normalized JSON object per record before writing it to the target. However, for SharePoint insertion, field mappings can be applied directly in the **Create item** action without a separate Compose step.

#### 4.3 Type Coercion
When mapping fields across systems, type differences must be resolved:
*   **String to Number**: Use `int(item()?['EmployeeID'])` or `float(...)` expressions.
*   **String to Date**: Use `formatDateTime(item()?['JoiningDate'], 'yyyy-MM-dd')`.
*   **Null handling**: Use `coalesce(item()?['FieldName'], 'Unknown')` to substitute a default when a field is null.

---

### 5. Fan-Out Fetch Architecture

The **Fan-Out Fetch** pattern processes each source sequentially in a single flow run:

```
[Recurrence Trigger]
  → [Fetch from SharePoint Online]      → [Loop → Validate → Normalize → Insert to Registry] → [Log SharePoint Run]
  → [Fetch from Excel]           → [Loop → Validate → Normalize → Insert to Registry] → [Log Excel Run]
  → [Fetch from Dataverse]       → [Loop → Validate → Normalize → Insert to Registry] → [Log Dataverse Run]
  → [Fetch from SharePoint]      → [Loop → Validate → Normalize → Insert to Registry] → [Log SP Run]
  → [Fetch from REST API + Parse]→ [Loop → Validate → Normalize → Insert to Registry] → [Log API Run]
  → [Send Summary Email]
```

**Why sequential, not parallel?** Power Automate does not natively support true parallel branches in a single flow (unlike Azure Logic Apps with parallel branches). Each source fetch block completes before the next begins. This simplifies error handling and token flow while being sufficient for daily batch jobs.

---

### 6. Validation Strategy

Field validation happens **inside each Apply to each loop**, before the SharePoint Create item action. The recommended pattern:

```
[Apply to each: source records]
  → [Condition: Is Primary ID non-empty?]
      If Yes (valid):
          → [SharePoint: Create item in UnifiedEmployeeRegistry]
      If No (invalid):
          → [Compose: Build error message]
          → (skip — no insert; error logged later in Run Log)
```

Use the expression `not(empty(item()?['EmployeeID']))` to check for non-empty values. This ensures the registry only receives clean, identifiable records.

---

### 7. Error Continuity with Configure Run-After

The most critical resilience requirement: **if one source fetch fails, the remaining four sources must still be processed**.

By default, each action in a flow only runs if the previous action **succeeded**. A failed SharePoint fetch would stop the entire flow, skipping Excel, Dataverse, SharePoint, and the API.

**Solution**: Use **Configure run-after** on the first action of the next source block to run on **both Succeeded AND Failed** status of the previous source's fetch:

```
[Get SharePoint items]              ← may fail
  │
  ├── [On Succeeded] → [Loop SharePoint records] → [Log SharePoint Run: Success]
  └── [On Failed]    → [Log SharePoint Run: Failed]   ← both branch into the same next source
                              │
                      [Fetch Excel records]    ← runs regardless of SharePoint outcome
```

This **resilient fan-out** pattern ensures a single source outage produces a partial-success result rather than a complete pipeline failure.

---

### 8. Integration Run Logging

After each source is processed, create a log entry in `IntegrationRunLog`:

| Field | Value |
| :--- | :--- |
| `Title` | Source name (e.g., `"SharePoint Online"`) |
| `RecordCount` | Length of the fetched array: `length(body('Get_SharePoint_Rows')?['value'])` |
| `RunStatus` | `"Success"` or `"Failed"` based on run-after branch |
| `RunTime` | `utcNow()` |
| `Notes` | Error message if failed; `"OK"` if successful |

This log enables compliance teams to audit every daily run without opening the Power Automate portal.

---

### 9. Complete Architecture Diagram

```
┌──────────────────────────────────────────────────────────────────┐
│              Recurrence Trigger (Daily 08:00 UTC)                │
└───────────────────────────┬──────────────────────────────────────┘
                            │
          ┌─────────────────┼──────────────────────────────┐
          │                 │                              │
    ┌─────▼──────┐   ┌──────▼─────┐   ┌────────▼───────┐  ...
    │ SharePoint Online │   │   Excel    │   │   Dataverse    │
    │ Get rows   │   │ List rows  │   │   List rows    │
    └─────┬──────┘   └──────┬─────┘   └────────┬───────┘
          │                 │                   │
    ┌─────▼──────┐   ┌──────▼─────┐   ┌────────▼───────┐
    │ Apply Each │   │ Apply Each │   │  Apply Each    │
    │ Validate   │   │ Validate   │   │  Validate      │
    │ Normalize  │   │ Normalize  │   │  Normalize     │
    │ SP Insert  │   │ SP Insert  │   │  SP Insert     │
    └─────┬──────┘   └──────┬─────┘   └────────┬───────┘
          │                 │                   │
    ┌─────▼──────┐   ┌──────▼─────┐   ┌────────▼───────┐
    │ Log SharePoint Run│   │Log Excel   │   │Log Dataverse   │
    └────────────┘   └────────────┘   └────────────────┘
                            │
              ┌─────────────▼──────────────┐
              │   UnifiedEmployeeRegistry   │
              │   (Master SharePoint List)  │
              └─────────────┬──────────────┘
                            │
              ┌─────────────▼──────────────┐
              │   Send Summary Email       │
              │   (Record counts per source)│
              └────────────────────────────┘
```

---

### 10. Key Concepts Summary

| Concept | Tool / Feature | Purpose |
| :--- | :--- | :--- |
| Fan-Out Fetch | Multiple connector fetch actions | Retrieve data from all sources in one run |
| SharePoint Data | SharePoint Online – Get rows (V2) | Fetch relational database records |
| Excel Data | Excel Online – List rows | Fetch structured spreadsheet data |
| Dataverse Data | Dataverse – List rows | Fetch low-code platform entity records |
| SharePoint Data | SharePoint – Get items | Fetch list items from collaboration platform |
| API Data | HTTP GET + Parse JSON | Fetch and deserialize external REST API data |
| Normalization | Apply each + field mapping | Map heterogeneous schemas to a unified target |
| Validation | Condition (inside loop) | Filter out invalid records before insertion |
| Error Continuity | Configure run-after | Allow remaining sources to run after one fails |
| Run Logging | SharePoint Create item | Create per-source audit entries for each run |

---

### 11. References
*   [SharePoint Online connector – Get rows (V2)](https://learn.microsoft.com/en-us/connectors/sharepoint/#get-rows-(v2))
*   [Excel Online (Business) – List rows present in a table](https://learn.microsoft.com/en-us/connectors/excelonlinebusiness/#list-rows-present-in-a-table)
*   [Microsoft Dataverse – List rows](https://learn.microsoft.com/en-us/connectors/commondataserviceforapps/#list-rows)
*   [SharePoint – Get items Connector Reference](https://learn.microsoft.com/en-us/connectors/sharepointonline/#get-items)
*   [HTTP Connector Reference – Power Automate](https://learn.microsoft.com/en-us/connectors/http/)
*   [Configure run-after error handling](https://learn.microsoft.com/en-us/power-automate/error-handling#configure-run-after)
*   [Data Operations in Power Automate](https://learn.microsoft.com/en-us/power-automate/data-operations)
