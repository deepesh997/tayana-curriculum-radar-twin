# Implementation Plan: N8N Hands-On Beginner Course
## Topic 10: Gmail Integration (Step-by-Step Guide)

This step-by-step guide walks you through connecting n8n to Gmail to send personalized emails automatically using dynamic content. You will configure credentials, set up the send message operation, and construct expressions to dynamically insert the recipient's email address and name into the email subject and body.

---

### Step 1: Create a New Workflow
1. Open your browser and log into your n8n workspace.
2. In the left navigation, click on **Workflows**.
3. Click the **Add workflow** button in the top-right corner.
4. Rename your workflow in the top-left corner to: `Topic 10 Gmail Integration Workflow`.
5. Click the orange **Save** button.

---

### Step 2: Configure the Mock Input Data Node
*We will configure mock data to represent a recipient's details.*
1. Click the **Add first step** button in the center of the canvas grid.
2. Search for and select the **When clicking "Test workflow"** node (Manual Trigger).
3. Click the output connector (`+` icon) on the right edge of the **Manual Trigger** node.
4. Search for and select the **Edit Fields (Set)** node.
5. Rename this node to `Mock Customer Data`.
6. Double-click the node to open the configuration. Under **Fields to Set**, add the following two string fields:
   *   **Field 1 (String):**
       *   Name: `customerName`
       *   Value: `Alice Smith`
   *   **Field 2 (String):**
       *   Name: `customerEmail`
       *   Value: *[Your own email address, or a test email address you can access]*
7. Close the configuration panel. Hover over the `Mock Customer Data` node and click the small play icon (**Test step**) to load the payload.

---

### Step 3: Configure Your Gmail Credentials in N8N
1. In the Gmail node, or in the left sidebar under **Credentials**, verify you have a Gmail OAuth2 credential configuration.
2. If you need to create one, click **Add Credential**, search for **Gmail OAuth2 API**, and follow the authorization prompt to link your Google account.
3. Once authorized and marked with a green checkmark, it is ready for use.

---

### Step 4: Add the Gmail Send Email Node
1. Click the output connector (`+` icon) on the right edge of the `Mock Customer Data` node.
2. Search for and select the **Gmail** node.
3. Rename the node to `Send Personalized Email`.
4. Double-click the node to configure it:
   *   **Credential Type:** Select your configured Google Gmail credentials.
   *   **Resource:** Select `Message`.
   *   **Operation:** Select `Send`.

---

### Step 5: Configure Dynamic Expressions
*We will map parameters dynamically from the preceding Mock Customer Data node using expressions.*
1. In the **To** (Recipient) field:
   *   Click the expression selector or type `{{ $json.customerEmail }}`.
2. In the **Subject** field:
   *   Type the text: `Welcome to N8N Course, ` and then add the expression: `{{ $json.customerName }}!`
   *   The combined field will look like: `Welcome to N8N Course, {{ $json.customerName }}!`
3. In the **Email Type** field:
   *   Select `Plain Text`.
4. In the **Body** (Message content) field:
   *   Type a personalized greeting using expressions:
     ```text
     Hi {{ $json.customerName }},

     Congratulations on completing Topic 10 of the N8N Hands-On Beginner Course!

     This personalized email was sent automatically using dynamic content from a previous node.

     Best regards,
     Your Automation Engine
     ```
5. Close the configuration panel.

---

### Step 6: Run and Verify the Entire Workflow
1. Click the large orange **Test workflow** button at the bottom-center of the canvas.
2. Once all nodes turn green, check the inbox of the recipient email address you specified in the `Mock Customer Data` node.
3. Verify that:
   *   The email was delivered successfully.
   *   The subject line is resolved to: `Welcome to N8N Course, Alice Smith!`.
   *   The body of the email addresses Alice by name.
4. Click **Save** in the top-right corner to save your completed workflow.
