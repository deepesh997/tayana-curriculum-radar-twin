# Implementation Plan: N8N Hands-On Beginner Course
## Topic 1: Create Your First Workflow (Step-by-Step Guide)

This beginner-friendly guide walks you through building your very first workflow in n8n. No coding or prior experience is required. 

---

### Step 1: Open a New Workflow Canvas
1. Open your web browser and navigate to your n8n workspace URL.
2. In the left-hand navigation sidebar, click on **Workflows**.
3. Click on the **Add workflow** button in the top-right corner. 
   *(This opens a clean, blank editor grid with a default trigger placeholder or starting button).*

---

### Step 2: Name and Save Your Workflow
*It is best practice to name your workflows immediately so you can organize them.*
1. In the top-left corner of the canvas screen, click on the default workflow name (usually something like *My new workflow*).
2. Type in the new name: `My First N8N Workflow`.
3. Press **Enter** or click outside the text box to save the name.
4. Click the orange **Save** button in the top-right corner of the screen.

---

### Step 3: Add the Manual Trigger Node
*A trigger is the starting point of any workflow. The **Manual Trigger** allows you to start the execution by clicking a button.*
1. Click the **Add first step** button (the large `+` icon in the center of the canvas).
2. A search panel will slide open from the right.
3. Type `Manual` in the search bar.
4. Select the **When clicking "Test workflow"** node (this is the **Manual Trigger** node).
5. The node will appear on your canvas.

---

### Step 4: Add the Action Node (Edit Fields)
*Now, we will add a node that creates some simple data for our workflow.*
1. Hover your mouse over the right side of your **Manual Trigger** node. You will see a small gray `+` icon appear on the node's output connector.
2. Click the `+` icon.
3. In the search panel, type `Edit Fields` (or `Set`).
4. Select the **Edit Fields (Set)** node under the *Data* category.
5. The **Edit Fields (Set)** node will appear on the canvas, and n8n will automatically connect it to your Manual Trigger node with an arrow.

---

### Step 5: Configure the Action Node
*We need to tell the Edit Fields node what data to create. We will configure it to create a greeting message.*
1. Double-click the **Edit Fields (Set)** node on your canvas. This opens the node's **Configuration Panel** on the right side of the screen.
2. Look at the configuration panel. Under the **Fields to Set** section:
   * Click on the **Add Field** button.
   * Select **String** from the dropdown menu (since we are creating text data).
3. Two input text fields will appear:
   * **Name:** Type `greeting` in this box (all lowercase).
   * **Value:** Type `Hello, n8n!` in this box.
4. Close the Configuration Panel by clicking the **X** in the top-right corner of the panel, or click back on the empty canvas grid.

---

### Step 6: Connect Nodes (If Not Automatically Connected)
*If your nodes are not connected, you can connect them manually:*
1. Locate the circular output dot on the right edge of the **Manual Trigger** node.
2. Click and hold that dot, then drag a line to the input dot on the left edge of the **Edit Fields (Set)** node.
3. Release the mouse button. You should now see an arrow connecting the two nodes.

---

### Step 7: Test and Execute the Workflow
1. Look at the bottom-center of your canvas editor.
2. Click the large orange button labeled **Test workflow**.
3. You will see a progress highlight pass through the nodes.
4. Once completed:
   * Both nodes will display a **green checkmark** indicating a successful run.
   * A panel will show up on the right displaying the output data.
5. Select the **Edit Fields (Set)** node to view its output. Switch the output viewing mode between **Table**, **JSON**, and **Schema** to see:
   ```json
   [
     {
       "greeting": "Hello, n8n!"
     }
   ]
   ```

---

### Step 8: Final Save
1. In the top-right corner of the screen, click the **Save** button (or press `Ctrl + S` on Windows / `Cmd + S` on Mac) to save your successful workflow.
