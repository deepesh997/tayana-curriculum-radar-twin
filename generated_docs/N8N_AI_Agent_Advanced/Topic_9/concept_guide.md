# Lesson 2: State Machines, Sub-workflow Triggers, and Context Sharing
## Concept Guide • Topic 9: Agent Collaboration and Context Passing

---

### Overview

This concept guide examines advanced hierarchical orchestration architectures for AI agents in n8n. You will explore how to model agent systems as State Machines (tracking progress through operational states), how to trigger specialized child agent sub-workflows from a central supervisor node using the n8n **Execute Workflow** node, how to map nested parameter arguments, and how to structure context-sharing contracts between parent and child workflows.

This guide focuses on:
*   Modeling agent logic as transition states (State Machines).
*   Configuring the n8n **Execute Workflow** node to trigger child sub-workflows.
*   Passing nested JSON variables and arguments down the execution tree.
*   Resolving and returning child output data back to parent supervisor nodes.
*   Analyzing asynchronous triggers and state management.

#### Learning Objectives
By the end of this lesson, you should be able to:
*   **Describe** how an agent system uses a state machine to track task resolution states.
*   **Configure** a parent-child workflow relationship using the n8n Execute Workflow node.
*   **Draft** JSON arguments that map parent context variables into child inputs.
*   **Explain** the data contract required for a child sub-workflow to return parameters to a parent.
*   **Map** the step-by-step coordination loop between a supervisor agent and its sub-workflows.

---

### 1. Modeling Agents as State Machines

When an agent handles complex, long-running processes (e.g. customer onboarding or refund resolution), it cannot complete everything in a single, simple chat turn. The system must track what stage the process is currently in. We do this by modeling the system as a **State Machine**.

> **Simple definition**
>
> *A State Machine is a logic model that tracks the current condition (State) of a process and defines the specific rules required to transition from one state to another (e.g., transitioning a ticket from "Pending" to "Escalated").*

#### Standard Agent States

A typical customer support state machine tracks these states:
*   **Idle / New:** The process has just started; no tools have run.
*   **Gathering Information:** The agent is querying database logs or asking clarifying questions.
*   **Escalated:** The agent detected a problem (e.g. system downtime) and routed the ticket to a human manager.
*   **Resolved:** The task is completed successfully.

---

### 2. Parent-Child Sub-workflow Triggering

In n8n, you can connect tools directly to an agent on the same canvas. However, if your agent needs to execute a complex multi-node process (e.g., querying 3 APIs, validating data, and sending an email), drawing all those nodes on a single canvas creates visual clutter and performance lag. 

To solve this, developers use the **Execute Workflow** node, turning separate workflows into "child sub-workflows" that the parent "supervisor agent" can trigger like tools.

> **Simple idea**
>
> *A Parent-Child workflow setup is like a CEO (Supervisor Agent) delegating a complex project to a Department Manager (Sub-workflow) instead of doing all the detailed work themselves.*

#### Inline Agent Tools vs. Sub-workflows

The table below compares execution styles:

| Operational Feature | Inline Agent Tools (Same Canvas) | Sub-workflow Tool (Execute Workflow Node) |
| :--- | :--- | :--- |
| **Canvas Layout** | All nodes are on the main workspace page. | Logic is split into separate workflow tabs. |
| **Logic Capacity** | Low. Restricted to simple tool node actions. | High. A sub-workflow can contain 50+ nodes, code, and loops. |
| **Setup Complexity** | Low. Snap the sub-node directly in. | Medium. Requires linking workflow IDs and mapping variables. |
| **Reusability** | Low. Locked to that specific agent node. | High. Multiple different parent workflows can call the same child. |
| **Debugging** | Medium. Checked in the main execution log. | Easy. You can open the child node's separate run logs. |

---

### 3. Mapping Arguments & Sharing Context

For a parent supervisor to execute a child workflow, it must pass data. This is defined in the parent node's **Parameters / Arguments** input block using JSON syntax.

#### The Parent-Child Contract:

1.  **The Argument Payload (Parent to Child):** The parent sends a JSON object containing variables (e.g., passing `customer_id` and `action_type`).
2.  **The Trigger Input (Child intake):** The child workflow starts with a **Webhook** or **Execute Workflow Trigger** node, which captures the incoming JSON payload.
3.  **The Response Payload (Child to Parent):** Once the child workflow finishes, its final node outputs a JSON object. n8n returns this output directly to the parent node's observation block.

```
[ Parent Node: Execute Workflow ] ───( Argument: { "id": 102 } )───► [ Child Node: Trigger ]
                                                                             │
                                                                       (Runs Logic)
                                                                             │
[ Parent: Reads Result Observation ] ◄──( Return: { "status": "Paid" } )─── [ Child Node: Respond ]
```

---

### 4. Asynchronous Triggers & Event Handling

Sometimes, a child workflow takes a long time to complete (e.g., waiting for an external database query that runs hourly). In these cases, the parent supervisor cannot wait synchronously. 

