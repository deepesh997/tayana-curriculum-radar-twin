# Implementation Plan: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 13: Build an AI-Powered Document Information Extraction Workflow

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Implementation Plan: Level 2 - Topic 13 - Build an AI-Powered Document Information Extraction Workflow |
| **Course** | Microsoft Power Automate Hands-on - Level 2 (Intermediate) |
| **Target Audience** | Business Analyst / Automation Engineer / Power Platform Developer / Integration Engineer |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | July 28, 2026 |

---

### 2. Overview

This implementation plan provides step-by-step instructions for building an **AI-Powered Document Information Extraction Workflow** using Microsoft Power Automate and **AI Builder**. The pipeline triggers on a new file upload to a SharePoint document library, uses the pre-built **Invoice Processing** model to extract structured fields, validates confidence and business rules, and routes results to the appropriate SharePoint list — automatically registering valid invoices and queuing uncertain documents for human review.

**Flow Summary:**

| Step | Action | Outcome |
| :--- | :--- | :--- |
| 1 | File uploaded to `InvoiceUploads` | Flow triggers |
| 2 | Get file content | Binary PDF retrieved |
| 3 | AI Builder extracts invoice fields | Structured data + confidence score |
| 4 | Confidence ≥ 0.80? + Business rules pass? | Routing decision |
| 5a | Yes → Insert to `InvoiceRegistry` + Email | Invoice registered |
| 5b | No → Insert to `DocumentReviewQueue` | Human review flagged |

---

### 3. Pre-Implementation Setup

#### Step 1: Create the SharePoint Document Library
1.  Open your developer SharePoint site at `https://yourtenant.sharepoint.com/sites/dev`.
2.  Click **New → Document library**.
3.  Name it `InvoiceUploads`. Click **Create**.
4.  No additional column configuration is needed — this is a standard file library.

#### Step 2: Create the InvoiceRegistry SharePoint List
1.  On the same SharePoint site, click **New → List → Blank List**.
2.  Name it `InvoiceRegistry`. Click **Create**.
3.  Add the following columns:

| Column Name | Column Type | Settings |
| :--- | :--- | :--- |
| `Title` | Single line of text | Default — relabel to `Invoice Number` |
| `InvoiceDate` | Date and Time | Include time: No |
| `VendorName` | Single line of text | — |
| `SubTotal` | Number | Decimal places: 2 |
| `TotalTax` | Number | Decimal places: 2 |
| `AmountDue` | Number | Decimal places: 2 |
| `ConfidenceScore` | Number | Decimal places: 4 |
| `FileName` | Single line of text | — |
| `ProcessedTime` | Date and Time | Include time: Yes |

4.  Click **Save** after each column.

#### Step 3: Create the DocumentReviewQueue SharePoint List
1.  Click **New → List → Blank List**. Name it `DocumentReviewQueue`. Click **Create**.
2.  Add the following columns:

| Column Name | Column Type | Settings |
| :--- | :--- | :--- |
| `Title` | Single line of text | Default — used for file name |
| `Reason` | Multiple lines of text | — |
| `ConfidenceScore` | Number | Decimal places: 4 |
| `UploadedTime` | Date and Time | Include time: Yes |
| `ReviewStatus` | Choice | Choices: `Pending`, `Reviewed`, `Rejected`; Default: `Pending` |

3.  Click **Save** after each column.

