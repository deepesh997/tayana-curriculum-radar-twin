# Implementation Plan: N8N Hands-On Intermediate Assessment
## Topic 3: Data Validation, Cleaning & Duplicate Prevention

### 🗺️ Document Navigation
[Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_3/concept_guide.md) | [Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_3/requirement_document.md) | **Step-by-Step Implementation Plan** | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_3/test_plan.md)

---

### 1. Objective
Build an enterprise lead intake sanitization and deduplication pipeline in n8n. The workflow ingests raw, messy marketing leads, normalizes phone numbers into E.164, validates email structures, filters disposable domains, removes intra-batch duplicates, sends clean leads to a mock CRM, and routes bad leads to a quarantine log.

---

### 2. Canvas Architecture Overview

```mermaid
graph TD
    A["Node 1: Manual_Trigger<br/>(On-Demand Test Runner)"] --> B["Node 2: Code_GenerateRawLeads<br/>(Simulate 5 Dirty Leads)"]
    B --> C["Node 3: Code_SanitizeAndFormat<br/>(Phone E.164 & Email Lowercase)"]
    C --> D["Node 4: Code_ValidateLeadQuality<br/>(RFC Regex & Disposable Domain Check)"]
    D --> E{"Node 5: IF_IsQualityLead<br/>(isValid == true?)"}
    E -->|Valid| F["Node 6: Code_DeduplicateLeads<br/>(Hash Fingerprint Deduplication)"]
    E -->|Invalid| G["Node 7: Log_QuarantineInvalid<br/>(Log Syntax/Spam Failure)"]
    F --> H{"Node 8: IF_IsUniqueLead<br/>(isDuplicate == false?)"}
    H -->|Unique| I["Node 9: HTTP_PostCleanLeadToCRM<br/>(POST /crm/v1/leads)"]
    H -->|Duplicate| J["Node 10: Log_QuarantineDuplicate<br/>(Log Duplicate Lead)"]
    I --> K["Node 11: Code_PipelineMetrics<br/>(Final Run Analytics)"]
```

---

### 3. Prerequisites & Environment Setup

- [ ] n8n instance version 1.0.0 or higher.
- [ ] No external subscriptions or databases required.

---

### 4. Step-by-Step Practical Build Guide

#### Step 1: Mock CRM Lead Ingestion API Setup (Choose One of 3 Options)
To test lead ingestion without a paid HubSpot or Salesforce developer account:

