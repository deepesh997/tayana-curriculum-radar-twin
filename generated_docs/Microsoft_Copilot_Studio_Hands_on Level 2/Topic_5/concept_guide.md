# Lesson 5: Intelligent Document Processing Copilot
## Concept Guide • Topic 5: Intelligent Document Processing Copilot

---

### Architectural Overview
The **Intelligent Document Processing (IDP) Copilot** unites conversational AI with computer vision and machine learning. Users interact naturally via chat, while **AI Builder** performs document layout analysis, Optical Character Recognition (OCR), and key-value pair extraction.

```mermaid
sequenceDiagram
    autonumber
    actor User as AP Clerk / Vendor
    participant Copilot as Copilot Studio IDP Agent
    participant Flow as Power Automate IDP Flow
    participant AIBuilder as AI Builder (Invoice Model)
    participant DV as Dataverse (Invoice Ledger)
    participant Teams as Finance Approver (Teams)

    User->>Copilot: "Process this vendor invoice" [Uploads Invoice.pdf]
    Copilot->>Flow: Pass File Content (Binary / Base64)
    rect rgb(240, 248, 255)
        Flow->>AIBuilder: Execute Invoice Processing Model
        AIBuilder-->>Flow: Structured JSON (Vendor, InvoiceID, Total, LineItems)
        Note over Flow: Mathematical Reconciliation Check:<br/>Total == Subtotal + Tax
        Flow->>DV: Insert Invoice & Line Item Records
        Flow->>Teams: Post Actionable Approval Card with PDF Link
        Teams-->>Flow: Approver Signs Off
        Flow->>DV: Update Invoice Status -> "Approved for Payment"
    end
    Flow-->>Copilot: Return { InvoiceID: "INV-9042", Total: 4860.00, Status: "Approved" }
    Copilot->>User: Displays Extraction Summary Card with Status
```

---

### Key Technical Concepts

#### 1. File Handling Pipeline in Copilot Studio
When a user uploads a document in Copilot Studio, the agent captures the file as a file object containing:
* `Name`: Filename (e.g. `Northwind_Invoice.pdf`)
* `Content`: Secure temporary URL or binary stream.
Power Automate ingests this stream, converts it if necessary (`base64ToBinary`), and submits it to AI Builder.

#### 2. Reconciling Document Tables
AI Builder extracts document line items as dynamic arrays. In Power Automate, we iterate through the `LineItems` array using an **Apply to each** loop, inserting individual rows into the child Dataverse table `Invoice_Line_Items` linked via relational GUID to the parent invoice record.