Developers configure **Asynchronous Triggers**:
*   The parent triggers the child workflow and immediately continues its execution, storing the Session ID.
*   Once the child workflow completes, it sends a webhook call back to the parent, updating the state machine to "Resolved".

---

### 5. The Supervisor & Sub-workflow Coordination Lifecycle

Let us trace how a supervisor agent coordinates with a child workflow to check a customer's payment status.

#### Step-by-Step Data Flow:

```
Step 1: Input Trigger
  │   User Query: "Check if my invoice #901 has been paid."
  ▼
Step 2: Supervisor Analysis
  │   Thought: "I need to check invoice 901. I will call the payment_check sub-workflow."
  ▼
Step 3: Sub-workflow Execution
  │   n8n triggers the payment_check workflow, passing: { "invoice_id": 901 }
  ▼
Step 4: Child Processing
  │   Child workflow runs a Postgres node -> Finds status: "Paid".
  │   Child outputs: { "payment_received": true, "date": "2026-06-29" }
  ▼
Step 5: Context Return
  │   Execute Workflow node captures output and returns observation to the Supervisor.
  ▼
Step 6: Final Answer Generation
      Supervisor reads observation and responds: "Yes, invoice 901 was paid on June 29."
```

---

### 6. Common Beginner Misunderstandings

#### Misunderstanding 1: "Sub-workflows automatically share global memory with the parent."
*   **The Reality:** Workflows in n8n run in isolated memory spaces. A child workflow cannot see the parent's chat history, memory nodes, or trigger variables unless they are explicitly passed inside the **Parameters** JSON payload of the **Execute Workflow** node.

#### Misunderstanding 2: "If a child workflow fails, the parent will automatically guess why it failed."
*   **The Reality:** If a child workflow encounters an error and crashes, the parent node will only receive a generic `500 Execution Failed` code. You must implement `try-catch` nodes or error triggers inside the child workflow to return clean error logs (e.g. `{"status": "error", "message": "API timeout"}`) to the parent.

#### Misunderstanding 3: "Every small tool should be built as a separate sub-workflow."
*   **The Reality:** Splitting simple actions (like adding two numbers) into separate workflows increases execution latency and adds unnecessary complexity. Use sub-workflows only for complex, multi-node integrations, reusable routines, or processes requiring separate testing structures.

---

### 7. Key Terms Every Beginner Should Know

| Term | Definition |
| :--- | :--- |
| **State Machine** | A logical pattern that tracks process states and defines transition rules. |
| **Supervisor Agent** | The parent agent node responsible for analyzing queries and delegating tasks to sub-agents. |
| **Child Workflow** | A separate workflow designed to receive arguments, run logic, and return results. |
| **Execute Workflow Node** | The n8n node used to trigger a child workflow from a parent workflow run. |
| **Handoff Contract** | The agreement on JSON key names and types passed between parent and child workflows. |
| **Synchronous Run** | An execution block where the parent pauses and waits for the child to return a value before continuing. |

---

### 8. Key Takeaways

*   **Model states for complexity:** Use state machines to track execution stages for multi-step processes.
*   **Delegate with sub-workflows:** Use the Execute Workflow node to separate complex logic paths and keep the canvas clean.
*   **Define clear contracts:** Ensure JSON keys passed between parent and child workflows match exactly.
*   **Isolate memory spaces:** Pass memory context explicitly in the argument payload if the child agent needs history.

---

### 9. Reflection Questions

1.  **Why does building a database update sub-workflow, why is passing the entire chat history in the parameters payload unnecessary?**
    *   *Answer:* The database node only needs specific variables (e.g., `user_id` and `new_email`) to run its query. Passing the entire chat history wastes token bandwidth and adds unnecessary complexity to the payload.
2.  **Explain the difference between a synchronous sub-workflow execution and an asynchronous execution.**
    *   *Answer:* In a synchronous run, the parent workflow pauses and waits for the child to finish and return a result before moving to the next node. In an asynchronous run, the parent triggers the child and immediately moves to the next step, without waiting for the child's response.
3.  **If your Supervisor Agent calls a sub-workflow, but the sub-workflow trigger node shows "No data received," what configuration should you check first?**
    *   *Answer:* You should check the **Execute Workflow** node in the parent workspace. Verify that the **Parameters/Arguments** text box contains a valid JSON block and that the keys match the variables expected by the child trigger node.
4.  **How does dividing a complex workflow into parent and child workspaces improve the testing and debugging process for developers?**
    *   *Answer:* It isolates testing. You can run and debug the child sub-workflow independently by manually feeding it test payloads, verifying its database pings and API queries work without needing to trigger the entire parent supervisor agent loop.

---

### 10. What Comes Next

In **Lesson 4 (Hands-On)**, you will build a hierarchical multi-agent coordinator. You will create a **Supervisor Agent** node and connect a child **Account Validator sub-workflow** using the n8n Execute Workflow node. You will configure JSON argument passing, run test queries, and verify how the supervisor triggers the child workflow, receives status observations, and generates responses.
