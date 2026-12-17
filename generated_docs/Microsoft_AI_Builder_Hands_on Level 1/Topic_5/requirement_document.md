# Requirement Document: Microsoft AI Builder Hands-On Course
## Topic 5: Extract Business Information from Text

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 5 - Extract Business Information from Text |
| **Course** | Microsoft AI Builder Hands-on for Power Automate - Level 1 |
| **Target Audience** | Business Automation Engineer / Citizen Developer / Functional Consultant |
| **Version** | 1.0 |
| **Status** | Approved |
| **Release Date** | September 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
Build an automated business information extraction pipeline that parses unstructured corporate contracts and customer agreements, extracts key entities (`PersonName`, `OrganizationName`, `DateTime`, `Location`, `MonetaryAmount`), generates salient key phrases, and inserts structured records into Microsoft Dataverse.

#### 2.2 Learning Scope
* **In Scope:**
  * Utilizing the prebuilt **Extract entities from text with the prebuilt model** action.
  * Utilizing the **Generate key phrases** action to summarize core contract themes.
  * Parsing JSON array outputs (`Entities`) using Power Automate expressions and array filters.
  * Inserting extracted entity values into a Dataverse `ContractMetadata` table.
  * Implementing confidence score guardrails ($> 0.80$) before database commitment.
  * Masking customer names and financial amounts in execution logs via Secure Outputs.
* **Out of Scope:**
  * OCR image extraction from scanned physical paper (covered in Topics 2 and 3).

---

### 3. Prerequisites
* Power Platform sandbox environment with Dataverse.
* Sample unstructured contract text files or customer correspondence emails.
* AI Builder capacity credits.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Business Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-501** | Unstructured Contract Mining | Legal agreements are submitted as free-form text. Manual extraction of expiration dates, liability caps, and counter-parties is error-prone. | Critical |
| **BRD-502** | Automated Compliance Tracking | Key execution dates and monetary values must be indexed into Dataverse to trigger automated renewal reminders. | High |
| **BRD-503** | Entity Security & PII Masking | Extracted personal names and monetary values must be masked in Power Automate run histories to comply with privacy laws. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-501** | Multi-Entity Token Extraction | Extracts standard business entities without requiring manual regex pattern matching. | High |
| **PRD-502** | Dynamic Entity Filtering | Filter and isolate specific entity types (`DateTime`, `Organization`, `Money`) from returned JSON arrays. | High |
| **PRD-503** | Key Phrase Summarization | Generates quick executive summaries of contract subjects for rapid triage. | Medium |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements
* **FR-501:** Flow shall trigger when a new text/Word agreement arrives via email or SharePoint folder.
* **FR-502:** The flow shall invoke AI Builder *Extract entities from text with the prebuilt model*.
* **FR-503:** The flow shall invoke AI Builder *Generate key phrases*.
* **FR-504:** An array filter shall isolate entities where `type = 'DateTime'` and `type = 'Organization'`.
* **FR-505:** Extracted entities shall be committed to Dataverse table `cr001_ContractMetadata`.

#### 6.2 Non-Functional Requirements
* **NFR-501 (Extraction Accuracy):** Entity extraction confidence must exceed $0.80$ on standard English business text.
* **NFR-502 (Security):** Flow settings must enforce *Secure Inputs* and *Secure Outputs* on all AI Builder actions.