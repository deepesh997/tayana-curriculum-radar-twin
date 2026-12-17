# Implementation Plan: Microsoft Copilot Studio Hands-On Course (Level 2)
## Topic 5: Intelligent Document Processing (IDP) Copilot (Step-by-Step Guide)

This comprehensive, step-by-step implementation guide walks you through designing, building, configuring, and verifying an **Intelligent Document Processing (IDP) Copilot** in **Microsoft Copilot Studio**. 

Learners will build an enterprise cognitive accounting agent capable of:
1. Ingesting unstructured PDF/image invoice attachments directly through chat interactions.
2. Executing cognitive optical character recognition (OCR) and key-value pair extraction using the **AI Builder Prebuilt Invoice Processing Model**.
3. Performing automated financial reconciliation via **Workflow Definition Language (WDL)** arithmetic (`Subtotal + Tax == TotalAmount`).
4. Persisting audit records in **Microsoft Dataverse** and dispatching multi-channel manager approvals in **Microsoft Teams**.

---

### Architecture & Orchestration Flow

```mermaid
sequenceDiagram
    autonumber
    actor Employee as Corporate Employee
    participant Copilot as Copilot Studio (IDP Assistant)
    participant Flow as Power Automate (IDP_Invoice_Processor_Flow)
    participant AI as AI Builder (Invoice Processing Model)
    participant Dataverse as Microsoft Dataverse (Corporate Invoices)
    participant Teams as Microsoft Teams (Finance Approvals)

    Employee->>Copilot: "I need to process an invoice from Fabrikam Technologies"
    Copilot->>Employee: "Please attach your invoice document (PDF or PNG) to begin extraction."
    Employee->>Copilot: Uploads Fabrikam_Invoice_1042.pdf
    Copilot->>Flow: Call IDP_Invoice_Processor_Flow(InvoiceFile, UploaderEmail)
    
    Flow->>AI: Extract information from invoices (Prebuilt Model)
    AI-->>Flow: Extracted JSON: { InvoiceId: "INV-1042", Vendor: "Fabrikam", Subtotal: 1200, Tax: 120, Total: 1320 }
    
    Note over Flow: Financial Validation Check<br/>equals(Total, add(Subtotal, Tax)) -> True
    
    Flow->>Dataverse: Add a new row (Corporate Invoices: "Pending Review")
    Flow->>Teams: Post Adaptive Card Approval to Finance Channel
    Flow-->>Copilot: Return { ExtractedInvoiceID, ExtractedVendor, ExtractedTotal, ValidationPassed: true }
    
    Copilot->>Employee: "Invoice INV-1042 from Fabrikam Technologies successfully extracted! Total: $1,320.00 USD. Math validation passed. A formal approval request has been routed to Finance."
```

---

### Prerequisites & Lab Environment Checklist

