# Requirement Document: Microsoft AI Builder Level 2
## Topic 7: Warehouse Inventory Verification System

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 7 - Warehouse Inventory Verification System |
| **Course** | Microsoft AI Builder Hands-on for Power Automate - Level 2 |
| **Target Audience** | Business Automation Engineer / Citizen Developer / Functional Consultant |
| **Version** | 2.0 |
| **Status** | Approved |
| **Release Date** | September 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
Build an intermediate **Computer Vision Inventory Auditing Solution** that inspects warehouse shelf photographs uploaded from mobile devices or SharePoint, executes a custom **AI Builder Object Detection model** to recognize and count localized inventory stock units, queries Microsoft Dataverse for expected inventory levels, calculates stock variances, logs discrepancy records in Dataverse, and automatically alerts warehouse supervisors via **Microsoft Teams** with an interactive discrepancy report card.

#### 2.2 Learning Scope
* **In Scope:**
  * Monitoring SharePoint document library `/WarehouseAudit/ShelfPhotos/`.
  * Invoking AI Builder **Detect objects in images** using custom model `Warehouse Stock Detector`.
  * Filtering detected bounding boxes for specific inventory tags (e.g., `StandardPallet`, `IndustrialCrate`).
  * Calculating total detected count using the Power Automate `length()` expression.
  * Querying Dataverse table `cr001_WarehouseStockRegister` to retrieve current expected inventory numbers.
  * Computing discrepancy variance: `Variance = DetectedCount - ExpectedCount`.
  * Recording audit ledger rows in Dataverse table `cr001_InventoryDiscrepancyLog`.
  * Dispatching discrepancy alert cards to Teams `#Warehouse-Supervisors` when `Variance != 0`.
* **Out of Scope:**
  * Real-time edge camera video stream RTSP frame rate processing.

---

### 3. Prerequisites
* Power Platform Developer sandbox with Microsoft Dataverse.
* Custom trained Object Detection model (`Warehouse Stock Detector`) from Level 1 Topic 7.
* SharePoint Online library `/WarehouseAudit/ShelfPhotos/`.
* AI Builder capacity credits.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Business Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-701** | Visual Stock Auditing | Manual cycle counting takes hours and introduces human counting errors. Visual AI provides instant verification. | Critical |
| **BRD-702** | Discrepancy Reconciliation | The system must compare physical image counts against digital ERP records to detect shrink or misplacement. | Critical |
| **BRD-703** | Supervisor Escalation | Any variance between expected and detected stock must immediately trigger a Teams investigation alert. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-701** | Accurate Object Localizer | Recognizes and counts multiple discrete pallets or crates within a single wide-angle photo. | High |
| **PRD-702** | Automated Discrepancy Math | Computes variance without requiring manual arithmetic from warehouse operators. | High |
| **PRD-703** | Rich Adaptive Alert Card | Displays audit photo thumbnail, detected units, expected units, and net variance directly in Teams. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements
* **FR-701:** Trigger on photo creation in SharePoint `/WarehouseAudit/ShelfPhotos/`.
* **FR-702:** Action AI Builder *Detect objects in images* parses image bytes.
* **FR-703:** Filter array isolates objects where `displayName == 'StandardPallet'`.
* **FR-704:** Calculate detected quantity: `length(body('Filter_Pallets'))`.
* **FR-705:** Query Dataverse `cr001_WarehouseStockRegister` for expected quantity.
* **FR-706:** If `DetectedCount != ExpectedCount`:
  * Insert row in Dataverse `cr001_InventoryDiscrepancyLog` (Status: `Discrepancy Flagged`).
  * Post alert card to Microsoft Teams `#Warehouse-Supervisors`.

#### 6.2 Non-Functional Requirements
* **NFR-701 (Detection Accuracy):** Object detection Mean Average Precision must exceed $75\%$.
* **NFR-702 (Security):** Secure Inputs and Outputs enabled to protect proprietary supply chain images.