# Implementation Plan: N8N Hands-On Beginner Course
## Topic 14: Switch Node & Workflow Routing (Step-by-Step Guide)

This step-by-step guide walks you through using the Switch node in n8n to route workflow items down different paths based on multiple conditions. You will set up multiple mock user profiles, create custom comparison rules, configure a fallback route, and connect separate downstream nodes to handle each output port.

---

### Step 1: Create a New Workflow
1. Open your browser and log into your n8n workspace.
2. In the left navigation, click on **Workflows**.
3. Click the **Add workflow** button in the top-right corner.
4. Rename your workflow in the top-left corner to: `Topic 14 Switch Node Workflow`.
5. Click the orange **Save** button.

---

### Step 2: Configure the Mock Users Node
*We will configure mock data representing users with various roles.*
1. Click the **Add first step** button in the center of the canvas grid.
2. Search for and select the **When clicking "Test workflow"** node (Manual Trigger).
3. Click the output connector (`+` icon) on the right edge of the **Manual Trigger** node.
4. Search for and select the **Edit Fields (Set)** node.
5. Rename this node to `Mock Users`.
6. Double-click the node to configure it. Add four separate JSON objects representing users in the mock input block (or create them individually if parameters allow):
   *   **User 1:** `username` = `Alice`, `role` = `admin`
   *   **User 2:** `username` = `Bob`, `role` = `editor`
   *   **User 3:** `username` = `Charlie`, `role` = `viewer`
   *   **User 4:** `username` = `Dave`, `role` = `guest`
7. Close the configuration panel. Hover over the `Mock Users` node and click the **Test step** icon to run it and load the list into memory.

---

### Step 3: Add and Configure the Switch Node
*We will configure the Switch node to check roles and route users to one of 4 ports.*
1. Click the output connector (`+` icon) on the right edge of the `Mock Users` node.
2. Search for and select the **Switch** node.
3. Rename the node to `Route by Role`.
4. Double-click the node to configure its parameters:
   *   **Data Type:** Select **String** (since we are comparing text roles).
   *   **Value 1 (Value to test):** Click the expression button and enter `{{ $json.role }}`.
   *   **Routing Rules:**
       *   **Rule 1:**
           *   Operation: `Equal`
           *   Value 2: `admin`
           *   Output: `0`
       *   Click **Add Rule** to add the second rule:
       *   **Rule 2:**
           *   Operation: `Equal`
           *   Value 2: `editor`
           *   Output: `1`
       *   Click **Add Rule** to add the third rule:
       *   **Rule 3:**
           *   Operation: `Equal`
           *   Value 2: `viewer`
           *   Output: `2`
   *   **Fallback Route (Default):** Toggle **Fallback Route** to **On** (enabled). Set the fallback output port to `3`.
5. Close the configuration panel. Notice that the right edge of the `Route by Role` node now displays 4 output port dots (0, 1, 2, and 3).

---

### Step 4: Add and Connect Downstream Nodes
*We will configure individual destination nodes for each route.*
1. **Output Port 0 (Admin Access):**
   *   Click output port `0` (the top port).
   *   Select the **Edit Fields (Set)** node. Rename it to `Set Admin`.
   *   Configure it: add a string field `status` with value `Admin Access`.
2. **Output Port 1 (Editor Access):**
   *   Click output port `1`.
   *   Select the **Edit Fields (Set)** node. Rename it to `Set Editor`.
   *   Configure it: add a string field `status` with value `Editor Access`.
3. **Output Port 2 (Viewer Access):**
   *   Click output port `2`.
   *   Select the **Edit Fields (Set)** node. Rename it to `Set Viewer`.
   *   Configure it: add a string field `status` with value `Viewer Access`.
4. **Output Port 3 (Guest Access/Fallback):**
   *   Click output port `3` (the bottom port).
   *   Select the **Edit Fields (Set)** node. Rename it to `Set Guest`.
   *   Configure it: add a string field `status` with value `Guest Access`.

---

### Step 5: Run and Verify the Entire Workflow
1. Click the large orange **Test workflow** button at the bottom-center of the canvas.
2. Verify that all nodes run successfully and turn green.
3. Verify routing results by clicking each downstream node and inspecting their outputs:
   *   **`Set Admin` output:** Should show Alice with `Admin Access`.
   *   **`Set Editor` output:** Should show Bob with `Editor Access`.
   *   **`Set Viewer` output:** Should show Charlie with `Viewer Access`.
   *   **`Set Guest` output:** Should show Dave with `Guest Access`.
4. Click **Save** in the top-right corner to save your completed workflow.