#### Step 4: Verify AI Builder Access
1.  Open Power Automate at [https://make.powerautomate.com](https://make.powerautomate.com).
2.  In the left navigation, click **AI hub** (or **AI Builder**).
3.  Click **Models** → search for **Invoice Processing** in the pre-built models list.
4.  Confirm the model status shows **Ready**.
5.  If prompted about credits, note your available credit balance. Ensure at least **10 AI Builder credits** are available for testing.

#### Step 5: Prepare a Sample Invoice PDF
1.  Download a sample invoice PDF from the internet or create one using a free invoice generator (e.g., `https://invoice-generator.com`).
2.  Ensure the invoice clearly contains: Invoice Number, Date, Vendor Name, and a Total Amount.
3.  Save the file locally as `sample_invoice_001.pdf`.

---

### 4. Build the Flow

#### Step 6: Create the Cloud Flow
1.  In Power Automate, click **Create → Automated cloud flow**.
2.  Set **Flow name**: `AI Invoice Extraction Pipeline`.
3.  In **Choose your flow's trigger**, search for **SharePoint** and select **When a file is created (properties only)**.
4.  Click **Create**.

---

#### Step 7: Configure the SharePoint Trigger
1.  Click on the **When a file is created (properties only)** trigger card.
2.  Configure:
    *   **Site Address**: Select your developer SharePoint site.
    *   **Library Name**: `InvoiceUploads`
3.  Rename the trigger to `New Invoice Uploaded`.

---

#### Step 8: Get File Content
1.  Click **+ New step**.
2.  Search for **SharePoint** → select **Get file content**.
3.  Configure:
    *   **Site Address**: Select your developer SharePoint site.
    *   **File Identifier**: Go to **Dynamic content** → select `Identifier` (from the `New Invoice Uploaded` trigger).
4.  Rename the action to `Get Invoice File Content`.

> **Note**: The `Identifier` dynamic content token provides the internal SharePoint file reference that the Get file content action requires. Do NOT use the file name — use the Identifier.

---

#### Step 9: Add the AI Builder Extraction Action
1.  Click **+ New step**.
2.  Search for **AI Builder** → select **Extract information from documents**.

    > If you see a premium connector prompt, confirm you have AI Builder credits. Click **Continue**.

3.  Configure:
    *   **AI model**: Select **Invoice Processing** from the dropdown list.
    *   **Form type**: Select `PDF Document`.
    *   **Form**: Go to **Dynamic content** → select `File Content` (from `Get Invoice File Content`).
4.  Rename the action to `Extract Invoice Data`.

> **Important**: The action may take 15–45 seconds to complete during testing — this is normal for AI model inference. Do NOT reduce the flow timeout below 2 minutes.

---

#### Step 10: Add the Confidence Score Condition
1.  Click **+ New step** → **Condition** (Control connector).
2.  Configure the condition:
    *   **Left side**: Click in the field → go to **Expression** tab → enter:
        ```
        outputs('Extract_Invoice_Data')?['body/responsev2/predictionOutput/invoices/0/confidence']
        ```
        Click **OK**.
    *   **Operator**: `is greater than or equal to`
    *   **Right side**: `0.8`
3.  Rename to `Check Confidence Score`.

> **Note**: Replace `Extract_Invoice_Data` with the exact internal action name if Power Automate uses a different internal ID (check the action name in the designer — spaces become underscores).

---

#### Step 11: Add Business Rule Validation (Inside "If Yes" Branch)

The "If Yes" branch handles high-confidence extractions. Add a nested condition to validate business rules:

1.  Inside the **If Yes** branch of `Check Confidence Score`, click **Add an action** → **Condition**.
2.  Configure:
    *   **Left side**: Expression →
        ```
        and(not(empty(outputs('Extract_Invoice_Data')?['body/responsev2/predictionOutput/invoices/0/fields/InvoiceId/valueString'])), greater(float(coalesce(outputs('Extract_Invoice_Data')?['body/responsev2/predictionOutput/invoices/0/fields/AmountDue/value'], '0')), 0))
        ```
        Click **OK**.
    *   **Operator**: `is equal to`
    *   **Right side**: Expression → `true`
3.  Rename to `Validate Business Rules`.

---

#### Step 12: Insert to InvoiceRegistry (Business Rules Pass — Nested "If Yes")

1.  Inside the **If Yes** branch of `Validate Business Rules`, add **SharePoint → Create item**.
2.  Configure:
    *   **Site Address**: Your developer SharePoint site.
    *   **List Name**: `InvoiceRegistry`
    *   **Title** (Invoice Number): Expression →
        `outputs('Extract_Invoice_Data')?['body/responsev2/predictionOutput/invoices/0/fields/InvoiceId/valueString']`
    *   **InvoiceDate**: Expression →
        `outputs('Extract_Invoice_Data')?['body/responsev2/predictionOutput/invoices/0/fields/InvoiceDate/valueDate']`
    *   **VendorName**: Expression →
        `outputs('Extract_Invoice_Data')?['body/responsev2/predictionOutput/invoices/0/fields/VendorName/valueString']`
    *   **SubTotal**: Expression →
        `float(coalesce(outputs('Extract_Invoice_Data')?['body/responsev2/predictionOutput/invoices/0/fields/SubTotal/value'], '0'))`
    *   **TotalTax**: Expression →
        `float(coalesce(outputs('Extract_Invoice_Data')?['body/responsev2/predictionOutput/invoices/0/fields/TotalTax/value'], '0'))`
    *   **AmountDue**: Expression →
        `float(coalesce(outputs('Extract_Invoice_Data')?['body/responsev2/predictionOutput/invoices/0/fields/AmountDue/value'], '0'))`
    *   **ConfidenceScore**: Expression →
        `outputs('Extract_Invoice_Data')?['body/responsev2/predictionOutput/invoices/0/confidence']`
    *   **FileName**: Dynamic content → `Name` (from `New Invoice Uploaded` trigger).
    *   **ProcessedTime**: Expression → `utcNow()`
3.  Rename to `Register Invoice`.

---

#### Step 13: Send Finance Notification (After Registry Insert)

1.  Inside the **If Yes** branch of `Validate Business Rules`, after `Register Invoice`, add **Send an email (V2)**.
2.  Configure:
    *   **To**: Your M365 email address (representing the finance team).
    *   **Subject**: Expression →
        `concat('Invoice Registered: ', outputs('Extract_Invoice_Data')?['body/responsev2/predictionOutput/invoices/0/fields/InvoiceId/valueString'])`
    *   **Body**:
        ```
        Invoice successfully extracted and registered.

        Invoice Number: [InvoiceId]
        Vendor: [VendorName]
        Amount Due: [AmountDue]
        File Name: [FileName]
        Processed At: [utcNow()]
        ```
        Insert each value via **Expression** or **Dynamic content** referencing the extraction output.
3.  Rename to `Notify Finance Team`.

---

#### Step 14: Route Business Rule Failures to Review Queue (Nested "If No")

1.  Inside the **If No** branch of `Validate Business Rules`, add **SharePoint → Create item**.
2.  Configure:
    *   **List Name**: `DocumentReviewQueue`
    *   **Title**: Dynamic content → `Name` (file name from trigger).
    *   **Reason**: Expression →
        `concat('Business rule failure: Invoice ID empty or AmountDue is zero/negative. File: ', triggerOutputs()?['body/Name'])`
    *   **ConfidenceScore**: Expression →
        `outputs('Extract_Invoice_Data')?['body/responsev2/predictionOutput/invoices/0/confidence']`
    *   **UploadedTime**: Expression → `utcNow()`
    *   **ReviewStatus Value**: `Pending`
3.  Rename to `Queue Rule Failure`.

---

#### Step 15: Route Low-Confidence Documents to Review Queue ("If No" of Confidence Check)

1.  Inside the **If No** branch of `Check Confidence Score`, add **SharePoint → Create item**.
2.  Configure:
    *   **List Name**: `DocumentReviewQueue`
    *   **Title**: Dynamic content → `Name` (file name).
    *   **Reason**: Expression →
        `concat('Low confidence score: ', string(outputs('Extract_Invoice_Data')?['body/responsev2/predictionOutput/invoices/0/confidence']), '. Manual review required.')`
    *   **ConfidenceScore**: Expression →
        `outputs('Extract_Invoice_Data')?['body/responsev2/predictionOutput/invoices/0/confidence']`
    *   **UploadedTime**: Expression → `utcNow()`
    *   **ReviewStatus Value**: `Pending`
3.  Rename to `Queue Low Confidence`.

---

#### Step 16: Handle AI Builder Action Failure (Configure Run-After)

1.  Click **+ New step** after the `Check Confidence Score` Condition block (at the flow's top level — outside both branches).
2.  Add **SharePoint → Create item**.
3.  Click `...` on this action → **Configure run-after**.
4.  In the panel:
    *   **Uncheck** `is successful`.
    *   **Check** `has failed` and `has timed out`.
    *   Click **Done**.
5.  Configure:
    *   **List Name**: `DocumentReviewQueue`
    *   **Title**: Dynamic content → `Name` (file name).
    *   **Reason**: `AI Builder extraction failed. The document may be in an unsupported format or the service encountered an error. Please re-upload or review manually.`
    *   **UploadedTime**: Expression → `utcNow()`
    *   **ReviewStatus Value**: `Pending`
6.  Rename to `Queue AI Failure`.

---

#### Step 17: Save and Test the Flow

1.  Click **Save** in the top-right corner.
2.  Navigate to the SharePoint `InvoiceUploads` library.
3.  Click **Upload → Files** and upload the `sample_invoice_001.pdf` prepared in Step 5.
4.  Return to Power Automate → **My flows** → `AI Invoice Extraction Pipeline` → **Run history**.
5.  Wait up to 2 minutes and click on the latest run to monitor progress.
6.  Verify:
    *   `Extract Invoice Data` action: **Succeeded**.
    *   `Check Confidence Score`: **Yes** branch executed (if document quality is good).
    *   `Validate Business Rules`: **Yes** branch executed.
    *   `Register Invoice`: **Succeeded** — check `InvoiceRegistry` for the new item.
    *   `Notify Finance Team`: **Succeeded** — check email inbox.

---

### 5. Complete Flow Architecture

```
[Trigger: New Invoice Uploaded – SharePoint InvoiceUploads]
  → [Get Invoice File Content]
  → [Extract Invoice Data – AI Builder Invoice Processing]
      │ Succeeded:
      → [Condition: Check Confidence Score ≥ 0.80]
          If Yes (High Confidence):
            → [Condition: Validate Business Rules]
                If Yes (Rules Pass):
                  → [Register Invoice – SP InvoiceRegistry]
                  → [Notify Finance Team – Send email (V2)]
                If No (Rules Fail):
                  → [Queue Rule Failure – SP DocumentReviewQueue]
          If No (Low Confidence):
            → [Queue Low Confidence – SP DocumentReviewQueue]
      │ Failed / Timed Out:
      → [Queue AI Failure – SP DocumentReviewQueue]
          (Configure run-after: Failed + Timed Out)
```

---

### 6. References
*   [AI Builder – Invoice Processing Model](https://learn.microsoft.com/en-us/ai-builder/prebuilt-invoice-processing)
*   [AI Builder – Extract information from documents Action](https://learn.microsoft.com/en-us/ai-builder/form-processing-model-in-flow)
*   [AI Builder Licensing and Credits](https://learn.microsoft.com/en-us/ai-builder/administer-licensing)
*   [SharePoint – When a file is created Trigger](https://learn.microsoft.com/en-us/connectors/sharepointonline/#when-a-file-is-created-(properties-only))
*   [SharePoint – Get file content Action](https://learn.microsoft.com/en-us/connectors/sharepointonline/#get-file-content)
*   [Configure run-after error handling](https://learn.microsoft.com/en-us/power-automate/error-handling#configure-run-after)
