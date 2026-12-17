# Test Plan: Microsoft Copilot Studio Hands-On Course (Level 2)
## Topic 2: HR Employee Lifecycle Copilot

---

### 1. Document Control
| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Topic 2 - HR Employee Lifecycle Copilot |
| **Course** | Microsoft Copilot Studio Hands-on – Level 2 |
| **Version** | 2.0 |
| **Status** | Approved |

---

### 2. Test Cases & Verification Matrix

#### Test Case TC-02-01: Identity-Based PTO Balance Lookup
* **Objective:** Verify user email triggers Dataverse lookup and returns exact PTO balance.
* **Steps:**
  1. Open Copilot Studio test canvas.
  2. In conversational prompt, type: `How many vacation days do I have left?`
  3. (If testing without Entra ID SSO, enter test email `sjenkins@contoso.com`).
* **Expected Result:**
  * Bot calls `HR_Lifecycle_Orchestrator_Flow`.
  * Returns `18` days for Sarah Jenkins.

#### Test Case TC-02-02: Generative Answers Grounding over Benefits Handbook
* **Objective:** Verify employee can ask policy questions answered by SharePoint RAG.
* **Steps:**
  1. Type: `What is the annual dental cleaning reimbursement limit?`
* **Expected Result:**
  * Generative answer quotes the exact dollar limit from `Contoso_Benefits_Handbook.txt`.
  * Inline citation links to the handbook in SharePoint.

#### Test Case TC-02-03: Offboarding Task Orchestration
* **Objective:** Verify resignation triggers manager task creation.
* **Steps:**
  1. Type: `I am submitting my departure notice`.
  2. Confirm departure date.
* **Expected Result:**
  * Dataverse status changes to `'Departure Pending'`.
  * Outlook task generated for employee manager.
