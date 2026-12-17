# Requirement Document: Microsoft AI Builder Level 2
## Topic 2: AI-Based Contract Management System

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 2 - AI-Based Contract Management System |
| **Course** | Microsoft AI Builder Hands-on for Power Automate - Level 2 |
| **Target Audience** | Business Automation Engineer / Citizen Developer / Functional Consultant |
| **Version** | 2.0 |
| **Status** | Approved |
| **Release Date** | September 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
Build an intermediate **Contract Lifecycle Automation Solution** that processes legal agreements and Master Services Agreements (MSAs) uploaded to SharePoint Online, extracts structured entities (`Counterparty`, `Signatory`, `EffectiveDate`, `TerminationDate`, `ContractValue`, `GoverningLaw`) using **AI Builder Entity Extraction**, evaluates mandatory compliance clauses using **Key Phrase Generation**, populates a searchable Dataverse legal repository, and automatically routes contracts exceeding liability thresholds ($> \$50,000$) to corporate legal counsel via **Power Automate Approvals**.

#### 2.2 Learning Scope
* **In Scope:**
  * Monitoring SharePoint document library `/LegalContracts/Intake/`.
  * Extracting textual entities using AI Builder **Extract entities from text with the prebuilt model**.
  * Summarizing contractual scope using AI Builder **Generate key phrases**.
  * Isolating specific entity types (`DateTime`, `Organization`, `Money`) via Power Automate Filter Array.
  * Validating presence of mandatory compliance clauses (e.g., Indemnification, Confidentiality).
  * Persisting metadata into Microsoft Dataverse table `cr001_ContractRegistry`.
  * Routing contracts $> \$50,000$ to Legal Counsel using Power Automate Approvals.
  * Relocating approved contracts to `/LegalContracts/Executed/`.
* **Out of Scope:**
  * Advanced digital cryptographic signature stamping (e.g., DocuSign API integration).

---

### 3. Prerequisites
* Power Platform Developer sandbox with Microsoft Dataverse provisioned.
* SharePoint Online site with document libraries: `/LegalContracts/Intake/` and `/LegalContracts/Executed/`.
* Sample Word or PDF contracts.
* AI Builder capacity credits.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Business Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-201** | Automated Contract Intelligence | Manual reading of 40-page agreements causes deal friction and introduces missed renewal risks. | Critical |
| **BRD-202** | Compliance Risk Mitigation | Contracts missing mandatory confidentiality or indemnity clauses must be flagged prior to signature. | High |
| **BRD-203** | High-Liability Governance | Any agreement exceeding $50,000 in liability requires formal legal review and sign-off. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-201** | Universal Entity Extraction | Automatically extracts counterparty organizations, dates, signatories, and dollar values. | High |
| **PRD-202** | Mandatory Clause Validator | Evaluates key phrases to verify presence of required corporate legal protections. | High |
| **PRD-203** | Legal Triage Routing | Triggers approval requests directly to assigned legal counsel based on contract value. | Medium |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements
* **FR-201:** Flow triggers when a contract PDF/Word file is added to `/LegalContracts/Intake/`.
* **FR-202:** Extract document text and invoke AI Builder *Extract entities from text with the prebuilt model*.
* **FR-203:** Invoke AI Builder *Generate key phrases*.
* **FR-204:** Filter arrays for `Organization` and `DateTime` entities.
* **FR-205:** Condition: If `ContractValue > 50000`:
  * Trigger Power Automate *Start and wait for an approval* to Legal Counsel.
* **FR-206:** Create/Update Dataverse row in `cr001_ContractRegistry` and move file to `/LegalContracts/Executed/`.

#### 6.2 Non-Functional Requirements
* **NFR-201 (Security):** Action security must enforce *Secure Inputs* and *Secure Outputs* to protect contractual PII.
* **NFR-202 (Accuracy):** Entity extraction confidence must exceed $0.80$ on standard business contracts.