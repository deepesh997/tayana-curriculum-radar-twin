# Lesson 14: JSON
## Concept Guide • Topic 14: JSON

---

### Overview

SaaS systems, databases, and APIs pass data back and forth using a formatted text structure called **JSON (JavaScript Object Notation)**. JSON is lightweight, easy for machines to parse, and human-readable.

To build production-grade workflows, developers must master JSON syntax, JSON schema generation, and array queries.

---

### 1. JSON Structural Syntax

JSON data is structured in two formats:
* **Objects:** Key-value pairs enclosed in curly braces `{}`. Keys are always strings, and values can be strings, numbers, booleans, arrays, or other objects.
  * Example: `{ "Name": "Alice", "Age": 30 }`
* **Arrays:** An ordered list of elements enclosed in brackets `[]`.
  * Example: `["Apple", "Banana", "Cherry"]`
* **Nested Objects:** Combining objects and arrays together.
  * Example:
    ```json
    {
      "StoreName": "Supermarket",
      "Items": [
        { "ID": 1, "Price": 2.50 },
        { "ID": 2, "Price": 5.00 }
      ]
    }
    ```

---

### 2. JSON Schema Validation

When parsing JSON text inside Power Automate using the `Parse JSON` card, the engine compares the payload against a **JSON Schema**.

```json
{
  "type": "object",
  "properties": {
    "ClientID": { "type": "string" },
    "Active": { "type": "boolean" }
  },
  "required": ["ClientID"]
}
```

* **Data Type Enforcement:** In the schema above, `ClientID` must be a string, and `Active` must be a boolean (`true`/`false`). If the incoming data provides `"Active": "Yes"` (a text string), the action throws a validation error and fails.
* **Required Properties:** The `required` array list defines which keys must exist. If `ClientID` is omitted, the flow fails.
* **Schema Generator:** Power Automate provides a wizard. By pasting a sample JSON payload, it automatically generates the schema logic.

---

### 3. Accessing Nested Properties via Bracket Syntax

Once parsed, you can access individual parameters in the dynamic content window. However, if you are querying specific elements inside an array, you must write an expression using **bracket index syntax**:

```text
JSON Object: body('ParseJSON')
                |
                +---> ['Orders'] (Selects the array)
                         |
                         +---> [0] (Selects the first order object)
                                |
                                +---> ['ItemID'] (Selects the item key)
```

#### Syntax Rules
* **First Item in Array:** Indexing is 0-based. To access the first element, write `[0]`. To access the second element, write `[1]`.
* **Safe Navigation Operators (`?`):** Always insert a question mark before brackets, e.g. `body('Parse_JSON')?['Orders']?[0]?['ItemID']`. If the `Orders` array is empty or the `ItemID` does not exist, the `?` operator returns null instead of throwing a null pointer exception and crashing the workflow.
 Richmond, USA
