# Implementation Plan: N8N Hands-On Beginner Course
## Topic 4: JSON & Data Structure Basics (Step-by-Step Guide)

This beginner-friendly guide walks you through understanding how n8n represents data as JSON objects and arrays, navigating nested JSON in the data panels, and writing expressions to extract values from nested structures.

---

### Step 1: Create a New Workflow
1. Navigate to your n8n workspace in your web browser.
2. In the left-hand navigation menu, click **Workflows**.
3. Click on the **Add workflow** button in the top-right corner to open a blank canvas.
4. Rename your workflow in the top-left corner to: `Topic 4 JSON Basics Workflow`.
5. Click the orange **Save** button in the top right.

---

### Step 2: Add and Configure the Manual Trigger Node
1. Click the **Add first step** button in the center of the canvas grid.
2. In the search bar on the right, type `Manual`.
3. Select the **When clicking "Test workflow"** node (Manual Trigger).
4. The node will appear on the canvas.

---

### Step 3: Add a Code Node (Generate Nested JSON)
*Since we want to learn how to navigate nested structures and arrays, we will use a Code node to output a sample customer profile payload.*
1. Click the output connector (`+` icon) on the right edge of the **Manual Trigger** node.
2. In the search panel, type `Code`.
3. Select the **Code** node. It will be added to the canvas and connected.
4. Double-click the **Code** node to open its configuration panel.
5. Rename the node to `Mock Nested JSON Data` by clicking the edit pencil next to the node's name at the top of the panel.
6. Make sure the **Language** parameter is set to **JavaScript** and the **Mode** is set to **Run once for all items** (or **Run once for each item**).
7. In the code editor area, replace the default code completely with the following snippet:
   ```javascript
   return {
     customer: {
       name: "Jane Doe",
       email: "jane@example.com",
       address: {
         city: "New York",
         zipcode: "10001"
       }
     },
     orders: [
       { id: 101, total: 45.99 },
       { id: 102, total: 12.50 }
     ],
     status: "active"
   };
   ```
8. Close the configuration panel or click back on the canvas.

---

### Step 4: Run the Code Node and Inspect the Data Panel
*Before we extract values, let's explore how n8n represents this nested data structure.*
1. Hover over the `Mock Nested JSON Data` node and click the small play icon (**Test step**).
2. The node will highlight in green on success, and the execution details panel will open on the right.
3. Observe the three output views in the data panel:
   *   **JSON View:**
       *   Click on **JSON** at the top of the output panel.
       *   You will see the raw structure. Notice the curly braces `{}` surrounding `customer` indicating a **JSON Object** (a single item with key-value pairs).
       *   Notice the square brackets `[]` surrounding `orders` indicating a **JSON Array** (a list of items/objects).
       *   Click the arrow icons next to `customer` and `orders` to expand and collapse the nested contents.
   *   **Table View:**
       *   Click on **Table**.
       *   Observe how n8n represents nested values. The `customer` cell contains `[Object]` and `orders` contains `[Array]`, showing they are nested.
   *   **Schema View:**
       *   Click on **Schema**.
       *   Observe the structural types: `status` is a `String`, `customer` is an `Object`, and `orders` is an `Array`.

---

### Step 5: Add the Edit Fields Node to Extract Values
*Now, we will write expressions to extract nested values and index elements into a flat JSON object.*
1. Click the output connector (`+` icon) of the `Mock Nested JSON Data` node.
2. Search for `Edit Fields` and select the **Edit Fields (Set)** node.
3. Rename the node to `Extract Values`.
4. Double-click the node to open the configuration. Under **Fields to Set**, add the following three fields:

   *   **Task A: Access a single nested value (`customerName`)**
       1. Click **Add Field** -> Select **String**.
       2. **Name:** Type `customerName`.
       3. **Value:** Locate the **INPUT** pane on the left side of the screen. Expand `customer` and drag the `name` field directly into the Value text box.
       4. The value field will auto-populate with the expression: `{{ $json.customer.name }}`.

   *   **Task B: Access a nested value inside another object (`cityOfCustomer`)**
       1. Click **Add Field** -> Select **String**.
       2. **Name:** Type `cityOfCustomer`.
       3. **Value:** In the **INPUT** pane, expand `customer`, then expand `address`. Drag the `city` field into the Value text box.
       4. The value field will show: `{{ $json.customer.address.city }}`.
       5. *(This is dot notation: moving from $json -> customer -> address -> city).*

   *   **Task C: Access an item inside a JSON Array (`firstOrderTotal`)**
       1. Click **Add Field** -> Select **Number**.
       2. **Name:** Type `firstOrderTotal`.
       3. **Value:** Since arrays contain multiple ordered elements, we reference them by index starting at `0`. Type the following expression directly into the Value box:
          `{{ $json.orders[0].total }}`
       4. *(This expression accesses the 'orders' array, extracts the first item [index 0], and reads the 'total' field).*

5. Close the configuration panel.

---

### Step 6: Test and Verify the Final Output
1. Click the large orange **Test workflow** button at the bottom-center of the canvas.
2. Verify both nodes display green checkmarks indicating success.
3. Open the output viewer of the `Extract Values` node and switch to the **JSON** view.
4. The output must contain a flat JSON structure matching this payload:
   ```json
   [
     {
       "customerName": "Jane Doe",
       "cityOfCustomer": "New York",
       "firstOrderTotal": 45.99
     }
   ]
   ```
5. Click the **Save** button (or press `Ctrl + S` / `Cmd + S`) to save your completed workflow.
