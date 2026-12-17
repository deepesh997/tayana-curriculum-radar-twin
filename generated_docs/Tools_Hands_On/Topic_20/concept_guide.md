# Concept Guide: Tools Hands-On Course
## Topic 20: Browserflow Integration (No-Code Browser Automation)

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_20/requirement_document.md) | **Concept Guide** | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_20/implementation_plan.md) | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_20/test_plan.md)

---

This concept guide details visual browser automation, DOM selector patterns, table looping concepts, and cloud storage pipeline configurations.

---

### 1. Browser Automation & Storage Ingestion Architecture
Browserflow records and executes UI interactions inside the browser. Once files are downloaded locally, n8n handles uploading them to Google Drive.

```mermaid
graph TD
    subgraph Browserflow Extension
        Trigger[Schedule Timer]
        Runner[Flow Execution Engine]
        Browser[Chrome Instance]
    end
    subgraph Target Web Portal
        Portal[Supplier Login Portal]
        Table[Invoices Page Table]
    end
    subgraph n8n Workflow
        Webhook[Webhook Node]
        Drive[Google Drive Upload Node]
        Slack[Slack Notification Node]
    end

    Trigger -->|1. Run script| Runner
    Runner -->|2. Navigate & Fill Forms| Browser
    Browser -->|3. Submit Credentials| Portal
    Portal -->|4. Load Dashboard| Browser
    Browser -->|5. Open Invoices page| Table
    Table -->|6. Download PDF list to local folder| Browser
    Browser -->|7. Post file payload| Webhook
    Webhook -->|8. Upload to target folder| Drive
    Webhook -->|9. Post finish notice| Slack
```

---

### 2. Core Concepts & Definitions

#### 2.1 CSS Selectors & XPath Mapping
To interact with a webpage, Browserflow must identify specific elements:
*   **CSS Selectors:** Styles-based targeting.
    *   Classes: `.btn-primary`
    *   IDs: `#username`
    *   Attributes: `button[type="submit"]`
*   **XPath:** Directory-based targeting (e.g. `/html/body/div[2]/table/tr[1]`). Useful when elements lack unique classes or IDs.

#### 2.2 Wait Actions & Asynchronous Pages
Modern websites load elements asynchronously.
*   If Browserflow tries to click a button before the page has finished loading, the script will crash.
*   **Wait for Selector:** Tells the runner to pause until a specific element appears in the DOM before proceeding.

#### 2.3 Table Loop Iterations
To process list databases, the runner uses loops:
*   It identifies the container table rows (e.g. `table tr`).
*   It loops through each row, extracting text values (invoice date, total cost) and clicking the nested download link.

#### 2.4 Browser Session Context
Logging in every time can trigger security checks. Browserflow can preserve cookies and session storage so subsequent runs remain logged in.

---

### 3. Selector Configurations
Standard formats for browser automation steps:

#### 3.1 Login Step Block (JSON Representation)
```json
{
  "type": "typeText",
  "selector": "input#email",
  "text": "finance@mycompany.com"
}
```

#### 3.2 Expected Downstream Webhook File Structure
```json
{
  "file_name": "Invoice_991823.pdf",
  "file_size_bytes": 108291,
  "download_status": "success",
  "date_harvested": "2026-07-25"
}
```

---

### 4. Constraints & Best Practices
*   **Add Delays:** Insert short delays (e.g. 500ms) between clicks to mimic human behavior and avoid triggering security locks.
*   **Clean Up Folders:** Keep your local download folder clear to ensure n8n only uploads the newest files.
