# Lesson 2: Agent Roles, Context Handoffs, and Structured Collaboration
## Concept Guide • Topic 8: Single-Agent vs. Multi-Agent Systems

---

### Overview

This concept guide explores the design, orchestration, and implementation of multi-agent systems on the n8n canvas. You will learn the advantages of multi-agent coordination over single monolithic agents, how to define specialized agent roles (such as Researcher, Editor, or Coder), how to manage context handoffs (passing data payloads between agent nodes), and how to enforce structured data consistency across consecutive model runs.

This guide focuses on:
*   Contrasting single-agent setups with multi-agent collaborative networks.
*   Defining specialized roles, skills, and scopes for different agent nodes.
*   Implementing context handoff protocols using JSON variables.
*   Orchestrating agent collaboration via sequential and hierarchical routing.
*   Enforcing data consistency and schemas across separate LLM invocations.

#### Learning Objectives
By the end of this lesson, you should be able to:
*   **Explain** when to split a monolithic agent into a coordinated multi-agent team.
*   **Define** distinct roles, system boundaries, and skill scopes for multiple agent nodes.
*   **Implement** context passing between nodes using n8n JSON output mappings.
*   **Contrast** sequential collaboration pipelines with supervisor-led routing.
*   **Design** a data schema that maintains consistency during multi-agent handoffs.

---

### 1. Monolithic Single-Agent vs. Multi-Agent Teams

In early agent design, developers built single "monolithic" agents. These agents were given 10 different tools and a 2000-line prompt covering every business task. However, monolithic agents struggle with "cognitive overload"—they frequently select the wrong tools, forget instructions in their long prompt, and suffer from high execution latency. 

To solve this, developers transition to **Multi-Agent Systems**, where tasks are divided among small, specialized agents that communicate on the n8n canvas.

> **Simple definition**
>
> *A Multi-Agent System is an architectural pattern where a complex task is broken down and distributed among a network of specialized agent nodes, each possessing dedicated roles, instructions, and tools.*

#### Single-Agent vs. Multi-Agent Architectures

The table below highlights the trade-offs of both architectures:

| Feature / Metric | Single Monolithic Agent | Multi-Agent Collaborative Team |
| :--- | :--- | :--- |
| **Prompt Complexity** | Extremely High. Must cover all tasks, tools, and constraints. | Low. Each agent has a short, focused system prompt. |
| **Tool Allocation** | High. One agent handles all tools, causing tool selection errors. | Low. Tools are assigned only to the agent that needs them (e.g. calculator only to the coder). |
| **Logic Reasoning Accuracy**| Moderate to Low. Prone to getting lost in the context window. | High. Each agent focuses on a single step of reasoning. |
| **Execution Latency** | Low (if it solves the task in a single loop). | Higher (requires sequential model runs and handoffs). |
| **Debugging Complexity** | High. Difficult to isolate which part of a long prompt failed. | Low. You can see exactly which node in the agent chain failed. |

---

### 2. Defining Specialized Agent Roles

In a multi-agent system, each node is configured with a system prompt that enforces a highly restricted **Agent Role**. Common roles include:

*   **The Researcher (Data Fetcher):** Equipped with search tools, database nodes, and scrapers. Its sole job is to gather raw, factual data.
*   **The Coder (Logic Builder):** Equipped with a JavaScript execution sandbox or Python environment. Its job is to process calculations or write scripts.
*   **The Editor (Auditor/Writer):** Equipped with no tools. Its job is to take the researcher's raw data and draft a polished, user-facing summary matching brand guidelines.

> **Simple idea**
>
> *Building a multi-agent team is like setting up an assembly line in a factory—instead of one worker building the entire product, each worker masterfully completes one specific task before passing it down the line.*

---

### 3. Context Handoffs: Passing Payloads

For agents to collaborate, they must share data. When Agent A finishes its task (e.g., gathering data), its output must be passed to Agent B (e.g., writing the draft). This is known as a **Context Handoff**.

```
  [ Agent A: Researcher ] 
        │  Output: "Raw search data: Product X is $99."
        ▼  Handoff: Passed as JSON payload {{ $json.output }}
  [ Agent B: Editor ]
        │  Reads input: "Translate raw search data into a sales email."
        ▼  Generates final output.
```

#### Enforcing Data Consistency
When handoffs occur, you must ensure that variables do not get lost. The best practice is to map the outputs of preceding agents into a structured JSON envelope before passing it to the next agent:

```json
{
  "research_data": "{{ $json.research_output }}",
  "original_query": "{{ $json.user_query }}",
  "target_audience": "Enterprise Clients"
}
```

---

### 4. Routing Protocols: Sequential vs. Hierarchical

How do you determine the order in which agents run? n8n supports two primary routing protocols:

1.  **Sequential Routing (Linear Pipeline):** Agent A executes first, passes its output directly to Agent B, which passes its output to Agent C. This is ideal for predictable, step-by-step pipelines (e.g., Research -> Write -> Translate).
2.  **Hierarchical Routing (Supervisor Pattern):** A central **Supervisor Agent** node receives the user query. The supervisor has no access to data tools itself; instead, it has access to *other agents* as tools. The supervisor determines which agent to call, gathers the results, and decides who to call next (e.g. calls Coder, reads error, calls Debugger, runs code).

