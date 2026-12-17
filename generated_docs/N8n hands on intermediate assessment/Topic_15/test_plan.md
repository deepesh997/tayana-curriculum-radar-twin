# Test Plan: N8N Hands-On Intermediate Assessment
## Topic 15: Production-Ready Business Automation Capstone (Document AI, Multi-System Orchestration & Resilient Rollback)

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_15/requirement_document.md) | [Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_15/implementation_plan.md) | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_15/concept_guide.md) | **Test Plan**

---

### 1. Detailed Test Cases

| Test Case ID | Test Category | Target Node | Input Conditions | Expected Result | Priority |
| :---: | :--- | :--- | :--- | :--- | :---: |
| **TC-001** | Binary PDF Extraction | `Extract_PDF_Contract` | Synthesized binary PDF signed contract | Extracts text stream containing Candidate Name, Role, Department, and Salary. | Critical |
| **TC-002** | Contract Validation | `Transform_ParseContractAndValidate` | Extracted contract text | Returns `isEligible: true`, `isContractSigned: true`, and computes 16-char SHA-256 idempotency key. | Critical |
| **TC-003** | HRIS Provisioning | `HTTP_CreateHRISRecord` | Validated candidate JSON | Dispatches payload to DummyJSON/Postman mock returning employee ID `EMP-88410`. | High |
| **TC-004** | Hardware Batching | `Item_Lists_BatchAssets` | Engineering role with 3 hardware items | Splits array into 3 separate execution items for individual requisition ticketing. | High |
| **TC-005** | Slack Notification | `HTTP_PostSlackWelcome` | Completed provisioning state | Dispatches formatted announcement returning `ok: true`. | Medium |
| **TC-006** | Compensating Rollback | `Error_Trigger` & `Code_ExecuteCompensation` | Downstream network failure in step 11 | Catches error, triggers compensation, logs rollback actions (deactivating Okta account). | Critical |
