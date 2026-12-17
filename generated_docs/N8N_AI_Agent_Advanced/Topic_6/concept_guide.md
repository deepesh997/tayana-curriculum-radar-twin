# Lesson 2: Schema Definition (JSON Schema), Parameter Constraints, and Return Types
## Concept Guide • Topic 6: Building Custom Tools via Workflow, Code, and API Nodes

---

### Overview

This concept guide examines how to extend the capabilities of n8n AI Agents by creating custom tools. You will explore the architectural differences between Workflow tools, Code tools, and API tools on the n8n canvas. You will learn how to write precise JSON Schema definitions, construct descriptive parameter fields so LLM models know when and how to call tools, and format tool return types so models can easily observe and parse findings.

This guide focuses on:
*   Contrasting custom tool strategies (Workflows, JavaScript Code, and HTTP API nodes).
*   Defining input parameters using JSON Schema structures.
*   Crafting tool descriptions to avoid argument hallucinations.
*   Enforcing validation constraints and default parameters.
*   Formatting return values for clean LLM observation.

#### Learning Objectives
By the end of this lesson, you should be able to:
*   **Identify** the three types of custom tools you can build on the n8n canvas.
*   **Draft** a JSON Schema defining tool inputs, properties, types, and required lists.
*   **Write** tool descriptions that guide the LLM's tool-selection process.
*   **Apply** constraints (e.g. enums, formats) to validate tool input values.
*   **Format** tool output responses to prevent LLM observation confusion.

---

### 1. Types of Custom Tools in n8n

When a model determines it needs info, it calls a tool. n8n allows you to build custom tools using three main methods:

> **Simple definition**
>
> *A Custom Tool is a modular action wrapper attached to the n8n AI Agent node that extends the agent's capabilities, allowing it to execute code, search databases, or trigger external APIs.*

#### Comparing Custom Tool Types

The table below outlines the trade-offs of the primary custom tool types available in n8n:

| Tool Strategy | How it Runs in n8n | Setup Complexity | Best Use Case | Performance / Latency |
| :--- | :--- | :--- | :--- | :--- |
| **Workflow Tool** | Triggers a separate, isolated n8n workflow canvas. | Medium. Requires setting up input variables and execution returns. | Reusable, complex processes containing multi-node logic and database steps. | Moderate. Spawning nested workflows adds slight orchestration latency. |
| **Custom Code Tool** | Runs an in-line JavaScript or Python script node. | Low. Write code directly inside the tool canvas slot. | High-speed data calculations, array manipulations, or string formatting. | High. Runs locally in the n8n CPU sandbox. |
| **HTTP API Tool** | Calls an external REST API (via HTTP Request sub-node). | Low. Enter endpoints, headers, query parameters, and methods. | Fetching live weather, querying CRMs, sending SMS, or search engine pings. | Moderate. Dependent on target server response speeds. |

---

### 2. Input Parameter Construction & JSON Schema

When you build a custom tool, you must tell the LLM what inputs it needs to provide. n8n utilizes **JSON Schema** structures to define these inputs.

> **Simple idea**
>
> *JSON Schema acts as the "fill-in-the-blank form" template you give the LLM, showing it exactly what keys, value types (String, Number), and required items it must generate to call the tool.*

#### Anatomy of a Tool JSON Schema

When you configure a tool's properties, you define:
1.  **Properties (Key-Value map):** The parameters (e.g., `item_id`, `quantity`).
2.  **Type Constraints:** The data type (e.g., `string`, `integer`, `number`, `boolean`).
3.  **Required List:** A list of keys the model *must* provide to run the tool (e.g., `["item_id"]`).

---

### 3. Descriptive Engineering for Tools

An LLM decides which tool to call based *only* on the tool's **Name** and **Description**. If your descriptions are vague, the model will either call the wrong tool, fail to locate the tool, or hallucinate input parameters that do not match your code.

#### Guidelines for Writing Tool Descriptions:

*   **Be Explicit:** Write description strings detailing what the tool does (e.g., `"Use this tool ONLY to search inventory stock levels. Do NOT use it to calculate discounts."`).
*   **Describe Parameter Actions:** Detail the purpose of each property (e.g., `"item_id: The unique 4-digit product stock code, for example, 1052."`).
*   **Define Format Rules:** Tell the model if inputs must be structured (e.g., `"date: Target date in YYYY-MM-DD format."`).

---

### 4. Return Types Optimization

Once a tool runs, it outputs data that the agent reads as an **Observation**. If your tool returns a giant, raw HTML page or 5MB database dump, the model will exceed its token limit, slow down, or get confused.

#### Best Practices for Formatting Tool Returns:

*   **Return Clean Strings:** Format outputs into concise, text-based summaries (e.g., return `"Product 1092 status: Out of Stock. Restock: July 5."` rather than a full 50-line JSON object).
*   **Handle Errors Gracefully:** If a tool query fails, return a plain string explaining the issue (e.g., `"Error: User ID does not exist in the CRM database."`) so the agent can report it, rather than throwing a raw program crash traceback.

