# Implementation Plan: N8N Hands-On Beginner Course
## Topic 5: Expressions & Variables (Step-by-Step Guide)

This guide walks you through dynamic expressions in n8n, demonstrating how to combine strings, manipulate text casing, and parse/format dates using N8N's built-in date helpers.

---

### Step 1: Create a New Workflow
1. Navigate to your n8n workspace in your web browser.
2. In the left-hand navigation menu, click **Workflows**.
3. Click on the **Add workflow** button in the top-right corner to open a blank canvas.
4. Rename your workflow in the top-left corner to: `Topic 5 Expressions Workflow`.
5. Click the orange **Save** button in the top right.

---

### Step 2: Add and Configure the Manual Trigger Node
1. Click the **Add first step** button in the center of the canvas grid.
2. In the search bar on the right, type `Manual`.
3. Select the **When clicking "Test workflow"** node (Manual Trigger).

---

### Step 3: Add the First Edit Fields Node (Set Student Info)
*We will use this node to initialize our mock learner parameters.*
1. Click the output connector (`+` icon) on the right edge of the **Manual Trigger** node.
2. In the search panel, type `Edit Fields` and select the **Edit Fields (Set)** node.
3. Rename this node to `Set Student Info` by clicking the edit pencil next to its name at the top of the details panel.
4. Under the **Fields to Set** section, add the following three fields:
   *   **Field 1 (String):**
       *   Click **Add Field** -> Select **String**.
       *   **Name:** `firstName`
       *   **Value:** `alex`
   *   **Field 2 (String):**
       *   Click **Add Field** -> Select **String**.
       *   **Name:** `lastName`
       *   **Value:** `smith`
   *   **Field 3 (String):**
       *   Click **Add Field** -> Select **String**.
       *   **Name:** `birthDate`
       *   **Value:** `1998-04-12T10:15:30.000Z`
5. Close the configuration panel.

---

### Step 4: Run the First Node to Generate Input Data
*Before writing our dynamic expressions, we must run the input node so that the variable names are available in the editor's auto-completion panels.*
1. Hover over the `Set Student Info` node and click the small play icon (**Test step**).
2. The node will execute and turn green, indicating the inputs are ready.

---

### Step 5: Add the Second Edit Fields Node (Format and Transform)
*We will use this node to execute string and date operations inside N8N expressions.*
1. Click the output connector (`+` icon) on the right edge of the `Set Student Info` node.
2. Search for and select another **Edit Fields (Set)** node.
3. Rename this node to `Format and Transform`.
4. Double-click the node to open the configuration panel. Under **Fields to Set**, configure these three fields:

   *   **Task A: Combine Strings and Convert Case (`fullNameUpperCase`)**
       1. Click **Add Field** -> Select **String**.
       2. **Name:** Type `fullNameUpperCase`.
       3. **Value:** We want to combine `firstName` and `lastName` with a space, and convert them to uppercase:
          *   In the value input box, write the following expression:
              `{{ ($json.firstName + ' ' + $json.lastName).toUpperCase() }}`
          *   *(This uses standard JavaScript concatenation and converts the output to uppercase).*

   *   **Task B: Parse and Format an ISO Date String (`formattedBirthDate`)**
       1. Click **Add Field** -> Select **String**.
       2. **Name:** Type `formattedBirthDate`.
       3. **Value:** We want to convert the ISO birthdate string into a readable representation:
          *   In the value input box, write the following expression:
              `{{ $dateTime.fromISO($json.birthDate).toFormat('MMMM dd, yyyy') }}`
          *   *(This uses N8N's global $dateTime helper to parse the birthDate string with Luxon, and format it to 'April 12, 1998').*

   *   **Task C: Generate the Current Date (`processedDate`)**
       1. Click **Add Field** -> Select **String**.
       2. **Name:** Type `processedDate`.
       3. **Value:** We want to fetch the current system date and format it as year-month-day:
          *   In the value input box, write the following expression:
              `{{ $now.toFormat('yyyy-MM-dd') }}`
          *   *(This uses N8N's global $now helper to obtain the current timestamp and formats it).*

5. Close the configuration panel.

---

### Step 6: Test and Verify the Final Output
1. Click the orange **Test workflow** button at the bottom-center of the canvas.
2. Once executed successfully, double-click the `Format and Transform` node and switch to the **JSON** output view.
3. The resulting JSON output should look like this (with `processedDate` showing the actual date of your test execution):
   ```json
   [
     {
       "firstName": "alex",
       "lastName": "smith",
       "birthDate": "1998-04-12T10:15:30.000Z",
       "fullNameUpperCase": "ALEX SMITH",
       "formattedBirthDate": "April 12, 1998",
       "processedDate": "2026-06-23"
     }
   ]
   ```
4. Click **Save** in the top-right corner to save your workflow.
