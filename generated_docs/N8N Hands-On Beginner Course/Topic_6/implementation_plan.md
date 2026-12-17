# Implementation Plan: N8N Hands-On Beginner Course
## Topic 6: Data Transformation (Step-by-Step Guide)

This step-by-step guide walks you through cleaning, formatting, and mapping raw, unformatted data keys into a standardized target schema using core n8n node capabilities.

---

### Step 1: Create a New Workflow
1. Open your browser and navigate to your n8n workspace.
2. In the left-hand navigation menu, click **Workflows**.
3. Click the **Add workflow** button in the top-right corner.
4. Rename your workflow in the top-left corner to: `Topic 6 Data Transformation Workflow`.
5. Click the orange **Save** button.

---

### Step 2: Add and Configure the Manual Trigger Node
1. Click the **Add first step** button in the center of the canvas grid.
2. Search for and select the **When clicking "Test workflow"** node (Manual Trigger).

---

### Step 3: Add the First Edit Fields Node (Dirty Raw Data)
*We will use this node to simulate receiving unformatted input data from an external webhook or form submission.*
1. Click the output connector (`+` icon) on the right edge of the **Manual Trigger** node.
2. Search for and select the **Edit Fields (Set)** node.
3. Rename the node to `Dirty Raw Data`.
4. Double-click the node to open the configuration. Under the **Fields to Set** section, add the following three string fields:
   *   **Field 1 (String):**
       *   Name: `Raw_Name`
       *   Value: `   Jane DOE   ` *(Note the spaces at the start/end and the irregular casing)*
   *   **Field 2 (String):**
       *   Name: `contact_email`
       *   Value: `  JANE@Example.com ` *(Note the spaces and capital letters)*
   *   **Field 3 (String):**
       *   Name: `phone_number`
       *   Value: `  123-456-7890  ` *(Note the leading/trailing spaces)*
5. Close the configuration panel.

---

### Step 4: Run the Mock Node to Establish Input Data
1. Hover over the `Dirty Raw Data` node and click the small play icon (**Test step**).
2. The node will execute and turn green. This loads the dirty payload into n8n's memory for mapping.

---

### Step 5: Add the Second Edit Fields Node (Reformat & Map)
*Now we will create the clean, standardized fields and filter out the dirty original keys.*
1. Click the output connector (`+` icon) on the right edge of the `Dirty Raw Data` node.
2. Search for and add another **Edit Fields (Set)** node.
3. Rename this node to `Reformat & Map`.
4. Double-click the node to open the configuration panel.
5. **Exclude Original Fields:** Locate the **Include Other Input Fields** toggle switch. Switch it to **Disabled / Off**. 
   *(This is crucial—it filters out the old raw fields and ensures that only our clean mapped properties are sent to the final output).*
6. Under **Fields to Set**, configure these three fields:

   *   **Task A: Map name and standardize case (`cleanName`)**
       1. Click **Add Field** -> Select **String**.
       2. **Name:** `cleanName`
       3. **Value:** Type the following expression to remove spaces and set to uppercase:
          `{{ $json.Raw_Name.trim().toUpperCase() }}`
       4. *(This accesses Raw_Name, chains .trim() to strip whitespaces, and chains .toUpperCase() to format the letters).*

   *   **Task B: Map email and convert to lowercase (`cleanEmail`)**
       1. Click **Add Field** -> Select **String**.
       2. **Name:** `cleanEmail`
       3. **Value:** Type the following expression to remove spaces and set to lowercase:
          `{{ $json.contact_email.trim().toLowerCase() }}`

   *   **Task C: Map phone number and strip whitespaces (`cleanPhone`)**
       1. Click **Add Field** -> Select **String**.
       2. **Name:** `cleanPhone`
       3. **Value:** Type the following expression to strip spaces:
          `{{ $json.phone_number.trim() }}`

7. Close the configuration panel.

---

### Step 6: Test and Verify the Final Output
1. Click the large orange **Test workflow** button at the bottom-center of the canvas.
2. Check that all nodes display green success indicators.
3. Double-click the `Reformat & Map` node and inspect the **JSON** output.
4. The output must contain only the three new clean fields, formatted exactly as follows:
   ```json
   [
     {
       "cleanName": "JANE DOE",
       "cleanEmail": "jane@example.com",
       "cleanPhone": "123-456-7890"
     }
   ]
   ```
5. Click **Save** in the top-right corner to save your workflow.
