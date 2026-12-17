# Implementation Plan: N8N AI Agent Advanced Hands-On Course
## Topic 11: Real-World Use Case: Autonomous Support & Lead Gen Agent (Step-by-Step Guide)

This step-by-step guide walks you through building a secure, performant, and reliable Autonomous Support and Lead Generation Agent on the n8n canvas. You will construct a production-ready system that processes incoming webhooks, runs parallel API data retrieval branches, manages database records dynamically, communicates via notification APIs, handles failovers gracefully, and logs LLM token metrics.

---

### Step 1: Initialize the Webhook Intake Node
1.  Open your n8n workspace and click **Create new workflow**.
2.  Rename the workflow: `Autonomous_Support_LeadGen_Agent`.
3.  Click **Add first node** and search for **Webhook**. Set the following parameters:
    *   **HTTP Method:** `POST`
    *   **Path:** `support-lead-intake`
    *   **Response Mode:** `When Last Node Finishes`
4.  Copy the **Test URL** from the Webhook node (used later for testing).

---

### Step 2: Configure Parallel Context Gathering (Latency Optimization)
Before triggering the AI Agent node, we will pre-fetch data from two separate sources concurrently to reduce sequential request latency.

1.  Drag two separate connection lines from the output of the **Webhook** node.
2.  **Branch 1 (Database Lookup):** Add a **PostgreSQL** (or mock HTTP Request) node:
    *   Rename to: `Get_Customer_Tier`.
    *   Configure it to query user plan status based on the webhook email: 
        *   `SELECT plan, status FROM users WHERE email = '{{ $json.body.email }}';`
3.  **Branch 2 (Transaction History Lookup):** Add an **HTTP Request** node:
    *   Rename to: `Get_Recent_Transactions`.
    *   Set method to `GET` and URL to a mock payment endpoint: 
        *   `https://api.mockpayment.com/v1/history?email={{ $json.body.email }}`
4.  **Branch Consolidation:** Connect the outputs of both `Get_Customer_Tier` and `Get_Recent_Transactions` to a **Merge** node:
    *   Rename to: `Consolidate_Context`.
    *   Set **Mode:** `Combine`
    *   Set **Merge By:** `Fields Match`
    *   Define the common matching field: `email`.

---

### Step 3: Setup System Failover Recovery
To ensure workflow reliability if the database is down, configure a failover route on the database lookup node.

1.  Double-click the `Get_Customer_Tier` Postgres node and go to **Settings**.
2.  Under **On Error**, change the dropdown from `Stop Workflow` to `Continue Workflow`.
3.  Add an **IF** node immediately after the database node to check for error flags:
    *   **Condition:** `{{ $json.error }}` is not empty.
    *   **True Branch:** Add a **Set** node named `Assign_Fallback_Tier` that assigns default fields:
        *   `plan`: `"Free/Guest"`
        *   `status`: `"Offline-Backup"`
    *   **False Branch:** Connect directly to the `Consolidate_Context` Merge node.

---

### Step 4: Assemble the AI Agent Canvas (Security Focus)
Now, build the decision-making brain of the workflow.

1.  Add the **AI Agent** node to the canvas and connect the output of the `Consolidate_Context` Merge node to its input.
2.  Attach the **OpenAI Chat Model** (or Anthropic Chat Model) sub-node to the Agent.
    *   **Credential Profile:** Choose your secure credentials.
    *   **Model:** `gpt-4o` or similar.
    *   **Temperature:** `0.2` (low randomness for deterministic tool routing).
3.  In the AI Agent's **System Message**, write:
    ```text
    You are an autonomous Support and Lead Gen Agent. Analyze the user's message and customer metadata.
    
    CRITICAL RULES:
    1. If the message is a sales inquiry, use the "insert_lead_tool" to save their lead details.
    2. If the message is a technical support issue, verify if they are a 'Premium' or 'Enterprise' user:
       - If yes, resolve using database info, or use the "escalate_to_slack" tool if unresolved.
       - If they are a 'Free' or 'Guest' user, guide them to public documentation.
    ```

---

### Step 5: Configure Secure Agent Tools
Connect the CRM database writing tool and the notification API tool without exposing passwords.

#### Tool 1: CRM Lead Writer (Database Node)
1.  Connect a **PostgreSQL** (or mock HTTP Request) node to the AI Agent node's **Tools** slot.
2.  Double-click the node to configure it as a tool:
    *   **Tool Name:** `insert_lead_tool`
    *   **Tool Description:** `Use this tool to save new sales lead details. Pass a JSON payload with fields: email, company, and budget.`
    *   **Query:** `INSERT INTO leads (email, company, budget) VALUES ('{{ $json.email }}', '{{ $json.company }}', {{ $json.budget }});`

#### Tool 2: Slack Alert Sender (Notification Node)
1.  Connect a **Slack** node to the AI Agent node's **Tools** slot.
2.  Double-click the node to configure it as a tool:
    *   **Tool Name:** `escalate_to_slack`
    *   **Tool Description:** `Use this tool to escalate high-priority customer tickets to the Slack alert channel. Pass email and summary.`
    *   **Channel:** `#support-alerts` (securely authenticated via n8n Slack credentials).

---

### Step 6: Capture and Log Token Footprints
Track usage costs for auditing and loop detection.

1.  Connect an **Edit Fields (Set)** node after the AI Agent node.
2.  Add the following fields to capture metadata dynamically:
    *   `agent_response` (String): `{{ $json.output }}`
    *   `prompt_tokens` (Number): `{{ $json.meta.tokens.prompt_tokens }}`
    *   `completion_tokens` (Number): `{{ $json.meta.tokens.completion_tokens }}`
    *   `total_tokens` (Number): `{{ $json.meta.tokens.total_tokens }}`
3.  Connect this node to a final **Webhook Response** node to reply back to the sender with the transaction summary and cost info.
