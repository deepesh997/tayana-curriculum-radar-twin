# Lesson 1: Build a Multi-System Customer Data Synchronization Workflow
## Concept Guide • Level 2 Topic 1: Build a Multi-System Customer Data Synchronization Workflow

---

### Overview

Enterprise software platforms operate across multiple separate database layers. A customer's profile is created in a CRM (like Microsoft Dataverse), updated in a local shipping database (like Microsoft SharePoint Online), and processed in a third-party billing application (accessed via a REST API). **Multi-System Data Synchronization** is the process of coordinating additions, modifications, and deletions across these systems to prevent data discrepancies.

This concept guide details synchronization designs, Microsoft Dataverse triggers, operational switch logic, mapping data schemas, conflict resolution rules, and deletion propagation.

#### Learning Objectives
By the end of this guide, trainees will be able to:
1.  **Differentiate** between simple database syncs and multi-platform cloud pipelines.
2.  **Utilize** Microsoft Dataverse native triggers (add, modify, delete).
3.  **Construct** switch cases based on trigger operation codes.
4.  **Resolve** data conflicts using master override policies.
5.  **Propagate** hard deletions across relational databases and REST APIs.

---

### 1. Advanced Data Synchronization Topologies

A multi-system synchronization pipeline coordinates updates across distinct technologies:

```mermaid
graph TD
    subgraph CRM Layer
        A["Microsoft Dataverse: Customer Info Table"] -->|Trigger: Change Event| B["Power Automate Cloud Flow"]
    end
    subgraph Legacy Database Layer
        B -->|Action: SharePoint Upsert/Delete| C["SharePoint Online: CustomerMasterList"]
    end
    subgraph SaaS API Layer
        B -->|Action: REST POST/PUT/DELETE| D["External Billing API"]
    end
```

In this model:
*   **Microsoft Dataverse** acts as the primary master system (source of truth).
*   **SharePoint Online** functions as the local legacy ledger.
*   **External API** manages live billing profiles.

---

### 2. Microsoft Dataverse Triggers & Metadata

Dataverse is a cloud-based data platform. It exposes native event-driven triggers:
*   **Trigger Event:** **When a row is added, modified or deleted** (Common Data Service connector).
*   **Scope:** Set to **Organization** to capture changes made by any user or integrated application.
*   **Dynamic SDK Message:** The trigger outputs an operation status parameter `SdkMessage` representing the exact modification type: `Create`, `Update`, or `Delete`. This token allows a single flow to handle all data lifecycles.

---

### 3. Switch Logic Operational Branching

Rather than building separate flows for insertions, edits, and deletions, trainees use a **Switch** card to evaluate the trigger's `SdkMessage` output:

```
                  [ Trigger Event ]
                          |
                          v
                 [ Switch: SdkMessage ]
                          |
        +-----------------+-----------------+
        |                                   |
   [ "Create" or "Update" ]             [ "Delete" ]
        |                                   |
  SharePoint/API Upserts                      SharePoint/API Deletes
```

This single-flow design simplifies deployment, centralizes error logging, and reduces the number of active trigger runs.

---

### 4. Cross-Platform Schema Mapping

Data objects require field translation before transmission to downstream targets:

| Dataverse Entity Column | SharePoint Online Table Column | External API Parameter |
| :--- | :--- | :--- |
| `crxxx_customerid` (Text PK) | `CustomerID` (VARCHAR PK) | `id` (Integer/String) |
| `crxxx_fullname` (Text) | `FullName` (VARCHAR) | `name` (String) |
| `crxxx_email` (Text) | `EmailAddress` (VARCHAR) | `email` (String) |

---

### 5. Conflict Resolution: Master Override Policy

When syncing data, conflicts occur if data changes in target systems. 
*   **Master Override:** This workflow establishes Dataverse as the master source of truth. If fields differ during a synchronization run, the flow overwrites target records with the values from Dataverse.

---

### 6. Deletion Propagation

Unlike updates, deletions cannot rely on simple field mapping because the source row no longer exists.
*   **Replicating Deletes:** When a customer is deleted in Dataverse, the trigger catches the event. The flow extracts the unique identifier, executes SharePoint **Delete row (V2)**, and sends an HTTP **DELETE** request to Atlassian or billing API endpoints, removing the customer from all systems.

---

### 7. References
*   [Dataverse connector trigger: When a row is added, modified or deleted](https://learn.microsoft.com/en-us/connectors/commondataserviceforapps/#when-a-row-is-added,-modified-or-deleted)
*   [SharePoint Online connector Reference](https://learn.microsoft.com/en-us/connectors/sharepoint/)
*   [HTTP API Web Connector Reference Details](https://learn.microsoft.com/en-us/connectors/http/)
*   [How to manage run-after exception settings](https://learn.microsoft.com/en-us/power-automate/error-handling#configure-run-after)
