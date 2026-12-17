# Concept Guide: Tools Hands-On Course
## Topic 4: Notion Integration (Knowledge Base & Database Automation)

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/Deepesh/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_4/requirement_document.md) | **Concept Guide** | [Step-by-Step Implementation Plan](file:///c:/Users/Deepesh/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_4/implementation_plan.md) | [Test Plan](file:///c:/Users/Deepesh/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_4/test_plan.md)

---

This concept guide explores the technical architecture of Notion API integrations, focusing on authentication headers, page property schemas, nested block structures, database query filters, and block children appending protocols.

---

### 1. Authentication & Versioning
Notion’s API uses standard token authorizations but requires an explicit API version date header with every transaction.

*   **Internal Integration Token:** Access token (starts with `secret_...`) generated on the integrations dashboard.
*   **Version Header:** Notion requires the `Notion-Version` header. This guide targets the stable version `2022-06-28`.
*   **Request Headers:**
    ```http
    Authorization: Bearer secret_YOUR_INTEGRATION_TOKEN
    Notion-Version: 2022-06-28
    Content-Type: application/json
    ```

---

### 2. Notion Page and Block Model
In Notion, everything is a **Block**. A Page is a block that contains other blocks as children. Databases are collections of Page blocks.

```mermaid
graph TD
    Page[Page Block] --> Block1[Heading 1 Block]
    Page --> Block2[Paragraph Block]
    Page --> Block3[Bulleted List Item Block]
    Page --> Block4[To-Do Block: checked=true/false]
    Block2 --> RT[Rich Text Array: text, bold, italic, code]
```

#### 2.1 Rich Text Objects
Within block text or rich-text database properties, Notion stores values as arrays of **Rich Text Objects**. This allows styling specific words inside a single string:
```json
[
  {
    "type": "text",
    "text": {
      "content": "This is "
    }
  },
  {
    "type": "text",
    "text": {
      "content": "bold and code"
    },
    "annotations": {
      "bold": true,
      "code": true
    }
  }
]
```

---

### 3. Database Schema Mappings
When creating pages within a database, the properties must match the schema names and types defined in the database columns.

#### Common Property JSON Formats:
*   **`title` (Primary Column):**
    `"Task Name": {"title": [{"text": {"content": "Deploy Webhook"}}]}`
*   **`select` (Dropdown):**
    `"Priority": {"select": {"name": "High"}}`
*   **`multi_select` (Tags):**
    `"Tags": {"multi_select": [{"name": "API"}, {"name": "n8n"}]}`
*   **`date` (Time ranges):**
    `"Due Date": {"date": {"start": "2026-07-15T12:00:00Z", "end": null}}`
*   **`rich_text` (Plain notes column):**
    `"Description": {"rich_text": [{"text": {"content": "Configure routes."}}]}`
*   **`relation` (Linking pages):**
    `"Project Link": {"relation": [{"id": "abc-123-page-uuid"}]}`

---

### 4. Database Query Filters
To search for pages inside a database, make a POST request to `/v1/databases/{database_id}/query` passing a filter payload. Notion supports compound logical operations:

```json
{
  "filter": {
    "and": [
      {
        "property": "Priority",
        "select": {
          "equals": "High"
        }
      },
      {
        "property": "Tags",
        "multi_select": {
          "contains": "API"
        }
      }
    ]
  }
}
```

#### Common Operators:
*   `select` / `status`: `equals`, `does_not_equal`, `is_empty`, `is_not_empty`
*   `multi_select`: `contains`, `does_not_contain`, `is_empty`, `is_not_empty`
*   `date`: `before`, `after`, `on_or_before`, `on_or_after`, `past_week`
*   `rich_text`: `contains`, `does_not_contain`, `equals`, `starts_with`, `ends_with`
