# Lesson 2: Customizing Agent Hyperparameters (Temperature, Max Iterations, and Prompts)
## Concept Guide • Topic 3: Deep Dive into the n8n AI Agent Node & Core Components

---

### Overview

This concept guide explores the component-driven architecture of the n8n AI Agent node. You will learn how to customize agent operations by tuning model hyperparameters (such as Temperature), setting loop safety bounds (Max Iterations) to prevent execution runs from consuming excessive tokens, and styling prompts using system message envelopes.

This guide focuses on:
*   Deconstructing the modular sub-node ports (Model, Tools, Memory, Output Parser).
*   Fine-tuning LLM Temperature to balance logical reasoning with conversational creativity.
*   Preventing infinite reasoning loops by managing the Max Iterations property.
*   Designing robust system prompts and message envelopes to guide agent behavior.
*   Analyzing how the four core sub-nodes interact dynamically during execution.

#### Learning Objectives
By the end of this lesson, you should be able to:
*   **Identify** the role of each of the four modular input slots of the n8n AI Agent node.
*   **Explain** the trade-offs of Temperature settings across data-centric and creative workflows.
*   **Configure** execution safety limits (Max Iterations) to restrict run-away token billing.
*   **Design** prompts using custom variables, templates, and system envelopes.
*   **Describe** the step-by-step logic flow inside a multi-component agent workflow.

---

### 1. The Modular Sub-node Ports

On the n8n canvas, the **AI Agent** node functions as an orchestrator. It does not generate text or save history on its own. Instead, it features modular connection ports that allow you to snap sub-nodes directly into the agent block:

1.  **Model (LLM) Port:** Establishes the brain of the agent (e.g., OpenAI Chat Model, Anthropic Chat Model).
2.  **Memory Port:** Retains session state and context (e.g., Window Buffer Memory, Redis Chat Memory).
3.  **Tools Port:** Connects external action triggers, allowing the agent to read/write databases, call APIs, or execute code.
4.  **Output Parser Port:** Restructures conversational response text into clean JSON schemas for downstream n8n nodes.

> **Simple definition**
>
> *Modular Sub-nodes are specialized child nodes that snap into designated inputs of the parent AI Agent node, dividing responsibilities between reasoning (Model), recall (Memory), capabilities (Tools), and formatting (Output Parser).*

---

### 2. Model Tuning: Temperature & Sampling Parameters

Choosing a model provider is only the first step. You must also configure how that model makes decisions. The primary setting is **Temperature**, which controls the randomness of the model's token selection.

> **Simple idea**
>
> *Temperature acts as the LLM's "imagination dial"—set it low to force strict, logical responses, or set it high to allow creative, varied writing.*

#### Choosing the Correct Temperature

The table below provides guidelines for setting model temperature based on the automation goal:

| Target Workflow | Recommended Temperature | Model Selection Behavior | Best Use Cases |
| :--- | :--- | :--- | :--- |
| **Data Extraction & Code** | `0.0` to `0.2` | **Deterministic:** The model always chooses the most mathematically probable words. | Parsing invoices, generating SQL queries, extracting database parameters. |
| **Decision Routing** | `0.1` to `0.3` | **Strict Logic:** The model strictly adheres to classification instructions. | Support ticket triage, priority labeling, sentiment scoring. |
| **Conversational Chat** | `0.5` to `0.7` | **Balanced:** The model speaks naturally, varying its greetings without hallucinating facts. | Customer support agents, email reply assistants, interactive trainers. |
| **Creative Writing** | `0.9` to `1.2+` | **Creative:** The model generates unique, randomized phrasing. High risk of hallucination. | Brainstorming marketing copy, writing social media headlines. |

---

### 3. Loop Safety: Max Iterations and Infinite Loops

When an agent operates under the **ReAct (Reasoning and Action)** framework, it follows a loop: it thinks, selects a tool, runs it, reads the output, and thinks again. If the model receives unexpected results or fails to parse a tool's output, it can get stuck in an **infinite loop**, continuously calling the same tool and generating massive API token bills.

> **Simple definition**
>
> *Max Iterations is a safety threshold set on the n8n AI Agent node that caps the maximum number of reasoning-action loops the agent can execute in a single run before shutting down.*

#### How to Prevent Infinite Loop Failures:
1.  **Set Max Iterations to `5` or `1`:** By default, n8n limits agent loops. Capping iterations at 5 allows the agent enough steps to search, calculate, and format, while cutting it off before it consumes thousands of tokens.
2.  **Provide Tool Fallbacks:** Ensure your tools return clean error strings (e.g. `"Database entry not found"`) rather than empty or unhandled error payloads, so the agent understands the tool failed and does not keep trying.

---

### 4. Prompt Engineering & Custom System Envelopes

The **System Message** is the foundation of agent behavior. When designing production workflows, you should structure your prompt into distinct sections (an envelope) to keep instructions clean and legible:

*   **Role/Identity:** `"You are a technical document assistant..."`
*   **Context/Resources:** `"You have access to a database tool and a calculator..."`
*   **Operational Steps:** `"First, search the document. Second, verify names. Third, generate the summary..."`
*   **Output Guidelines:** `"Output only the structured details..."`

#### Incorporating Dynamic Variables