Before beginning this module, verify that you have:
* Access to **Microsoft Copilot Studio** ([https://copilotstudio.microsoft.com/](https://copilotstudio.microsoft.com/)).
* Access to **Power Apps / Power Automate** ([https://make.powerapps.com/](https://make.powerapps.com/)).
* The solution `Copilot_Studio_HandsOn_L2` created in your assigned training environment.
* **AI Builder capacity or trial credits** enabled in your environment.
* Access to `sample_data/sample_invoice_payload.json` for reference schemas.
* A sample PDF invoice or receipt saved on your workstation for testing.

---

### Phase 1: Dataverse Invoices Schema Setup

In this phase, you will create the table schema in Dataverse to store extracted invoice metadata and approval states.

#### 1.1 Create the Corporate Invoices Table

1. Open [`https://make.powerapps.com/`](https://make.powerapps.com/) and verify your sandbox environment.
2. In the left navigation, click **Solutions** -> open `Copilot_Studio_HandsOn_L2`.
3. Click **+ New** -> **Table** -> **Table**.
4. In the properties pane on the right:
   * **Display name:** `Corporate Invoice`
   * **Plural display name:** `Corporate Invoices`
   * **Schema name:** `contoso_corporateinvoice`
   * **Primary Column:**
     * **Display name:** `Invoice Number`
     * **Schema name:** `contoso_invoicenumber`
     * **Data type:** Single line of text (Max length: 100)
     * **Required:** Business required
5. Click **Save**.

#### 1.2 Add Financial and Status Columns

Click **+ New** -> **Column** to create each of the following fields:

| Display Name | Schema Name | Data Type | Requirement / Configuration |
| :--- | :--- | :--- | :--- |
| **Vendor Name** | `contoso_vendorname` | **Text** | Single line of text (Max length: 150), Required |
| **Invoice Date** | `contoso_invoicedate` | **Date only** | Date only (User local) |
| **Subtotal** | `contoso_subtotal` | **Currency** | Currency (Precision: 2 decimals, Min: 0) |
| **Total Tax** | `contoso_totaltax` | **Currency** | Currency (Precision: 2 decimals, Min: 0) |
| **Total Amount** | `contoso_totalamount` | **Currency** | Currency (Precision: 2 decimals, Min: 0), Required |
| **Approval Status**| `contoso_approvalstatus` | **Choice** | New Choice `contoso_invoiceapprovalstatus_choice`: `Pending Review`, `Approved`, `Rejected` |
| **Uploader Email** | `contoso_uploaderemail` | **Text** | Single line of text (Email format, Max length: 150) |
| **Validation Result**| `contoso_validationresult`| **Text** | Single line of text (e.g., "Math Reconciliation Passed") |

6. Click **Save Table** in the bottom-right corner.

---

### Phase 2: Build the AI Builder Document Processing Cloud Flow

In this phase, you will author an Instant Cloud Flow in Power Automate that handles document content ingestion, AI Builder model processing, financial reconciliation, and Dataverse storage.

#### 2.1 Create the Instant Flow

1. In [`https://make.powerapps.com/`](https://make.powerapps.com/), inside solution `Copilot_Studio_HandsOn_L2`:
2. Click **+ New** -> **Automation** -> **Cloud flow** -> **Instant**.
3. Name: `IDP_Invoice_Processor_Flow`.
4. Trigger: Select **When Copilot Studio calls a flow** -> click **Create**.

#### 2.2 Configure Trigger Inputs

Click the trigger card and define 2 input parameters:

| Type | Input Name | Description / Helper Text |
| :---: | :--- | :--- |
| **Text** | `InvoiceFileBase64` | Base64-encoded string or data URI of the uploaded invoice document |
| **Text** | `UploaderEmail` | Corporate email address of the employee submitting the invoice |

#### 2.3 Add AI Builder Invoice Processing Action

1. Below the trigger, click **+** -> search for **AI Builder**.
2. Select action: **Extract information from invoices** (Prebuilt model).
3. In the **Invoice file** field:
   * Switch to Expression (fx) tab to convert the Base64 input into binary:
     ```text
     base64ToBinary(triggerBody()?['InvoiceFileBase64'])
     ```
   * Click **Add**.

#### 2.4 Add Financial Math Validation Check

In financial operations, AI-extracted totals must be validated mathematically against the line-item sum to prevent overbilling.

1. Below the AI Builder action, click **+** -> search for **Compose** (Data Operation).
2. Rename to: `Compose_MathValidation`.
3. In **Inputs**, switch to Expression (fx) tab and enter:
   ```text
   equals(body('Extract_information_from_invoices')?['responsev2']?['predictionOutput']?['fields']?['InvoiceTotal']?['value'], add(coalesce(body('Extract_information_from_invoices')?['responsev2']?['predictionOutput']?['fields']?['Subtotal']?['value'], 0.0), coalesce(body('Extract_information_from_invoices')?['responsev2']?['predictionOutput']?['fields']?['TotalTax']?['value'], 0.0)))
   ```
   Click **Add**.
   *(Note: This returns `true` if `InvoiceTotal == Subtotal + TotalTax`, or `false` if math discrepancy detected).*

#### 2.5 Persist Extracted Record to Dataverse

1. Click **+** -> search for **Microsoft Dataverse** -> select **Add a new row**.
2. **Table name:** Select `Corporate Invoices` (`contoso_corporateinvoices`).
3. Map the fields from the AI Builder prediction output:
   * **Invoice Number (`contoso_invoicenumber`):**
     `coalesce(body('Extract_information_from_invoices')?['responsev2']?['predictionOutput']?['fields']?['InvoiceId']?['value'], concat('INV-', utcNow('yyyyMMdd-HHmmss')))`
   * **Vendor Name (`contoso_vendorname`):**
     `coalesce(body('Extract_information_from_invoices')?['responsev2']?['predictionOutput']?['fields']?['VendorName']?['value'], 'Unidentified Vendor')`
   * **Subtotal (`contoso_subtotal`):**
     `body('Extract_information_from_invoices')?['responsev2']?['predictionOutput']?['fields']?['Subtotal']?['value']`
   * **Total Tax (`contoso_totaltax`):**
     `body('Extract_information_from_invoices')?['responsev2']?['predictionOutput']?['fields']?['TotalTax']?['value']`
   * **Total Amount (`contoso_totalamount`):**
     `body('Extract_information_from_invoices')?['responsev2']?['predictionOutput']?['fields']?['InvoiceTotal']?['value']`
   * **Approval Status (`contoso_approvalstatus`):** Select `Pending Review`
   * **Uploader Email (`contoso_uploaderemail`):** `triggerBody()?['UploaderEmail']`
   * **Validation Result (`contoso_validationresult`):**
     `if(outputs('Compose_MathValidation'), 'Math Validation Passed', 'Discrepancy: Subtotal + Tax does not match Total')`

#### 2.6 Return Outputs to Copilot Studio

1. Below the Dataverse action, click **+** -> select **Return value(s) to Copilot Studio**.
2. Configure 4 outputs:

| Output Type | Parameter Name | Expression / Value |
| :--- | :--- | :--- |
| **Text** | `ExtractedInvoiceID` | `coalesce(body('Extract_information_from_invoices')?['responsev2']?['predictionOutput']?['fields']?['InvoiceId']?['value'], 'INV-AUTO')` |
| **Text** | `ExtractedVendor` | `coalesce(body('Extract_information_from_invoices')?['responsev2']?['predictionOutput']?['fields']?['VendorName']?['value'], 'Unknown Vendor')` |
| **Number** | `ExtractedTotal` | `body('Extract_information_from_invoices')?['responsev2']?['predictionOutput']?['fields']?['InvoiceTotal']?['value']` |
| **Boolean**| `ValidationPassed` | `outputs('Compose_MathValidation')` |

3. Click **Save** and verify status is **On**.

---

### Phase 3: Configure Copilot Studio IDP Agent Topics

In this phase, you will build the conversational topic that instructs users on submitting invoices and presents cognitive extraction results.

#### 3.1 Create Topic: Invoice Processing Assistant

1. Open Copilot Studio: [`https://copilotstudio.microsoft.com/`](https://copilotstudio.microsoft.com/).
2. Open `Contoso Enterprise Operations Agent`.
3. Click **Topics** -> **+ Add a topic** -> **From blank**.
4. Rename topic to: `Submit Invoice for Processing`.
5. Add **Trigger phrases**:
   * `Process an invoice`
   * `Upload bill`
   * `Scan receipt`
   * `Submit invoice for payment`
   * `Process vendor invoice`

#### 3.2 Add Guidance & File Ingestion Prompt

1. Beneath Trigger node, click **+** -> select **Send a message**:
   ```text
   I can automatically extract and validate vendor invoices using AI Builder. Please paste the document Base64 payload or attach your invoice file (PDF, PNG, or JPEG).
   ```
2. Click **+** -> select **Ask a question**.
   * **Question text:** *"Please provide the invoice payload string or document reference:"*
   * **Identify:** Select **User's entire response**.
   * **Save response as:** `Topic.InvoicePayload`.

#### 3.3 Call IDP Flow & Display Breakdown

1. Click **+** -> select **Call an action** -> choose `IDP_Invoice_Processor_Flow`.
2. Map the inputs:
   * `InvoiceFileBase64` <- `Topic.InvoicePayload`
   * `UploaderEmail` <- `System.User.Email` *(or `accountspayable@contoso.com`)*
3. Below the action, click **+** -> select **Send a message**.
4. Enter the structured invoice summary:

```text
📄 **AI Builder Invoice Extraction Complete**

* **Invoice Number:** {Topic.ExtractedInvoiceID}
* **Vendor Name:** {Topic.ExtractedVendor}
* **Extracted Total:** ${Topic.ExtractedTotal} USD
* **Financial Reconciliation:** {If(Topic.ValidationPassed, "✅ Math Reconciliation Passed (Subtotal + Tax matches Total)", "⚠️ Discrepancy Flagged: Subtotal + Tax does not match Total")}

The record has been logged into Dataverse and submitted to Finance for payment processing!
```

5. Click **Save** in the top-right corner.

---

### Phase 4: Hands-On Verification & Testing

#### 4.1 Test Case 1: Ingestion of Sample Invoice Payload
1. Open `sample_data/sample_invoice_payload.json` in your workspace to examine the mock extraction payload.
2. In Copilot Studio test canvas, enter: `Process an invoice`.
3. When prompted, provide a valid Base64 file string (or use the test mock trigger string).
4. **Execution Observation:**
   * AI Builder processes document geometry, detects vendor name (e.g., `Fabrikam Technologies`), invoice number, and currency fields.
   * Reconciliation formula verifies math accuracy.
   * Row is successfully inserted into Dataverse `Corporate Invoices`.
   * **Expected Output:**
     > "Invoice Number: INV-1042 | Vendor Name: Fabrikam Technologies | Extracted Total: $1,320.00 USD | Financial Reconciliation: ✅ Math Reconciliation Passed"

---

### Phase 5: Troubleshooting Reference

| Issue | Root Cause | Fix |
| :--- | :--- | :--- |
| **base64ToBinary fails in Power Automate** | The input contains data URI prefixes (e.g., `data:application/pdf;base64,`). | Strip the prefix using expression: `base64ToBinary(last(split(triggerBody()?['InvoiceFileBase64'], ',')))`. |
| **InvoiceTotal extracted as null** | Low resolution document or unstandardized layout. | Check AI Builder confidence scores. For customized non-standard invoices, consider training an AI Builder Custom Document Model instead of prebuilt. |
| **Dataverse insertion fails on Currency column** | String passed instead of numeric float to currency field. | Wrap the output in `float(...)`: `float(body('Extract_information_from_invoices')?...['InvoiceTotal']?['value'])`. |
