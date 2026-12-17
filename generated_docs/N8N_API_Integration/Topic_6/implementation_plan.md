# Implementation Plan: N8N Hands-On API Integration Course
## Topic 6: Handling API Responses, Errors, and Rate Limits (Step-by-Step Guide)

This step-by-step guide walks you through configuring request retry options and "Continue on Fail" settings in the HTTP Request node, designing a page-offset pagination loop with safety bounds, introducing Wait nodes to pace requests, and configuring a global Error Trigger workflow to send alerts.

---

### Step 1: Configure HTTP Request Retries
To handle transient network drops or temporary server timeouts without crashing your workflow, configure retries:
1. In your n8n workspace, create a new workflow canvas.
2. Add a **Manual Trigger** node.
3. Connect a new **HTTP Request** node to the trigger. Rename the node to `Call Flaky API`.
4. In the node configuration panel:
   *   **Method:** `GET`
   *   **URL:** `https://postman-echo.com/status/500` *(This endpoint deliberately returns an HTTP 500 error for testing).*
5. Click the **Settings** tab in the node sidebar:
   *   **On Fail / Error Handling:** Change the default selection to **Retry**.
   *   **Max Retries:** Set to `3` (attempt the request 3 times before failing).
   *   **Retry Delay (ms):** Set to `2000` (wait 2 seconds between attempts).
6. Click **Test step** and monitor execution logs; n8n will retry the request with 2-second delays.

---

### Step 2: Implement "Continue on Fail" Error Bypasses
If a node's data is non-critical, you can prevent the entire workflow from stopping by allowing execution to continue:
1. Change the URL of `Call Flaky API` to a non-existent path to trigger a 404:
   `https://jsonplaceholder.typicode.com/invalid-route-9988`
2. Open the **Settings** tab in the node sidebar:
   *   Toggle the **Continue on Fail** (or **On Error**) setting to **Continue (using error output)**.
3. Click **Test step**.
4. Observe the result: instead of showing a red execution failure, the node shows a yellow warning and passes a JSON object containing error parameters (such as `message`, `status`, and `code`) to the next node in the path.

---

### Step 3: Build an Automated Pagination Loop (Page Offset)
To fetch large lists of users across multiple pages from a mock API, we will build a page-offset loop:
1. Add an **Edit Fields (Set)** node named `Initialize Page`. Connect it to the Manual Trigger.
   *   **Fields to Add:** Number: `currentPage` | Value: `1`.
2. Add a new **HTTP Request** node connected to `Initialize Page`. Rename this node to `Fetch User Page`.
   *   **Method:** `GET`
   *   **URL:** `https://reqres.in/api/users?page={{ $json.currentPage }}`
3. Connect an **If** node to the output of `Fetch User Page`.
   *   **Conditions:** Check if Number: `{{ $json.data.length }}` is greater than `0`.
4. From the **True** branch of the If node, connect an **Edit Fields (Set)** node named `Increment Page`.
   *   **Fields to Add:** Number: `currentPage` | Value (Expression): `{{ $('Fetch User Page').item.json.currentPage + 1 }}`
5. Connect the output of `Increment Page` back to the input of `Fetch User Page` to complete the loop.
6. Connect the **False** branch of the If node to a **No Operation (No-Op)** node representing loop completion.
7. *Warning: In your `Fetch User Page` node settings, set a safety constraint by toggling **Limit Loop Iterations** (or adding a loop counter check in the If node) to a maximum of `5` to prevent infinite execution runs.*

---

### Step 4: Pace Requests to Prevent Rate-Limiting Blocks
To respect API rate limits (e.g. 1 call per second), introduce a pacing delay inside the loop:
1. Drag a new **Wait** node onto your canvas.
2. Insert it in the loop line between the **Increment Page** node and the **Fetch User Page** node.
3. Configure the Wait settings:
   *   **Wait Amount:** `1`
   *   **Wait Unit:** `Seconds`
4. Now, every iteration of the pagination loop will pause for 1 second before requesting the next page.

---

### Step 5: Implement a Global Error Trigger Workflow
When an unhandled error occurs, n8n can trigger a separate, dedicated alerting workflow:
1. Create a new, blank workflow in your n8n console.
2. Add an **Error Trigger** node as the start node.
3. Connect it to an **Edit Fields (Set)** node named `Format Error Alert`.
4. Configure the variables:
   *   **String:** `failedWorkflowId` | Expression: `{{ $json.workflow.id }}`
   *   **String:** `failedWorkflowName` | Expression: `{{ $json.workflow.name }}`
   *   **String:** `failedNode` | Expression: `{{ $json.execution.error.nodeName }}`
   *   **String:** `errorMessage` | Expression: `{{ $json.execution.error.message }}`
5. Save this workflow as `Global Error Handler`.
6. Return to your main workflow canvas, click the gear icon in the top-right corner to open **Workflow Settings**:
   *   Under **Error Workflow**, select `Global Error Handler` from the dropdown list.
7. Save the main workflow. If any unhandled node fails, it will now trigger the error workflow automatically.