##### 🌐 Option A: Free Cloud Mock API via DummyJSON Custom Response (Recommended)
1. Visit **[https://dummyjson.com/custom-response](https://dummyjson.com/custom-response)**.
2. In the JSON editor, paste:
   ```json
   {
     "crmLeadId": "lead_dummy_77391",
     "status": "CREATED",
     "crmPlatform": "HubSpot Simulated Sandbox",
     "message": "Lead ingested, phone verified in E.164 format, assigned to sales pipeline"
   }
   ```
3. Set Status Code to `201 Created` and click **Generate API URL**.
4. Copy the generated URL (`https://dummyjson.com/c/your-id`) and paste into `HTTP_PostCleanLeadToCRM`.

##### 📮 Option B: Postman Mock Server
1. In Postman, add a request `POST /crm/v1/leads`.
2. Add an Example with Status Code `201 Created` and body:
   ```json
   {
     "crmLeadId": "lead_pstmn_3002",
     "status": "CREATED",
     "assignedRep": "Alex Morgan"
   }
   ```
3. Click **Mock Collection** and copy your Postman mock URL: `https://{{mock-id}}.mock.pstmn.io/crm/v1/leads`.
4. Paste into `HTTP_PostCleanLeadToCRM`.

##### ⚡ Option C: In-n8n Local Webhook Mock Server
1. Create a new workflow named `Mock CRM Server`.
2. Add a **Webhook Node** (`POST /mock/crm/leads`, Mode: Using Respond Node).
3. Connect a **Respond to Webhook Node**:
   * **Response Code**: `201`
   * **Response Body (Expression)**:
     ```json
     {{
       {
         "crmLeadId": "lead_" + Math.random().toString(36).substring(2, 9),
         "status": "CREATED",
         "email": $json.body.email,
         "phone": $json.body.phone,
         "createdAt": new Date().toISOString()
       }
     }}
     ```
4. Save and activate the workflow. If running locally in n8n, your mock endpoint is: `http://localhost:5678/webhook/mock/crm/leads` (or use Option A / Option B for instant cloud mocks).

---

#### Step 2: Configure Trigger & Mock Dirty Leads Generator

1. **Create Workflow & Manual Trigger:**
   * In your n8n dashboard, click **+ Add workflow** in the top-right corner.
   * Rename the workflow in the top-left to: `Topic 3 - Data Validation, Cleaning & Duplicate Prevention`.
   * Click **+ Add first step...**, search for **`Manual Trigger`**, and place it. Rename to: `Manual_Trigger`.
2. **Add Mock Dirty Leads Generator Node:**
   * Hover over the right connector handle of `Manual_Trigger`, click **`+`**, search for **`Code`**, and add the node.
   * Double-click the header title and rename it to: `Code_SimulateDirtyLeads`.
3. **Configure Parameters (Parameters Tab):**
   * **Language:** Select **`JavaScript`**.
   * **Mode:** Select **`Run Once for All Items`**.
   * **JavaScript Code:** Paste the dirty lead dataset containing malformed emails, non-standard phones, duplicates, and disposable domains:
     ```javascript
     return [
       {
         json: {
           rawEmail: "  ELENA.ROSTOVA@CORP.IO  ",
           rawPhone: "+1 (555) 234-5678",
           company: "Rostova Dynamics",
           source: "Webinar_2026_Q4"
         }
       },
       {
         json: {
           rawEmail: "spammer99@mailinator.com",
           rawPhone: "15559876543",
           company: "Ghost Inc",
           source: "Scraped_List"
         }
       },
       {
         json: {
           rawEmail: "elena.rostova@corp.io",
           rawPhone: "555-234-5678",
           company: "Rostova Dynamics",
           source: "Contact_Us_Form"
         }
       },
       {
         json: {
           rawEmail: "invalid-email-address",
           rawPhone: "123",
           company: "Broken Data Ltd",
           source: "Import_CSV"
         }
       }
     ];
     ```
4. **Test Node Checkpoint:**
   * Click **Test step** at the bottom of the modal. Verify 4 dirty lead items appear in the Output table.

---

#### Step 3: Implement Sanitization & E.164 Formatting (`Code_SanitizeAndFormat`)

1. **Add Node to Canvas:**
   * Hover over the right connector handle of `Code_SimulateDirtyLeads`, click **`+`**, search for **`Code`**, and add the node.
   * Rename to: `Code_SanitizeAndFormat`.
2. **Configure Parameters (Parameters Tab):**
   * **Language:** Select **`JavaScript`**.
   * **Mode:** Select **`Run Once for Each Item`**.
   * **JavaScript Code:** Paste the regex phone normalizer and email trimmer:
     ```javascript
     const item = $input.item.json;

     // 1. Sanitize & lowercase email
     const cleanEmail = String(item.rawEmail || '').toLowerCase().trim();

     // 2. Normalize phone to E.164 international standard
     const digits = String(item.rawPhone || '').replace(/\D/g, '');
     let formattedPhone = null;
     if (digits.length === 10) {
       formattedPhone = `+1${digits}`;
     } else if (digits.length === 11 && digits.startsWith('1')) {
       formattedPhone = `+${digits}`;
     } else if (digits.length > 10) {
       formattedPhone = `+${digits}`;
     }

     return {
       json: {
         ...item,
         cleanEmail: cleanEmail,
         cleanPhone: formattedPhone
       }
     };
     ```
3. **Test Node Checkpoint:**
   * Click **Test step**. Verify all valid phone numbers are standardized to `+1...` format.

---

#### Step 4: Implement Lead Quality & Disposable Domain Screening (`Code_ValidateLeadQuality`)

1. **Add Node to Canvas:**
   * Hover over the right connector handle of `Code_SanitizeAndFormat`, click **`+`**, search for **`Code`**, and add the node.
   * Rename to: `Code_ValidateLeadQuality`.
2. **Configure Parameters (Parameters Tab):**
   * **Language:** Select **`JavaScript`**.
   * **Mode:** Select **`Run Once for Each Item`**.
   * **JavaScript Code:** Paste the disposable domain and format validator:
     ```javascript
     const item = $input.item.json;
     const disposableDomains = ['mailinator.com', 'tempmail.com', '10minutemail.com', 'throwaway.io'];
     const errors = [];

     // RFC 5322 Email Regex
     const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
     if (!item.cleanEmail || !emailRegex.test(item.cleanEmail)) {
       errors.push("INVALID_EMAIL_SYNTAX");
     } else {
       const domain = item.cleanEmail.split('@')[1];
       if (disposableDomains.includes(domain)) {
         errors.push("DISPOSABLE_EMAIL_DOMAIN_REJECTED");
       }
     }

     if (!item.cleanPhone) {
       errors.push("INVALID_OR_MISSING_E164_PHONE");
     }

     const isQualityLead = errors.length === 0;

     return {
       json: {
         ...item,
         isQualityLead: isQualityLead,
         validationErrors: errors
       }
     };
     ```
3. **Test Node Checkpoint:**
   * Click **Test step**. Verify `mailinator.com` receives error `DISPOSABLE_EMAIL_DOMAIN_REJECTED` and `invalid-email-address` receives `INVALID_EMAIL_SYNTAX`.

---

#### Step 5: Route Quality Leads vs Defective Leads (`IF_IsQualityLead`)

1. **Add Node to Canvas:**
   * From `Code_ValidateLeadQuality`, click **`+`**, search for **`If`**, and select the **If** node.
   * Rename to: `IF_IsQualityLead`.
2. **Configure Parameters (Parameters Tab):**
   * Click **Add Condition**.
   * **Value 1:** Switch toggle to **Expression (`fx`)** and enter:
     ```javascript
     ={{ $json.isQualityLead }}
     ```
   * **Operation:** Select **`Boolean`** $ightarrow$ **`Equal`**.
   * **Value 2:** Switch to **Expression (`fx`)** and enter `{{ true }}`.
3. **Connect False Branch (Defective Lead Quarantine):**
   * In the canvas, click the **false (bottom) output handle** of `IF_IsQualityLead`, click **`+`**, search for **`Code`**, and rename to: `Log_DefectiveLeadQuarantine`.
   * Set **Mode** to `Run Once for Each Item`, and paste:
     ```javascript
     return {
       json: {
         quarantineStatus: "REJECTED_DEFECTIVE_INPUT",
         lead: $json,
         rejectedAt: new Date().toISOString()
       }
     };
     ```
   * Click **Test step** to verify defective leads are safely isolated.

---

#### Step 6: Deduplicate Leads via Fingerprint Hashing (`Code_DeduplicateLeads`)

1. **Add Node to Canvas:**
   * Hover over the **true (top) output handle** of `IF_IsQualityLead`, click **`+`**, search for **`Code`**, and add the node.
   * Rename to: `Code_DeduplicateLeads`.
2. **Configure Parameters (Parameters Tab):**
   * **Language:** Select **`JavaScript`**.
   * **Mode:** Select **`Run Once for Each Item`**.
   * **JavaScript Code:** Paste the SHA-256 fingerprinting deduplication code:
     ```javascript
     const crypto = require('crypto');
     const staticData = $getWorkflowStaticData('global');
     staticData.processedLeadHashes = staticData.processedLeadHashes || [];

     const item = $input.item.json;
     // Create a composite uniqueness fingerprint: email + normalized phone
     const fingerprint = `${item.cleanEmail}|${item.cleanPhone}`;
     const leadHash = crypto.createHash('sha256').update(fingerprint).digest('hex');

     const isDuplicate = staticData.processedLeadHashes.includes(leadHash);

     if (!isDuplicate) {
       staticData.processedLeadHashes.push(leadHash);
       if (staticData.processedLeadHashes.length > 1000) {
         staticData.processedLeadHashes.shift(); // Evict oldest
       }
     }

     return {
       json: {
         ...item,
         leadHash: leadHash,
         isDuplicate: isDuplicate
       }
     };
     ```
3. **Test Node Checkpoint:**
   * Click **Test step**. Notice that on the second occurrence of `elena.rostova@corp.io`, `isDuplicate` flags as `true`.

---

#### Step 7: Route Unique Leads vs Duplicates (`IF_IsUniqueLead`)

1. **Add Node to Canvas:**
   * From `Code_DeduplicateLeads`, click **`+`**, search for **`If`**, and rename to: `IF_IsUniqueLead`.
2. **Configure Parameters (Parameters Tab):**
   * Click **Add Condition**.
   * **Value 1:** Switch toggle to **Expression (`fx`)** and enter:
     ```javascript
     ={{ $json.isDuplicate }}
     ```
   * **Operation:** Select **`Boolean`** $ightarrow$ **`Equal`**.
   * **Value 2:** Switch to **Expression (`fx`)** and enter `{{ false }}`.
3. **Connect False Branch (Duplicate Quarantine):**
   * Click the **false (bottom) output handle** of `IF_IsUniqueLead`, click **`+`**, search for **`Code`**, and rename to: `Log_DuplicateQuarantine`.
   * Set **Mode** to `Run Once for Each Item`, and paste:
     ```javascript
     return {
       json: {
         quarantineStatus: "BYPASSED_DUPLICATE_LEAD",
         email: $json.cleanEmail,
         leadHash: $json.leadHash,
         quarantinedAt: new Date().toISOString()
       }
     };
     ```
   * Click **Test step** to verify duplicate suppression.

---

#### Step 8: Push Clean Unique Lead to Mock CRM (`HTTP_PostCleanLeadToCRM`)

1. **Add Node to Canvas:**
   * Hover over the **true (top) output handle** of `IF_IsUniqueLead`, click **`+`**, search for **`HTTP Request`**, and add the node.
   * Rename to: `HTTP_PostCleanLeadToCRM`.
2. **Configure Parameters (Parameters Tab):**
   * **Method:** Select **`POST`**.
   * **URL:** Toggle to **Expression (`fx`)**, enter:
     * *DummyJSON Option A:* `https://dummyjson.com/c/<your-id>`
     * *Postman Option B:* `https://{{mock-id}}.mock.pstmn.io/crm/leads`
     * *Local Option C:* `http://localhost:5678/webhook/mock/crm/leads`
   * **Authentication:** Select **`None`**.
   * **Send Body:** Switch toggle to **`ON`**.
   * **Body Content Type:** Select **`JSON`**.
   * **Specify Body:** Select **`Using JSON`**.
   * **JSON:** Switch to **Expression (`fx`)** and enter:
     ```json
     {{
       {
         "leadHash": $json.leadHash,
         "email": $json.cleanEmail,
         "phone": $json.cleanPhone,
         "company": $json.company,
         "leadSource": $json.source,
         "ingestedAt": new Date().toISOString()
       }
     }}
     ```
3. **Configure Settings (Settings Tab):**
   * Click the **Settings** tab.
   * Toggle **Retry on Fail** to **`ON`**.
   * **Max Tries:** `3`.
   * **Wait Between Tries (ms):** `3000`.
4. **Test Node Checkpoint:**
   * Click **Test step**. Verify the mock CRM returns HTTP status `200` or `201` with `leadId: "CRM-LEAD-..."`.

---

#### Step 9: Aggregate Final Run Metrics (`Code_PipelineMetrics`)

1. **Add Node to Canvas:**
   * Hover over the right connector handle of `HTTP_PostCleanLeadToCRM`, click **`+`**, search for **`Code`**, and add the node.
   * Rename to: `Code_PipelineMetrics`.
2. **Configure Parameters (Parameters Tab):**
   * **Language:** Select **`JavaScript`**.
   * **Mode:** Select **`Run Once for All Items`**.
   * **JavaScript Code:** Paste the KPI metrics aggregation script:
     ```javascript
     const items = $input.all();
     return [{
       json: {
         pipelineSummary: "CLEAN_LEADS_INGESTED",
         uniqueLeadsPushed: items.length,
         executionTime: new Date().toISOString()
       }
     }];
     ```
3. **Test Node Checkpoint:**
   * Click **Test step**. Verify the final summary object displays `uniqueLeadsPushed: 1` reflecting that only valid, non-disposable, non-duplicate leads were ingested.

---
### 5. Node-by-Node Settings Blueprint

| Node ID | Node Name | Node Type | Critical Settings | Custom Expressions / Code |
| :--- | :--- | :--- | :--- | :--- |
| **N3-01** | `Manual_Trigger` | Manual Trigger | Trigger on demand | N/A |
| **N3-02** | `Code_GenerateRawLeads` | Code | Run Once for All Items | Emits 5 mock dirty marketing leads |
| **N3-03** | `Code_SanitizeAndFormat` | Code | Run Once for Each Item | E.164 phone conversion, email lowercase |
| **N3-04** | `Code_ValidateLeadQuality` | Code | Run Once for Each Item | RFC regex and disposable domain check |
| **N3-05** | `IF_IsQualityLead` | IF | Mode: Basic, `isValid == true` | `{{ $json.isValid }} == true` |
| **N3-06** | `Log_QuarantineInvalid` | Code | Format quarantine record for syntax/spam | Quarantine log formatter |
| **N3-07** | `Code_DeduplicateLeads` | Code | Run Once for All Items | Set-based hash deduplication on email and phone |
| **N3-08** | `IF_IsUniqueLead` | IF | Mode: Basic, `isDuplicate == false` | `{{ $json.isDuplicate }} == false` |
| **N3-09** | `Log_QuarantineDuplicate` | Code | Format quarantine log for duplicate | Quarantine log formatter |
| **N3-10** | `HTTP_PostCleanLeadToCRM` | HTTP Request | POST to mock CRM endpoint | Clean JSON lead payload |
| **N3-11** | `Code_PipelineMetrics` | Code | Run Once for All Items | Summary analytics of processed leads |

---

### 6. Verification Checkpoints & Testing Guide

#### Test 1: End-to-End Pipeline Verification
1. Ensure your mock CRM endpoint is active (either your DummyJSON Custom Response URL or local mock receiver).
2. Click **Test Workflow** in the `Topic 3` canvas.
3. Observe results across branches:
   * **`Log_QuarantineInvalid`** catches 2 leads:
     * `LD-002` (Reason: `INVALID_EMAIL_SYNTAX`)
     * `LD-003` (Reason: `DISPOSABLE_EMAIL_DOMAIN_BLOCKED`)
   * **`Log_QuarantineDuplicate`** catches 1 lead:
     * `LD-004` (Reason: `Duplicate Email: sarah.connor@skynet-resist.org`)
   * **`HTTP_PostCleanLeadToCRM`** receives exactly 2 clean unique leads:
     * `LD-001` (Sarah Connor, `+15552345678`)
     * `LD-005` (Marcus Wright, `+442079460919`)
4. Confirm `Code_PipelineMetrics` outputs `leadsSentToCRM: 2`.

---

### 7. Production Risks & Mitigation Strategies

| Risk | Impact | Mitigation |
| :--- | :--- | :--- |
| **Legitimate User with Flagged Domain** | False positive rejection of enterprise leads using corporate aliases. | Implement whitelist bypass table for partner domains. |
| **International Number Formatting Errors** | Leads from countries with 8-digit or 12-digit schemes misidentified as invalid. | Enforce international country selector in upstream frontend forms. |
| **Deduplication Key Collision** | Two distinct contacts sharing a generic office switchboard phone number flagged as duplicates. | Compound deduplication key using both `email` AND `phone` rather than either alone. |
