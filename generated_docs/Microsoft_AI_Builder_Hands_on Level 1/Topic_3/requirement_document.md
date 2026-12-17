# Requirement Document: Microsoft AI Builder Hands-On Course
## Topic 3: Custom Document Processing Solution

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 3 - Custom Document Processing Solution |
| **Course** | Microsoft AI Builder Hands-on for Power Automate - Level 1 |
| **Target Audience** | Business Automation Engineer / Citizen Developer / Functional Consultant |
| **Version** | 1.0 |
| **Status** | Approved |
| **Release Date** | September 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
Train, evaluate, publish, and operationalize a **Custom Document Processing model** (formerly Form Processing) in AI Builder using a set of 5+ sample proprietary company Purchase Orders (POs). Integrate the published custom model into an automated Power Automate cloud workflow to extract custom header fields and dynamic tabular line items into a Microsoft Dataverse table.

#### 2.2 Learning Scope
* **In Scope:**
  * Choosing the appropriate document type: Structured/Fixed-Template vs. Unstructured/Free-Form.
  * Defining target extraction fields: `PONumber`, `VendorName`, `PODate`, `DeliveryDate`, `TotalAmount`.
  * Defining a dynamic multi-line item table: `POLineItems` (`ItemCode`, `Description`, `Qty`, `Price`, `Total`).
  * Uploading a collection of sample PO documents (at least 5 sample PDFs) to train the model.
  * Tagging bounding boxes on key fields and table column grids across all training documents.
  * Training, evaluating the model accuracy score (Target: $\ge 85\%$), and publishing the model.
  * Constructing a Power Automate flow using the **Process documents** custom action card.
  * Implementing the **Save to AI Builder feed** action to support active learning feedback loops.
* **Out of Scope:**
  * Multi-lingual document translation.
  * Azure Form Recognizer custom Python SDK code.

---

### 3. Prerequisites
* Power Platform sandbox environment with Dataverse database provisioned.
* Minimum of 5 sample PDF Purchase Order documents (consistent layout).
* AI Builder capacity credits.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Business Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-301** | Proprietary Form Automation | Standard prebuilt models fail on proprietary company PO templates with unique schemas and table headers. | Critical |
| **BRD-302** | Structured Dataverse Intake | Extracted PO metadata must be written to custom Dataverse relational tables (`cr001_PurchaseOrders` and `cr001_POLines`). | High |
| **BRD-303** | Continuous Active Learning | Operations teams must be able to push edge-case exception forms back into the AI training queue for continuous accuracy improvement. | Medium |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-301** | Guided Model Training Wizard | Citizen developers can define schemas and visually tag documents using an intuitive point-and-click UI. | High |
| **PRD-302** | Table Grid Extraction | Accurately extracts dynamic line items without hardcoding row coordinates. | High |
| **PRD-303** | Production Flow Invocation | Custom published models appear immediately in the Power Automate model selector dropdown. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements
* **FR-301:** Model shall be trained as a **Structured Document Processing Model** named `Contoso PO Extractor`.
* **FR-302:** Model must extract 5 header fields (`PONumber`, `VendorName`, `PODate`, `DeliveryDate`, `TotalAmount`) and 1 table (`POLineItems`).
* **FR-303:** The cloud flow shall trigger when a new PO file is created in a designated SharePoint folder.
* **FR-304:** Flow shall invoke the action **Process documents** using `Contoso PO Extractor`.
* **FR-305:** Header data shall be inserted into Dataverse table `cr001_PurchaseOrders`.
* **FR-306:** Low-confidence documents ($< 0.80$) shall trigger the **Save to AI Builder feed** action to queue the document for retraining.

#### 6.2 Non-Functional Requirements
* **NFR-301 (Model Accuracy Score):** The trained model evaluation score must be at least $85\%$ before publishing.
* **NFR-302 (Processing Latency):** Extraction must complete in under 8 seconds per document.