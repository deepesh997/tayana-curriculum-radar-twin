# Lesson 7: Build a Database Synchronization Engine
## Concept Guide • Level 2 Topic 7: Build a Database Synchronization Engine

---

### Overview

Enterprise networks require data modifications made in CRM platforms (like Microsoft Dataverse) to propagate to local legacy systems (like SharePoint Online), and vice versa. **Bidirectional Database Synchronization** is the process of synchronizing changes between two databases. Setting up bidirectional flows introduces integration challenges, specifically **Infinite Loop Cascades** and **Data Modification Conflicts**.

This concept guide details bidirectional designs, loop prevention checks, conflict resolution timestamp rules, and multi-flow solution packaging.

#### Learning Objectives
By the end of this guide, trainees will be able to:
1.  **Differentiate** between unidirectional data updates and bidirectional database synchronization.
2.  **Resolve** infinite loop sync loops utilizing origin source tracking flags.
3.  **Construct** conflict resolution rules comparing modification timestamps (last-write-wins).
4.  **Deploy** coordinated cloud flows within Solution packages.
5.  **Audit** data transactions using OneDrive exception rollbacks.

---

### 1. Bidirectional Data Synchronization Topologies

Bidirectional database synchronization replicates changes between two separate database layers:

```mermaid
graph LR
    subgraph CRM Data Layer
        A["Dataverse Table: crxxx_ProductCatalog"]
    end
    subgraph Operational Inventory Layer
        B["SharePoint Online Table: ProductCatalog_MasterList"]
    end
    A -->|Flow A: Trigger on Dataverse change| B
    B -->|Flow B: Scheduled OData sweep| A
```

In this model:
*   Changes made by users in Dataverse write to SharePoint Online via **Flow A**.
*   Changes made in SharePoint Online are swept and written back to Dataverse via **Flow B**.

---

### 2. The Infinite Loop (Echo Update) Problem

Without loop prevention gates, bidirectional sync systems create an infinite execution loop:

```
[ Dataverse Change ] ---> [ Flow A runs ] ---> [ Updates SharePoint Online ]
                                                     |
                                                     v
[ Flow B runs ] <--- [ SharePoint Change triggers ] <-------+
      |
      v
[ Updates Dataverse ] ---> [ Flow A triggers again... ] (Infinite Loop!)
```

#### Loop Prevention Gates
To prevent infinite loops, the system tracks the origin of each modification using a **SyncSource** field in both tables (values: `'SharePoint'` or `'Dataverse'`).
*   **Flow A Gate:** If Flow A triggers and detects that `crxxx_syncsource` equals `'SharePoint'`, it knows this change was written by the sync engine itself. The flow terminates early.
*   **Flow B Gate:** When Flow B queries SharePoint Online, it excludes rows where `SyncSource` equals `'Dataverse'`.

---

### 3. Last-Write-Wins Conflict Resolution Rules

Conflicts occur if a product record is updated in both systems at the same time:
*   **Last-Write-Wins (LWW) Policy:** The flow compares the modification timestamps of the conflicting records:
    `formatDateTime(SharePointModified, 'yyyyMMddHHmmss') gt formatDateTime(DataverseModified, 'yyyyMMddHHmmss')`
*   The record with the most recent timestamp wins, overwriting the older record in the other system.

---

### 4. Coordinated Dual-Flow Architecture

Trainees package this engine into a single **Microsoft Power Platform Solution**. Using a Solution is a best practice for enterprise integrations, enabling:
*   Shared Connection References.
*   Centralized environment variables.
*   Coordinated export and deployment of both flows as a single application.

---

### 5. References
*   [Dataverse connector trigger: When a row is added, modified or deleted](https://learn.microsoft.com/en-us/connectors/commondataserviceforapps/#when-a-row-is-added,-modified-or-deleted)
*   [SharePoint Online OData Filter Reference Guide](https://learn.microsoft.com/en-us/connectors/sharepoint/)
*   [Recurrence Timer Triggers in Power Automate](https://learn.microsoft.com/en-us/power-automate/recurrence-trigger)
*   [Configure exception catch run-after guides](https://learn.microsoft.com/en-us/power-automate/error-handling#configure-run-after)
