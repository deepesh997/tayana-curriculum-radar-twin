# Implementation Plan: N8N AI Agent Advanced Hands-On Course
## Topic 10: Agent Orchestration, Alerting, and Human-in-the-Loop (Step-by-Step Guide)

This step-by-step guide walks you through building an approval pipeline with Human-in-the-Loop (HITL) gates, safety timeouts, token bounds, and global error alerting on the n8n canvas.

---

### Step 1: Configure Safety Timeouts and Token Limits
To prevent runaway model loops and excessive API fees, configure safety ceilings on the AI Agent and LLM nodes.

1.  Open your n8n workspace and click **Create new workflow**.
2.  Rename the workflow: `HITL_Safety_Agent`.
3.  Add the **When Chat Message is received** trigger node.
4.  Add the **AI Agent** node under Advanced AI and connect the trigger.
5.  Double-click the **AI Agent** node and navigate to **Settings** (gear icon in the top right of the node panel):
    *   Find the **Timeout (ms)** property. Set it to `15000` (15 seconds limit).
6.  Attach the **OpenAI Chat Model** (or Anthropic Chat Model) sub-node to the Agent node:
    *   Double-click the model sub-node.
    *   Set **Max Tokens** to `400` (caps text generation volume).

---

### Step 2: Construct the Notification and Approval Request
Before carrying out a sensitive transaction (e.g. sending a discount code or refund), the agent will draft the offer and send it to a manager for approval.

1.  Add a **Slack** (or SMTP/Email) node after the AI Agent node.
2.  Configure the node payload to alert the reviewer:
    *   **Text Message:**
        ```text
        Review Request: An AI Agent drafted a client discount.
        - Client Message: {{ $('AI Agent').item.json.chatInput }}
        - Drafted Offer: {{ $('AI Agent').item.json.output }}
        
        Click the link below to approve or reject this action:
        {{ $execution.resumeUrl }}
        ```
    *   *Note: n8n automatically computes the `$execution.resumeUrl` dynamic link dynamically based on the current execution ID.*

---

### Step 3: Inject the Webhook Wait Node
The workflow must suspend execution and wait for the manager's decision on the web form.

1.  Add a **Wait** node immediately after the Slack node.
2.  Double-click the Wait node and set:
    *   **Wait Amount:** `Wait for Webhook`
    *   **Respond with:** `Form`
3.  Under the **Form Fields** section, add two inputs:
    *   **Field 1 (Checkbox):**
        *   **Label:** `Approve transaction?`
        *   **Name:** `approved`
        *   **Required:** Yes
    *   **Field 2 (Textarea):**
        *   **Label:** `Reviewer Comments`
        *   **Name:** `comments`
        *   **Required:** No

---

### Step 4: Branch on Manager's Form Submission
Once the reviewer fills the form and submits, n8n resumes execution, passing the form fields as outputs.

1.  Add an **IF** (or Switch) node after the Wait node.
2.  Configure the condition:
    *   **Value 1:** `{{ $json.body.approved }}`
    *   **Operator:** `Equal` (Boolean)
    *   **Value 2:** `true`
3.  **True Branch (Action Approved):**
    *   Add a notification node (e.g., Slack or Gmail) confirming the discount was dispatched to the client.
4.  **False Branch (Action Rejected):**
    *   Add a node to send a message back stating: `"Action rejected. Reason: {{ $json.body.comments }}"`.

---

### Step 5: Establish the Global Error Handler
Create a safety net workflow that catches errors from this workflow or any other workspace nodes.

1.  Click the back arrow to go to the n8n dashboard and click **Create new workflow**.
2.  Rename this workflow to: `Global_Error_Handler`.
3.  Add the **Error Trigger** node as the entry node.
4.  Connect a **Slack** (or Gmail) node to the trigger.
5.  Double-click the Slack node and format the alert message:
    ```text
    🚨 WORKFLOW FAILURE ALERT 🚨
    *Workflow Name:* {{ $json.workflow.name }}
    *Execution ID:* {{ $json.execution.id }}
    *Failed Node:* {{ $json.execution.error.nodeName }}
    *Error Details:* {{ $json.execution.error.message }}
    ```
6.  Click **Save** and click the toggle switch in the top right to **Active** (enabling the background trigger).

---

### Step 6: Test the Integration
1.  Navigate back to `HITL_Safety_Agent`.
2.  Open the Chat preview and type: `"Draft a 20% discount for customer 501."`
3.  Send the message. Watch the execution log pause on the **Wait** node.
4.  Check your Slack channel or fetch the generated `resumeUrl` from n8n's execution details panel. Open the link in a browser.
5.  The n8n native Web Form will render. Check the "Approve transaction?" box, write `"Approved for VIP customer"`, and click **Submit**.
6.  Verify that n8n waken up, entered the True branch, and ran the completion node.
