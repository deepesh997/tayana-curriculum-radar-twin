# Concept Guide: Tools Hands-On Course
## Topic 5: Airtable Integration (No-Code Database & Inventory Tracking)

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/Deepesh/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_5/requirement_document.md) | **Concept Guide** | [Step-by-Step Implementation Plan](file:///c:/Users/Deepesh/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_5/implementation_plan.md) | [Test Plan](file:///c:/Users/Deepesh/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_5/test_plan.md)

---

This concept guide explores the technical architecture of Airtable API integrations, focusing on Personal Access Tokens, relational table structures, attachment array objects, formula search queries, and webhook triggers.

---

### 1. Airtable API Key-Model & Address Routing
Airtable provides access via granular workspace developer credentials.

#### 1.1 Identifiers
*   **Base ID:** Unique 17-character string identifying the entire database (starts with `app...`, e.g. `app12345abcdefgh`).
*   **Table Name or Table ID:** Identifies the target table. Table IDs start with `tbl...` (e.g. `tblXYZabc123`). You can use either the literal Table Name (URL-encoded) or the Table ID.
*   **Record ID:** Unique alphanumeric string identifying a single row inside a table (starts with `rec...`, e.g. `rec98765abcdXYZ`).

#### 1.2 Authentication Header
Airtable requires a **Personal Access Token (PAT)** passed in standard Bearer format:
```http
Authorization: Bearer pat.YOUR_SECRET_TOKEN
```

---

### 2. Airtable Relational Structures
Airtable bases support linking rows across tables, modeling relational database concepts without SQL queries.

```mermaid
graph LR
    subgraph Inventory Table
        P1[Product: Laptop<br>Record ID: rec111]
        P2[Product: Monitor<br>Record ID: rec222]
    end
    subgraph Suppliers Table
        S1[Supplier: TechCorp<br>Record ID: recAAA]
        S2[Supplier: OfficeLtd<br>Record ID: recBBB]
    end

    P1 -->|Link Field: recAAA| S1
    P2 -->|Link Field: recBBB| S2
```

#### 2.1 API Representation of Relational Links
Relational columns (`Link to another record` type) are represented in the API as an array of Record ID strings.
*   To link a Product row to a Supplier row, pass the Supplier’s Record ID:
    ```json
    "Supplier": ["recAAABBB12345"]
    ```

---

### 3. Attachment Uploads and Payload Formats
Unlike other database APIs that require multi-part form uploads, Airtable uploads files by downloading them from a public URL you provide.

#### 3.1 Outbound Attachment Payload (Write)
To attach a file (e.g., product image or receipt PDF) to a record, send an array of objects containing a `url` parameter:
```json
"Product Image": [
  {
    "url": "https://example.com/files/laptop_pic.jpg",
    "filename": "laptop.jpg"
  }
]
```
Airtable will queue the URL and download the file.

#### 3.2 Inbound Attachment Payload (Read)
When reading a record, Airtable returns a list of file metadata:
```json
"Product Image": [
  {
    "id": "att12345abcdef",
    "url": "https://dl.airtable.com/.attachments/...",
    "filename": "laptop.jpg",
    "size": 143500,
    "type": "image/jpeg",
    "thumbnails": {
      "small": { "url": "..." },
      "large": { "url": "..." }
    }
  }
]
```

---

### 4. Airtable Formula Syntax (filterByFormula)
Airtable provides a query parameter named `filterByFormula` to filter records during retrieval. The formula syntax mirrors Airtable's user interface formulas.

#### Common Formula Formats:
*   **Status check:** `filterByFormula={Status}='Active'`
*   **Numeric conditions:** `filterByFormula={Qty}<10`
*   **Compound logic:** `filterByFormula=AND({Status}='Active', {Qty}<10)`
*   **Text search:** `filterByFormula=SEARCH("n8n", {Tags})`

*URL Encoding Requirement:*
Because these formulas are query parameters, you must URL-encode characters. For example, `AND({Status}='Active', {Qty}<10)` is encoded as:
`AND(%7BStatus%7D%3D%27Active%27%2C%20%7BQty%7D%3C10)`

---

### 5. Airtable Native Automations & Webhooks
Airtable includes a built-in automation engine that can execute actions when data changes.

1.  **Trigger:** An event is monitored (e.g., *When record matches conditions*: Status field transitions to "Out of Stock").
2.  **Action:** The automation executes an action. Selecting **Run script** or **Send webhook** dispatches a real-time HTTP POST payload containing the record fields to your workflow engine.