---

### 5. The Tool Execution Lifecycle

Let us trace what happens when an agent executes a custom tool during a workflow run.

#### Step-by-Step Tool Run Flow:

```
Step 1: Agent Reasoning
  │   User asks: "Is order #105 shipped?"
  │   Agent evaluates tools and chooses: "get_shipping_status"
  ▼
Step 2: Input Generation
  │   Agent reads JSON Schema: Requires "order_id" (integer).
  │   Agent generates payload: { "order_id": 105 }
  ▼
Step 3: Validation Check
  │   n8n intercepts and checks: Is "order_id" present and an integer?
  │   Yes -> Proceed to execution.
  ▼
Step 4: Tool Execution
  │   n8n executes the connected tool node (e.g., API request to shipping database).
  │   Database returns: { "status": "Shipped", "tracking_number": "TRK992" }
  ▼
Step 5: Return Formatting
  │   Tool formats output into string: "Order 105 status: Shipped. Tracking: TRK992."
  ▼
Step 6: Observation Delivery
      Observation is passed back to the LLM. 
      LLM reads it and outputs final response to the user.
```

---

### 6. Common Beginner Misunderstandings

#### Misunderstanding 1: "The agent reads the actual JavaScript code of my tool to understand what it does."
*   **The Reality:** LLMs cannot read or analyze the code inside your tool node. They *only* see the tool name, description, and the JSON Schema parameter definitions. If your JavaScript is complex, you must write a highly detailed tool description explaining the tool's behavior.

#### Misunderstanding 2: "If an input parameter is not in the JSON Schema required list, the model will never generate it."
*   **The Reality:** The required list specifies parameters that *must* be present to run the tool. The model can still choose to generate optional parameters if it believes they are relevant. If you want to prevent optional parameters from being generated, state so in the description.

#### Misunderstanding 3: "A tool should return raw JSON objects because computers process JSON better."
*   **The Reality:** While true for traditional integrations, AI agents are text generators. Standardizing outputs into concise, human-readable strings reduces token consumption and helps the model reason faster.

---

### 7. Key Terms Every Beginner Should Know

| Term | Definition |
| :--- | :--- |
| **JSON Schema** | A standard format for declaring the structure, properties, and constraints of JSON data payloads. |
| **Required List** | A metadata array in JSON Schema listing properties that must be present in the payload. |
| **Enum** | Enumeration: A constraint that restricts a parameter's values to a specific list of options (e.g., `["High", "Normal"]`). |
| **Observation** | The data output returned by a tool execution and sent back to the LLM. |
| **Tool Calling** | The step in the ReAct loop where the agent generates arguments to execute a connected tool node. |
| **Sandbox** | The secure, isolated environment where n8n executes JavaScript code. |

---

### 8. Key Takeaways

*   **Descriptions drive selection:** Write highly descriptive tool names and summaries so models know when to choose them.
*   **Define strict schemas:** Enforce parameter constraints (types, required lists, enums) using JSON Schema definitions.
*   **Scrub tool returns:** Output concise, text-based summaries to keep token costs low and prevent model confusion.
*   **Catch errors in tools:** Return clean error strings rather than throwing unhandled exceptions.

---

### 9. Reflection Questions

1.  **If you build a custom calculator tool, what is the risk of not defining "operation" (e.g., add, subtract) in the JSON Schema required list?**
    *   *Answer:* The model might call the calculator tool and pass only numbers (e.g., `{ "number1": 5, "number2": 10 }`) without choosing an operation, causing the tool's execution code to throw a runtime error.
2.  **Explain the difference in setup between a Workflow Tool and a Custom Code Tool in n8n.**
    *   *Answer:* A Custom Code Tool runs simple inline scripts directly inside the tool sub-node on the agent canvas. A Workflow Tool triggers a separate, standalone n8n workflow file, which is more complex but supports multi-node processes, database updates, and external API requests.
3.  **Why would you use an "enum" constraint in a tool parameter representing "flight_class"?**
    *   *Answer:* To restrict the model's generated options to valid choices (e.g., `["Economy", "Business", "First Class"]`), preventing the model from generating unsupported inputs like "Premium Saver" that your ticketing system cannot process.
4.  **If your agent repeatedly attempts to call a tool named "update_crm" but passes the wrong arguments, which file configuration should you check first, and what should you write?**
    *   *Answer:* You should check the tool's JSON Schema parameter definitions and descriptions. You should update the descriptions to clarify what the keys mean, define exact types (e.g. integer vs string), and provide example values (e.g. `"user_id: 6-digit integer, e.g. 109282"`).

---

### 10. What Comes Next

In **Lesson 4 (Hands-On)**, you will build and attach two custom tools to your AI Agent: a JavaScript **Code Tool** that calculates age from birthdates, and an **HTTP API Tool** that fetches mock user profiles. You will write parameter schemas, compile descriptive instructions, and test how the agent calls these tools to solve customer queries.