n8n allows you to pull dynamic data from preceding nodes directly into your prompt using expressions. For example, if you want your agent to know who it is speaking to:

`"You are a support assistant for client {{ $json.clientName }}. Retrieve their details using the tool."`

---

### 5. Multi-Component Workflow Execution Blueprint

Let us trace how the four core sub-nodes interact during a single execution run.

#### Step-by-Step Multi-Component Lifecycle:

```
Step 1: Input Trigger
  │   "Check if order #2031 exists, calculate a 5% tax, and output as JSON."
  ▼
Step 2: Memory Retrieval
  │   Agent reads Window Buffer Memory: Confirms user previously said "I live in CA".
  ▼
Step 3: Model Execution & Reasoning Loop
  │   Model reads System Prompt + California Tax rate rules.
  │   Thought: "I need to check if order 2031 exists. I will use the Database Tool."
  ▼
Step 4: Tool Execution
  │   Agent calls Database Tool -> Returns Order Value: "$100".
  │   Thought: "Order value is $100. Now I calculate 5% tax ($5). Total is $105."
  ▼
Step 5: Output Parsing
  │   Structured Output Parser transforms final text into:
  │   { "order_status": "Found", "total_price": 105.0 }
  ▼
Step 6: Completion
      Clean JSON is outputted to downstream n8n nodes.
```

---

### 6. Common Beginner Misunderstandings

#### Misunderstanding 1: "The AI Agent automatically saves conversation history without a Memory node."
*   **The Reality:** By default, the AI Agent node is stateless. If you run it without a **Memory** sub-node, it will treat every message as a brand-new conversation and completely forget what the user said in the previous turn. You must snap a memory sub-node (e.g. Window Buffer Memory) into the agent to enable multi-turn recall.

#### Misunderstanding 2: "If I set Max Iterations to 1, my agent will run faster and be smarter."
*   **The Reality:** Capping iterations at `1` prevents the agent from executing a reasoning loop. If the agent needs to call a tool to answer a question, setting iterations to 1 will cause the agent to stop before it can read the tool's result, resulting in empty or incomplete responses. Set iterations to at least `3` to `5` for tool-use workflows.

#### Misunderstanding 3: "Snapping multiple model nodes into the Model port lets my agent use them all at once."
*   **The Reality:** The Model input port on the AI Agent node only accepts a single model sub-node connection at a time. If you want to use multiple models, you must either use separate AI Agent nodes in sequence or route traffic dynamically based on trigger inputs.

---

### 7. Key Terms Every Beginner Should Know

| Term | Definition |
| :--- | :--- |
| **Parent Node** | The central AI Agent node container that holds the logical execution loops. |
| **Model Node** | The sub-node representing the LLM brain (e.g. OpenAI Chat Model). |
| **Memory Node** | The sub-node that stores and formats conversation history logs. |
| **Tool Node** | The sub-node that exposes specific API capabilities to the agent. |
| **Structured Output Parser** | The sub-node that validates and converts unstructured LLM text into JSON fields. |
| **Max Iterations** | The execution limit that prevents agents from getting caught in run-away ReAct loops. |
| **System Envelope** | The structural layout used to organize system instructions into clear blocks. |

---

### 8. Key Takeaways

*   **Modular connection points:** The n8n AI Agent node is a container. Snapping in different sub-nodes changes its brain, memory, capabilities, or format schema.
*   **Low temperature for tasks, high for conversation:** Use `0.0` to parse data and route tickets. Use `0.7` or higher for creative, conversational support assistants.
*   **Max Iterations prevent billing shocks:** Set Max Iterations to `5` to block infinite loop scenarios.
*   **Stateless by default:** Always connect a Memory node if your agent needs to recall past messages.

---

### 9. Reflection Questions

1.  **If you build a support assistant that needs to look up database records and do math calculations, why is setting Max Iterations to 2 likely to cause failures?**
    *   *Answer:* A value of 2 only allows the agent two steps. In step 1, it calls the database tool. In step 2, it reads the database output. It has no iterations left to call the calculator tool or generate the final response, causing the workflow to fail or truncate.
2.  **Explain the difference in model behavior when the Temperature parameter is adjusted from 0.0 to 1.0.**
    *   *Answer:* At `0.0`, the model behaves deterministically, selecting the same output words every time. At `1.0`, the model introduces high randomness, leading to varied phrasing and creativity but increasing the risk of logical drift and hallucinations.
3.  **Which sub-node port on the AI Agent node would you connect a Google Sheets node connector to, and why?**
    *   *Answer:* You would connect it to the **Tools** port (via a custom tool wrapper or workflow tool), because it represents an external capability the agent can choose to execute during its reasoning loop to fetch or store data.
4.  **What is the function of the Memory sub-node, and what happens to a chat conversation if it is deleted from the canvas?**
    *   *Answer:* The Memory sub-node tracks conversation history and appends it to the model's prompt context window. If deleted, the agent becomes stateless and will forget all previous dialogue history, treating every message as a first-time interaction.

---

### 10. What Comes Next

In **Lesson 4 (Hands-On)**, you will build a multi-component support assistant. You will connect a model, add a memory sub-node to enable session recall, and equip the agent with a custom calculator tool. You will verify how the agent accesses memory, uses tools to execute calculations, and formats the output.
