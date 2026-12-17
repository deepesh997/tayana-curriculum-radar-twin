# Implementation Plan: N8N Hands-On Beginner Course
## Topic 15: Split in Batches & Basic Error Handling (Step-by-Step Guide)

This step-by-step guide walks you through using the Split in Batches node to loop through datasets in smaller groups, and how to apply the Continue on Fail setting to ensure individual item errors do not crash the workflow execution.

---

### Step 1: Create a New Workflow
1. Open your browser and log into your n8n workspace.
2. In the left navigation, click on **Workflows**.
3. Click the **Add workflow** button in the top-right corner.
4. Rename your workflow in the top-left corner to: `Topic 15 Split in Batches Workflow`.
5. Click the orange **Save** button.

---

### Step 2: Configure the Mock Items List Node
*We will generate an array of 5 items, inserting a faulty URL to simulate an API outage.*
1. Click the **Add first step** button in the center of the canvas grid.
2. Search for and select the **When clicking "Test workflow"** node (Manual Trigger).
3. Click the output connector (`+` icon) on the right edge of the **Manual Trigger** node.
4. Search for and select the **Edit Fields (Set)** node.
5. Rename this node to `Mock Items List`.
6. Double-click the node to configure it. Set up the input array containing 5 elements with a `url` field:
   *   **Item 1:** `url` = `https://jsonplaceholder.typicode.com/posts/1`
   *   **Item 2:** `url` = `https://jsonplaceholder.typicode.com/posts/1`
   *   **Item 3:** `url` = `https://invalid-url-domain-does-not-exist.xyz/` (faulty URL)
   *   **Item 4:** `url` = `https://jsonplaceholder.typicode.com/posts/1`
   *   **Item 5:** `url` = `https://jsonplaceholder.typicode.com/posts/1`
7. Close the configuration panel and test this step to load the array.

---

### Step 3: Add the Split in Batches Node
*We will partition our array of 5 items into batches of 2.*
1. Click the output connector (`+` icon) on the right edge of the `Mock Items List` node.
2. Search for and select the **Split in Batches** node.
3. Double-click the node to configure it:
   *   **Batch Size:** Set to `2`.
4. Close the configuration panel. Notice the node has two output connectors:
   *   The top port represents the active **Loop** branch.
   *   The bottom port represents the **Done** branch.

---

### Step 4: Add the HTTP Request Node inside the Loop
1. Click the **Loop** (top) connector of the Split in Batches node.
2. Search for and select the **HTTP Request** node.
3. Rename the node to `Fetch Details`.
4. Double-click the node to configure it:
   *   **Method:** Select `GET`.
   *   **URL:** Click the expression selector and enter `{{ $json.url }}`.
   *   **Authentication:** Select `None`.

---

### Step 5: Configure Continue on Fail
*We must tell n8n not to crash the entire workflow if the HTTP Request node encounters a bad URL.*
1. While still inside the `Fetch Details` node configuration panel, click the **Settings** tab (represented by a gear icon at the top of the node panel).
2. Look for the **On Error** (or *Continue on Fail*) option.
3. Set the parameter value to **`Continue`** (or toggle the switch to **On** / enable *Continue on Fail*).
4. Close the configuration panel.

---

### Step 6: Connect the Feedback Loop
1. To make a loop, we must return items to the Split in Batches node.
2. Click the output connector of the `Fetch Details` node.
3. Drag the connection line and drop it onto the **input connector** (left side) of the **Split in Batches** node.
4. Verify that n8n shows a looping line indicating the flow will return to get the next batch.

---

### Step 7: Add a Done Branch Node
1. Click the **Done** (bottom) connector of the Split in Batches node.
2. Search for and select the **Edit Fields (Set)** node.
3. Rename this node to `Compile Final List`.
4. Double-click to configure it: add a string field `status` with value `All Batches Processed`.
5. Close the configuration panel.

---

### Step 8: Run and Verify the Entire Workflow
1. Click the large orange **Test workflow** button.
2. Observe the execution path:
   *   The loop executes 3 times (Batch 1: 2 items, Batch 2: 2 items, Batch 3: 1 item).
   *   During the second loop (containing the invalid URL), the `Fetch Details` node shows a warning warning icon (due to the HTTP failure), but does not stop.
   *   The execution continues successfully to the third batch.
   *   Once all 5 items are processed, the workflow completes via the **Done** path, executing the `Compile Final List` node.
3. Click **Save** in the top-right corner to save your workflow.
