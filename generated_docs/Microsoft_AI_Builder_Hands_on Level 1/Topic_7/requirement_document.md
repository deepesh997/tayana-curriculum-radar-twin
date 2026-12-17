# Requirement Document: Microsoft AI Builder Hands-On Course
## Topic 7: Object Detection for Inventory Management

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 7 - Object Detection for Inventory Management |
| **Course** | Microsoft AI Builder Hands-on for Power Automate - Level 1 |
| **Target Audience** | Business Automation Engineer / Citizen Developer / Functional Consultant |
| **Version** | 1.0 |
| **Status** | Approved |
| **Release Date** | September 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
Train, evaluate, publish, and integrate an **Object Detection Model** in AI Builder to recognize, count, and localize warehouse inventory stock items from inspection photographs. Construct a Power Automate flow that monitors image uploads, calls the **Detect objects in images** action, iterates over detected items, and writes inventory counts into Microsoft Dataverse.

#### 2.2 Learning Scope
* **In Scope:**
  * Understanding computer vision: Object Detection vs. Image Classification.
  * Setting up an object domain: `Retail Products` or `Warehouse Inventory`.
  * Defining target object tags (e.g., `StandardPallet`, `SafetyHelmet`, `Forklift`).
  * Uploading a training set of at least 15 sample images per object tag.
  * Tagging bounding boxes around items across all images in the AI Builder studio.
  * Training, inspecting Mean Average Precision (mAP) score (Target: $\ge 75\%$), and publishing.
  * Building an automated cloud flow using **Detect objects in images**.
  * Parsing the `detectedObjects` array to calculate item counts and persist to Dataverse.
* **Out of Scope:**
  * Real-time RTSP video stream edge deployment.

---

### 3. Prerequisites
* Power Platform Developer sandbox with Dataverse.
* Set of at least 15–20 photographs showing warehouse or retail items in varying angles and lighting.
* AI Builder capacity credits.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Business Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-701** | Visual Inventory Auditing | Manual counting of warehouse inventory shelves is slow and subject to counting discrepancies. | Critical |
| **BRD-702** | Automated Stock Logging | The system must calculate the total count of recognized items in a photo and record the count in Dataverse. | High |
| **BRD-703** | Visual Quality & Safety Assurance | Detect missing equipment or safety gear (PPE) from site inspection photos. | Medium |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-701** | Bounding Box Localizer | Visual tagging tool allows precise rectangular boundary mapping around target items. | High |
| **PRD-702** | Dynamic Object Array Output | Returns array of detected items containing tag name, confidence float, and coordinate bounding boxes. | High |
| **PRD-703** | Automated Inventory Aggregation | Computes total count of specific items (e.g., `Count(HardHat)`) in flow logic. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements
* **FR-701:** Custom model trained as an **Object Detection Model** named `Warehouse Stock Detector`.
* **FR-702:** Flow shall trigger when a photo is uploaded to SharePoint folder `/InventoryPhotos/`.
* **FR-703:** Flow shall retrieve file content bytes and invoke **Detect objects in images**.
* **FR-704:** Flow shall loop through `detectedObjects` and insert records into Dataverse table `cr001_InventoryAuditLogs`.

#### 6.2 Non-Functional Requirements
* **NFR-701 (mAP Precision):** Model Mean Average Precision must be graded *Fair or Great* ($\ge 75\%$).
* **NFR-702 (Image Formats):** Model must process `.jpg`, `.jpeg`, and `.png` files up to 6 MB.