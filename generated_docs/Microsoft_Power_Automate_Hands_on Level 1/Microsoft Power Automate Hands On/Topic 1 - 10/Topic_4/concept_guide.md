# Lesson 4: Dynamic Content
## Concept Guide • Topic 4: Dynamic Content

---

### Overview

In Power Automate, data is transferred from triggers and preceding actions to subsequent cards using **Dynamic Content**. Power Automate handles this in the background using structured JSON. To build advanced automations, developers must understand how this JSON transfer occurs and how to query the payload keys manually.

---

### 1. JSON Data Handshakes

When an action executes, it outputs a JSON payload containing properties. The visual designer parses this output schema and exposes these properties as drag-and-drop tokens in the **Dynamic Content** panel.

For example, when a file trigger fires, it outputs:
```json
{
  "headers": {
    "Content-Type": "application/json"
  },
  "body": {
    "Id": "12345",
    "Name": "sales_data.csv",
    "Path": "/Folder/sales_data.csv",
    "Size": 2048,
    "LastModified": "2026-08-21T06:00:00Z"
  }
}
```

When you drag the **Name** token into an email body, the designer inserts a token reference in the backend: `@{triggerOutputs()?['body/Name']}`. At runtime, the engine extracts this string from the JSON output.

---

### 2. The Dynamic Content Panel Limits

The visual designer hides certain outputs in the dynamic panel under these circumstances:
* **Large Payloads:** The connector returns dozens of metadata keys (e.g. detailed SharePoint fields). Exposing all of them would clutter the UI, so the panel only shows common parameters.
* **Lack of Schema:** If an action (like HTTP or SQL Queries) does not have a predefined return schema, the dynamic panel displays nothing because it does not know what keys will exist.

---

### 3. Explicit Output References (WDL Expressions)

If a dynamic token is not listed in the panel, you do not need to rewrite the flow. You can write an explicit reference expression using the **Expression (fx)** tab.

```mermaid
graph TD
    A["Trigger/Action Output JSON"] -->|Bypasses UI panel| B["Manual WDL Reference"]
    B -->|Pattern:| C["outputs('Action_Name')?['body/Property']"]
    B -->|Shortcut pattern:| D["body('Action_Name')?['Property']"]
```

#### Expression Patterns
* **To reference outputs of an Action:**
  `outputs('Action_Name')?['body/PropertyName']`
* **To reference outputs of a Trigger:**
  `triggerOutputs()?['body/PropertyName']`
* **Shortcut Reference (Body only):**
  `body('Action_Name')?['PropertyName']`

#### Critical Action Naming Rule
In WDL expressions, space characters in action names must be replaced by underscores (`_`). Single quotes are required:
* Action name: `Get file metadata` -> `outputs('Get_file_metadata')?['body/Size']`
* Action name: `Retrieve Customer Profile` -> `body('Retrieve_Customer_Profile')?['Email']`

---

### 4. Handling Nested Outputs

If a connector returns complex nested objects or arrays, you can drill down into the child parameters by extending the bracket syntax:

```json
{
  "body": {
    "Customer": {
      "Contact": {
        "Email": "info@domain.com"
      }
    }
  }
}
```

To extract the email in the example above, write:
`outputs('Action_Name')?['body/Customer/Contact/Email']` or `outputs('Action_Name')?['body']?['Customer']?['Contact']?['Email']`
Using the question mark (`?`) prevents the flow from throwing an error and crashing if any parent key (e.g., `Customer`) returns null.
