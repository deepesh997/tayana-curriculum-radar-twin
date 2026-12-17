# Lesson 4: Build a Product Catalog Synchronization Workflow
## Concept Guide • Level 2 Topic 4: Build a Product Catalog Synchronization Workflow

---

### Overview

Retail and manufacturing enterprises manage product databases across multiple environments. Product creation begins in an ERP (Enterprise Resource Planning) database, inventory levels are tracked in a warehouse database, and sales listings are displayed on e-commerce sites (via REST APIs). **Product Catalog Synchronization** is the process of reconciliating product parameters (SKUs, description, price, stock) across these platforms to maintain catalog consistency.

This concept guide details catalog topologies, scheduled state sweep delta checks, database upserts, HTTP REST API updates, and exception log configurations.

#### Learning Objectives
By the end of this guide, trainees will be able to:
1.  **Understand** multi-tier database-to-API catalog synchronization architectures.
2.  **Utilize** scheduled state sweeps using OneDrive timestamp tracking.
3.  **Validate** catalog data consistency across distinct platforms.
4.  **Perform** dynamic operational upserts and HTTP POST/PUT catalog writes.
5.  **Configure** exception handling paths to prevent catalog synchronization gaps.

---

### 1. Multi-Tier Catalog Sync Topologies

Multi-system product catalog synchronization coordinates updates across three key database and API layers:

```mermaid
graph TD
    A["Scheduled Recurrence (hourly)"] --> B["Read Last Sync Timestamp"]
    B --> C["Query ERP Database: Tbl_ERP_Products"]
    C -->|Loop Changed Products| D["Validation Check: SKU exists?"]
    D -->|Lookups| E["SharePoint: Tbl_CatalogInventory"]
    D -->|Lookups| F["HTTP: E-Commerce REST API"]
    E -->|If new: Insert | G["Sync Records"]
    E -->|If exist: Update| G
    F -->|If new: POST  | G
    F -->|If exist: PUT   | G
    G --> H["Save Current Timestamp as state"]
```

In this architecture:
*   **ERP Database:** Serves as the master catalog engine (price definitions, SKU lists).
*   **Operational SharePoint Online repository:** Tracks local warehouse stock levels.
*   **E-Commerce REST API:** Exposes live listings to customers.

---

### 2. State Sweeps Using OneDrive Timestamps

To avoid scanning thousands of database rows on every run:
*   **Timestamp State-Tracking:** The flow records the completion time of the last successful run in a OneDrive text file (`/last_catalog_sync.txt`).
*   **OData Filtering:** On the next run, the flow pulls the timestamp and queries the ERP table:
    `LastModified gt 'last_sync_time'`
*   Only records updated *since the last sync* are processed, reducing execution loads.

---

### 3. Consistency Validation Gates

Before executing writes, the pipeline performs lookups to verify consistency:
1.  **SKU Query (SharePoint):** Look up the SKU in the operational database.
2.  **SKU GET (API):** Query the e-commerce endpoint for the SKU.
3.  **Upsert Routing:** If a SKU exists but has a different price or stock level, the flow updates the record to match the ERP master values.

---

### 4. Dynamic REST API Writes (POST vs. PUT)

Web APIs utilize REST standards to manage storefront resources:
*   **POST (Create):** Used when the product does not exist on the storefront.
    *   Endpoint: `POST https://api.e-commerce.com/products`
*   **PUT (Update):** Used to overwrite an existing listing when prices or descriptions change in the ERP.
    *   Endpoint: `PUT https://api.e-commerce.com/products/{sku}`

---

### 5. Glossary of Terms

| Term | Definition |
| :--- | :--- |
| **ERP** | Enterprise Resource Planning. The central software system managing core business processes. |
| **SKU** | Stock Keeping Unit. A unique alphanumeric identifier for a product. |
| **POST Request** | An HTTP action that creates a new resource on a target web server. |
| **PUT Request** | An HTTP action that replaces an existing resource on a target web server. |
| **Delta Sync** | A sync method that only processes records changed since the last execution. |

---

### 6. References
*   [Recurrence Trigger in Power Automate](https://learn.microsoft.com/en-us/power-automate/recurrence-trigger)
*   [SharePoint Online Get rows (V2) Connector Reference](https://learn.microsoft.com/en-us/connectors/sharepoint/#get-rows-(v2))
*   [HTTP Connector reference details](https://learn.microsoft.com/en-us/connectors/http/)
*   [Configure exception catch run-after guides](https://learn.microsoft.com/en-us/power-automate/error-handling#configure-run-after)