---

### 5. The Multi-Agent Collaboration Lifecycle

Let us trace how a sequential multi-agent team processes a user request to generate a technical report.

#### Step-by-Step Data Flow:

```
Step 1: Input Trigger
  │   User Query: "Write a summary of order #551."
  ▼
Step 2: Agent 1 - The Database Searcher
  │   Tool: Database Query Node.
  │   Action: Looks up Order #551.
  │   Output: "Order #551: Status: Delivered. Items: 1x Laptop ($1200). User: Alice."
  ▼
Step 3: Payload Handoff
  │   n8n maps output JSON: { "raw_order_data": "Laptop ($1200), Delivered..." }
  ▼
Step 4: Agent 2 - The Copywriter Editor
  │   System Prompt: "Take raw order data and write a professional delivery confirmation email."
  │   Input: Maps {{ $json.raw_order_data }}.
  │   Output: "Subject: Your Laptop Has Arrived! Hi Alice..."
  ▼
Step 5: Completion
      Polished email text outputted to Gmail node.
```

---

### 6. Common Beginner Misunderstandings

#### Misunderstanding 1: "Multi-agent systems are always faster than single agents."
*   **The Reality:** Multi-agent systems add network and API latency because they execute sequential LLM calls. A single agent might resolve a query in 2 seconds; a 3-agent pipeline will likely take 6 to 10 seconds. Use multi-agent structures only when task complexity or tool count causes a single agent to fail.

#### Misunderstanding 2: "Agents can magically pass context in n8n without explicit node connections."
*   **The Reality:** n8n is a visual data flow engine. Agent nodes cannot pass memory or state to other agent nodes unless you physically draw a connection line between them and map the outputs of the preceding node into the input of the next node.

#### Misunderstanding 3: "Supervisor agents are 100% reliable at routing to sub-agents."
*   **The Reality:** Supervisor routing requires high-reasoning models. If you use a cheap, lightweight model as the supervisor, it will frequently get confused, route to the wrong sub-agent, or loop indefinitely. Use robust models (like GPT-4o or Claude 3.5) for supervisor nodes.

---

### 7. Key Terms Every Beginner Should Know

| Term | Definition |
| :--- | :--- |
| **Monolithic Agent** | A single agent node configured with all system instructions and tools. |
| **Specialized Agent** | An agent node restricted to a single role (e.g. researcher) and given only the tools needed for that role. |
| **Context Handoff** | The mechanism of passing structured data outputs from one agent node to the input of another. |
| **Sequential Routing** | A linear pipeline where agents execute one after another in a fixed order. |
| **Hierarchical Routing** | A star-shaped architecture where a supervisor agent dynamically directs tasks to sub-agents. |
| **Payload** | The JSON data structure containing the variables passed between nodes. |

---

### 8. Key Takeaways

*   **Split to simplify:** Break down monolithic agents when tool selection errors or prompt size becomes unmanageable.
*   **Assign tools to roles:** Give agents only the tools they need (e.g., search tools only to the researcher).
*   **Map handoffs explicitly:** Use JSON variables to ensure data consistency during transitions between agent nodes.
*   **Select routing based on flow:** Use sequential pipelines for predictable steps; use supervisor structures for dynamic, multi-turn routing.

---

### 9. Reflection Questions

1.  **Why does giving a "copywriter agent" access to a Google Sheets tool increase the risk of writing errors compared to separating it from the search agent?**
    *   *Answer:* It distracts the model. The copywriter must evaluate whether to call Google Sheets or write the draft during its ReAct loop. Separating them allows the copywriter to focus 100% of its context window on writing, while the search agent handles database lookups.
2.  **Explain how a sequential multi-agent chain (Agent A -> Agent B) maintains data consistency if Agent A outputs raw JSON instead of text.**
    *   *Answer:* n8n passes the output JSON object from Agent A down the connection line. Agent B's input mapping can reference the specific keys of Agent A's output using expressions (e.g., `{{ $json.keys }}`), keeping the data structured and consistent.
3.  **Under what circumstance would a supervisor-agent pattern be preferred over a sequential pipeline?**
    *   *Answer:* When the execution order is unpredictable and depends on the user query. For example, if a user might ask to *either* write code, generate a chart, or lookup database entries, a supervisor is needed to dynamically choose which specialized agent to run.
4.  **If Agent 2 (Editor) fails because the input payload from Agent 1 (Researcher) is empty, which node's execution logs should you inspect first, and what should you verify?**
    *   *Answer:* You should inspect the execution logs of Agent 1 (Researcher). You must verify that Agent 1 successfully ran its search tools, captured data in its observation block, and structured its output JSON so Agent 2 could read it.

---

### 10. What Comes Next

In **Lesson 4 (Hands-On)**, you will design a coordinated multi-agent team. You will create a **Researcher Agent** equipped with search tools and an **Editor Agent** configured to write newsletters. You will connect them sequentially on the n8n canvas, configure context handoff variables, and test how they collaborate to generate a finalized document from a single user query.
