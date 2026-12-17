# Implementation Plan: Prompt Engineering Hands-On Course
## Topic 1: Introduction to ChatGPT & Prompting Basics

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt%20Engineering%20Hands-On%20Course/Topic_1/requirement_document.md) | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt%20Engineering%20Hands-On%20Course/Topic_1/concept_guide.md) | **Step-by-Step Implementation Plan** | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt%20Engineering%20Hands-On%20Course/Topic_1/test_plan.md)

---

### 📋 Table of Contents
*   [Step 1: Register for a ChatGPT Account](#step-1-register-for-a-chatgpt-account)
*   [Step 2: Understand the ChatGPT User Interface](#step-2-understand-the-chatgpt-user-interface)
*   [Step 3: Execute the 5 Foundational Prompts](#step-3-execute-the-5-foundational-prompts)
*   [Step 4: Create the Basic Prompt Log Portfolio](#step-4-create-the-basic-prompt-log-portfolio)
*   [Step 5: Record and Upload your Loom Presentation](#step-5-record-and-upload-your-loom-presentation)
*   [Step 6: Organize and Push Deliverables to GitHub](#step-6-organize-and-push-deliverables-to-github)
*   [Step 7: Detailed Troubleshooting Guide](#step-7-detailed-troubleshooting-guide)

---

### Step 1: Register for a ChatGPT Account
To begin using generative AI models, establish a personal developer workspace on OpenAI's free public tier.

1.  Open your web browser and navigate to the ChatGPT login portal: `https://chatgpt.com/`.
2.  Click the **Sign Up** button.
3.  Enter your email address and click **Continue**, or sign up using your existing Google, Microsoft, or Apple account.
4.  If signing up with email, create a secure password and click **Continue**.
5.  Check your email inbox for a verification message from OpenAI. Click the verification link in the email.
6.  Complete the profile registration by entering your name and birthday, and verify your phone number via SMS if prompted.
7.  Verify that you are redirected to the ChatGPT main chat screen.

---

### Step 2: Understand the ChatGPT User Interface
Familiarize yourself with the workspace dashboard controls before running prompts.

1.  Locate the **Sidebar** on the left of your screen. This stores your conversation thread history.
2.  Locate the **New Chat** button (plus icon) in the top-left area. 
3.  Locate your user profile name/avatar at the bottom of the sidebar. Click it and navigate to **Settings** to verify your account email.
4.  Click the **New Chat** button to ensure your active workspace is cleared of any prior context.

---

### Step 3: Execute the 5 Foundational Prompts
Write and execute five direct-instruction prompts in ChatGPT, saving the inputs and outputs to a local scratch file.

#### Prompt 1: Text Summarization
*   **Goal:** Compress a long text block into exactly three key bullet points.
*   **Prompt Template:**
    ```text
    Summarize the text below in exactly three bullet points.
    
    Text: "Remote work has rapidly expanded, introducing both opportunities and obstacles for modern businesses. While remote employees benefit from increased flexibility and reduced commute times, managers often face communication barriers, tracking difficulties, and security risks associated with home networks."
    ```

#### Prompt 2: Information Extraction
*   **Goal:** Retrieve specific contact variables from an unstructured email block.
*   **Prompt Template:**
    ```text
    Extract the customer's name, email address, and order ID from the support request below.
    
    Support Request: "Hello FlexTime, my name is John Doe (john.doe@email.com). I haven't received my shipment updates for order FT-99881. Please check."
    ```

#### Prompt 3: Formatting Conversion
*   **Goal:** Restructure raw text points into a Markdown data table.
*   **Prompt Template:**
    ```text
    Convert the list of product prices below into a markdown table with two columns: "Item" and "Price".
    
    List:
    - Wireless Mouse: $25.00
    - Ergonomic Keyboard: $70.00
    - Insulated Water Bottle: $18.00
    ```

#### Prompt 4: Tone Editing
*   **Goal:** Shift a casual note into a professional B2B email.
*   **Prompt Template:**
    ```text
    Act as an Editor. Rewrite the draft text below to sound like a professional, polite B2B email sent to a client.
    
    Draft: "hey, sorry we are late on the report. it had bugs. we will send it tomorrow. thanks."
    ```

#### Prompt 5: Constraint-Driven Output
*   **Goal:** Rewrite a message under strict length limits without using target words.
*   **Prompt Template:**
    ```text
    Summarize the sentence below in under 20 words. Do not use the word "help" or "assist".
    
    Sentence: "Our customer success managers are available 24 hours a day to guide new users and resolve technical account disputes."
    ```

---

### Step 4: Create the Basic Prompt Log Portfolio
Organize your prompt configurations and raw ChatGPT outputs into a structured Markdown file.

1.  Create a local file on your computer named `basic_prompt_log.md`.
2.  Use clean GFM markdown structures. Organize your 5 tasks using headings, prompt templates inside code blocks, and the final outputs:
    ```markdown
    # Foundational Prompt Log
    
    ## Task 1: Text Summarization
    ### Prompt Input
    ` [Insert Prompt 1 text here] `
    ### ChatGPT Output
    [Insert the raw text returned by ChatGPT here]
    
    ## Task 2: Information Extraction
    ...
    ```

---

### Step 5: Record and Upload your Loom Presentation
Record a short video to demonstrate your workspace verification and prompting capabilities.

1.  Log in to Loom at `https://www.loom.com/` and open the recording dashboard.
2.  Configure screen-share and webcam options.
3.  Keep your presentation focused and within a **1.5 to 2.5-minute** duration:
    *   **0:00 - 0:30:** Introduce yourself (state your name and that you are validating Lesson 1: ChatGPT basics).
    *   **0:30 - 1:00:** Show your ChatGPT workspace. Open the profile menu or hover over the settings sidebar to confirm your active username.
    *   **1:00 - 2:00:** Copy Prompt 1 (Summarization) from your log file, paste it live into ChatGPT, and click submit. Show the output rendering.
    *   **2:00 - 2:15:** Say thank you, stop the recording, and copy the public Loom share link.

---

### Step 6: Organize and Push Deliverables to GitHub
Establish your public repository pipeline.

1.  Create a local folder on your computer named `prompt-engineering-basics`.
2.  Save the following files in the directory:
    *   `basic_prompt_log.md` (Your completed log of the 5 tasks).
    *   `README.md` (Contains: Project Title, your name, and the **Loom video URL**).
3.  Open a terminal inside the folder and run:
    ```bash
    git init
    git add .
    git commit -m "Initialize Prompt Engineering Basics project"
    git branch -M main
    git remote add origin https://github.com/YOUR_USERNAME/prompt-engineering-basics.git
    git push -u origin main
    ```
4.  Confirm your repository is public and viewable from an incognito tab.

---

### Step 7: Detailed Troubleshooting Guide

| Issue | Root Cause | Solution |
| :--- | :--- | :--- |
| **OpenAI Signup blocks email** | Temporary or flagged email domains. | OpenAI blocks ephemeral email generators. Use a standard personal email provider (e.g. Gmail, Outlook, Yahoo) to complete signup. |
| **Loom share link asks for login** | Private sharing settings. | Open the video's sharing settings in Loom and ensure it is set to **"Anyone with the link can view"** instead of restricted workspace access. |
| **Markdown tables don't render** | Missing blank line separators. | In Markdown, you must have a blank line preceding any table structures, and you must include the alignment line (e.g. `| :--- | :--- |`) below the header row. |
