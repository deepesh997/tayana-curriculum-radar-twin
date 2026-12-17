# Implementation Plan: N8N AI Agent Advanced Hands-On Course
## Topic 6: Building Custom Tools via Workflow, Code, and API Nodes (Step-by-Step Guide)

This step-by-step guide walks you through building custom tools to extend your AI Agent's active capabilities. You will construct an inline JavaScript **Code Tool** to calculate ages from birthdates, configure an **HTTP API Tool** to fetch live user database details, write parameter validation schemas, and test the agent's multi-tool execution path.

---

### Step 1: Create the Baseline Canvas
1.  Open your n8n workspace editor and create a new workflow.
2.  Click **Add first node** and select **When Chat Message is received** trigger node.
3.  Add an **AI Agent** node under Advanced AI and connect the trigger.
4.  Attach your LLM model node (e.g. OpenAI Chat Model) to the agent. Set **Temperature** to `0.0`.
5.  Attach a **Window Buffer Memory** node to the agent's memory slot.

---

### Step 2: Build the Custom Code Tool (JavaScript)
Create a tool that computes age dynamically using JavaScript:
1.  On the **AI Agent** node block, locate the **Tools** slot port.
2.  Click the slot connector, search for **Code Tool**, and add it.
3.  Double-click the **Code Tool** sub-node to configure:
    *   **Name:** `calculate_age_tool`
    *   **Description:** `Use this tool to calculate a user's exact age from their birthdate string. The date input parameter must be formatted as YYYY-MM-DD.`
4.  Configure the **Properties (JSON Schema)**:
    *   Click **Add Property**:
        *   **Key:** `birthdate`
        *   **Type:** String
        *   **Description:** `The date of birth in YYYY-MM-DD format (e.g., 1994-08-25).`
        *   **Required:** Enabled (checked).
5.  In the **Code** script editor window, paste the following JavaScript logic:
    ```javascript
    // Parse the input date string
    const birthDate = new Date($input.birthdate);
    const today = new Date();
    
    // Calculate the difference in years
    let age = today.getFullYear() - birthDate.getFullYear();
    const monthDifference = today.getMonth() - birthDate.getMonth();
    
    // Adjust age if birth month/day has not occurred yet this year
    if (monthDifference < 0 || (monthDifference === 0 && today.getDate() < birthDate.getDate())) {
        age--;
    }
    
    // Return a clean text string for the agent observation
    return `Age calculated successfully: ${age} years old.`;
    ```

---

### Step 3: Build the Custom HTTP API Tool
Create a tool that queries an external REST API endpoint to retrieve mock user profiles:
1.  On the **AI Agent** node, click the **Tools** slot port again.
2.  Search for **HTTP Request** node and snap it on the canvas as a second tool.
3.  Double-click the **HTTP Request** tool node to configure:
    *   **Name:** `fetch_profile_tool`
    *   **Description:** `Use this tool to retrieve a customer's contact details, name, and company from the remote database using their unique customer ID.`
4.  Configure the **Properties (JSON Schema)**:
    *   Click **Add Property**:
        *   **Key:** `customer_id`
        *   **Type:** Integer
        *   **Description:** `The numeric customer ID (e.g. 1, 2, or 3) to look up in the CRM database.`
        *   **Required:** Enabled (checked).
5.  Configure the HTTP connection details:
    *   **Method:** `GET`
    *   **URL:** Click expression pin and write:
        `https://jsonplaceholder.typicode.com/users/{{ $input.customer_id }}`
6.  Scroll down to the **Response Data** parameters. In the **Output Formatting** (or Response transformation) field, format the return payload into a clean string expression:
    ```text
    "Profile found: Name: {{ $json.name }}, Email: {{ $json.email }}, Company: {{ $json.company.name }}"
    ```

---

### Step 4: Write the System Message and Guardrails
1.  Double-click the **AI Agent** node.
2.  In the **System Message** configuration box, write the following instructions:
    ```text
    You are a member profile support assistant.
    
    ## OPERATIONAL DIRECTIVES:
    * If a user shares their customer ID, you must call the fetch_profile_tool to look up their name and company details.
    * If you need to calculate their age, retrieve the birthdate from conversation history and call calculate_age_tool.
    * Combine the outputs of the tools to answer the user's questions in a clear, polite summary.
    ```

---

### Step 5: Execute Multi-Tool Test
Verify that the agent calls both tools in sequence to solve a single query:
1.  Open the Chat Message preview pane.
2.  Type: `"Hi, my customer ID is 2. Can you tell me my name and company, and also calculate my age if I was born on 1991-04-12?"`
3.  Click **Send**.
4.  Observe the background execution details:
    *   The agent should first call the **fetch_profile_tool** passing `customer_id: 2` -> retrieves the name "Ervin Howell" and company "Deckow-Crist".
    *   The agent should next call the **calculate_age_tool** passing `birthdate: "1991-04-12"` -> calculates the age.
    *   The agent should output the final merged response:
        *   *"Hello Ervin Howell, according to our files, you work at Deckow-Crist, and you are 35 years old."*
