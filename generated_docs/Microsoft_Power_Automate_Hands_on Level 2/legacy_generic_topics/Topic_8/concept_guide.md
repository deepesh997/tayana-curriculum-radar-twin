# Lesson 8: Build a Scalable File Processing Workflow
## Concept Guide • Level 2 Topic 8: Build a Scalable File Processing Workflow

---

### Overview

Enterprise application layers receive hundreds of documents daily (spreadsheets, design reports, text contracts). Left unorganized, shared storage environments quickly clutter, and corrupt or oversized files can exhaust database space. A **Scalable Inbound Document Gateway** intercepts files, extracts and checks metadata (size, format), routes documents to categorized folders, catalogs run logs in databases, and emails status alerts.

This concept guide details document gateway topologies, substring extension extraction, file validation gates, category switch controls routing, database registry cataloging, and notifications.

#### Learning Objectives
By the end of this guide, trainees will be able to:
1.  **Understand** scalable document gateway topologies.
2.  **Extract** file extension substrings using name split expressions.
3.  **Construct** size and format validation condition cards.
4.  **Deploy** switch control blocks to route files dynamically.
5.  **Catalog** metadata in SharePoint Online registries.
6.  **Compose** conditional success and failure email notifications.

---

### 1. Document Gateway Topologies

An inbound document gateway processes files through a standard pipeline:

```mermaid
graph TD
    A["OneDrive Trigger: File Uploaded"] --> B["Validate File Size: 10KB - 5MB"]
    B -->|Fail| C["Send Rejection Email"]
    B -->|Pass| D["Extract File Extension"]
    D --> E["Switch: allowed formats?"]
    E -->|"xlsx"| F["Move to /Archive/DataSheets/"]
    E -->|"pdf"| G["Move to /Archive/Reports/"]
    E -->|"txt/docx"| H["Move to /Archive/Texts/"]
    E -->|Outlier| I["Move to /Archive/Corrupt/"]
    F --> J["SharePoint: Log to DocumentRegistry List"]
    G --> J
    H --> J
    I --> C
    J --> K["Send Success Email to uploader"]
```

---

### 2. Extracting Extensions in Low-Code Expressions

File names are strings (e.g. `quarterly_report.pdf`). To sort documents, workflows extract the substring following the final period:
*   **Split Formula:** `split(triggerBody()?['Name'], '.')` splits the string by period, returning array: `['quarterly_report', 'pdf']`.
*   **Last Indexer Formula:** `last(split(triggerBody()?['Name'], '.'))` retrieves the final item in the array: `'pdf'`. This substring functions as the extension parameter.

---

### 3. File Size & Format Validation Gates

*   **Size Limits Validation (Bytes):** Power Automate evaluates file sizes in bytes.
    *   10 KB = `10000` bytes.
    *   5 MB = `5000000` bytes.
    *   *Expression:* `and(greaterOrEquals(Size, 10000), lessOrEquals(Size, 5000000))`
*   **Allowed List Check:** Checks if the extracted extension is in the allowed list: `['pdf', 'txt', 'docx', 'xlsx']`. If either validation check fails, the file is rejected.

---

### 4. Switch-Based Folder Routing

Rather than configuring nested conditions, trainees use a **Switch** control evaluating the extracted extension parameter:
*   **Folder Moves:** The flow calls OneDrive **Copy file** and **Delete file** (move lifecycle) to route files to distinct folders based on the switch case: `/Archive/DataSheets/` for Excel files, `/Archive/Reports/` for PDFs, etc.

---

### 5. SharePoint Metadata Registries

Storing files in folders is useful, but search indexes require structured metadata:
*   **SharePoint List:** Captures file details: File Name, Size (bytes), Category, Storage Path, Uploader email, and time.
*   By logging these details, other workflows can easily query the registry.

---

### 6. References
*   [OneDrive When a file is created Connector Reference](https://learn.microsoft.com/en-us/connectors/onedriveforbus/#when-a-file-is-created)
*   [SharePoint Online Create item Connector Reference](https://learn.microsoft.com/en-us/connectors/sharepointonline/#create-item)
*   [Send an email (V2) Connector Reference](https://learn.microsoft.com/en-us/connectors/office365/#send-an-email-(v2))
*   [Configure exception catch run-after guides](https://learn.microsoft.com/en-us/power-automate/error-handling#configure-run-after)
