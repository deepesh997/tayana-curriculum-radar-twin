# Implementation Plan: N8N Hands-On Beginner Course
## Topic 13: IF Node & Conditional Logic (Step-by-Step Guide)

This step-by-step guide walks you through using the IF node in n8n to filter and route items based on dynamic conditions. You will set up mock order items, establish a conditional routing rule using numeric comparisons, and connect separate actions to the True and False outputs.

---

### Step 1: Create a New Workflow
1. Open your browser and log into your n8n workspace.
2. In the left navigation, click on **Workflows**.
3. Click the **Add workflow** button in the top-right corner.
4. Rename your workflow in the top-left corner to: `Topic 13 IF Node Workflow`.
5. Click the orange **Save** button.

---

### Step 2: Configure the Mock Orders Node
*We will configure mock data to represent multiple orders with different totals.*
1. Click the **Add first step** button in the center of the canvas grid.
2. Search for and select the **When clicking "Test workflow"** node (Manual Trigger).
3. Click the output connector (`+` icon) on the right edge of the **Manual Trigger** node.
4. Search for and select the **Edit Fields (Set)** node.
5. Rename this node to `Mock Orders`.
6. Double-click the node to configure it.
7. Change the **Mode** parameter to **JSON** (if available) or construct the array parameters. If using the default n8n parameters, you can add multiple items by adding two JSON objects in the code editor, or set the fields to:
   *   **Item 1:**
       *   Name: `customerName` = `Alice`
       *   Value: `orderValue` = `150`
   *   **Item 2:**
       *   Name: `customerName` = `Bob`
       *   Value: `orderValue` = `75`
   *(Ensure you run the node once to load the items into the active execution memory).*

---

### Step 3: Add and Configure the IF Node
*We will evaluate whether each order value qualifies the customer for VIP status (Threshold: 100).*
1. Click the output connector (`+` icon) on the right edge of the `Mock Orders` node.
2. Search for and select the **IF** node.
3. Rename the node to `Check Order VIP Status`.
4. Double-click the node to configure its conditions:
   *   Click the **Add Condition** button.
   *   Select **Number** from the condition type list (since we are comparing numeric currency values).
   *   **Value 1 (Input 1):** Click the expression button and select or type `{{ $json.orderValue }}`.
   *   **Operator:** Select **`is greater than or equal to`** (or `>=`).
   *   **Value 2 (Input 2):** Type `100`.
5. Close the configuration panel.

---

### Step 4: Add and Connect Downstream Nodes
*We need distinct actions for qualifying and non-qualifying orders.*
1. Find the two output connection dots on the right edge of the `Check Order VIP Status` node: the top connector represents **true**, and the bottom connector represents **false**.
2. **True Branch Setup:**
   *   Click the **true** (top) connector of the IF node.
   *   Search for and select the **Edit Fields (Set)** node.
   *   Rename this node to `Set VIP`.
   *   Double-click to configure it: add a string field named `status` and set its value to `VIP`.
3. **False Branch Setup:**
   *   Click the **false** (bottom) connector of the IF node.
   *   Search for and select another **Edit Fields (Set)** node.
   *   Rename this node to `Set Regular`.
   *   Double-click to configure it: add a string field named `status` and set its value to `Regular`.

---

### Step 5: Run and Verify the Entire Workflow
1. Click the large orange **Test workflow** button at the bottom-center of the canvas.
2. Verify that all nodes run successfully and turn green.
3. Click the `Set VIP` node and check the output:
   *   You should see one item: `customerName` = `Alice`, `orderValue` = `150`, `status` = `VIP`.
4. Click the `Set Regular` node and check the output:
   *   You should see one item: `customerName` = `Bob`, `orderValue` = `75`, `status` = `Regular`.
5. Click **Save** in the top-right corner to save your completed workflow.
