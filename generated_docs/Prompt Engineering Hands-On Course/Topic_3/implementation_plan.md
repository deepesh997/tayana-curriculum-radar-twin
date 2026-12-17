# Implementation Plan: Prompt Engineering Hands-On Course
## Topic 3: Customer Support Prompting Architecture & Empathy Modeling

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt%20Engineering%20Hands-On%20Course/Topic_3/requirement_document.md) | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt%20Engineering%20Hands-On%20Course/Topic_3/concept_guide.md) | **Step-by-Step Implementation Plan** | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt%20Engineering%20Hands-On%20Course/Topic_3/test_plan.md)

---

### 📋 Table of Contents
*   [Step 1: Define Company Policy Guidelines & Workspace](#step-1-define-company-policy-guidelines--workspace)
*   [Step 2: Design the Intent Classifier Prompt (Stage 1)](#step-2-design-the-intent-classifier-prompt-stage-1)
*   [Step 3: Design the B2B Support Responder Prompt (Stage 2 - CARE)](#step-3-design-the-b2b-support-responder-prompt-stage-2---care)
*   [Step 4: Design the Self-Verification Prompt (Stage 3 - Reflection)](#step-4-design-the-self-verification-prompt-stage-3---reflection)
*   [Step 5: Create the Escalation Flow and Ticket Prompt](#step-5-create-the-escalation-flow-and-ticket-prompt)
*   [Step 6: Design the Conversation Summarizer Prompt](#step-6-design-the-conversation-summarizer-prompt)
*   [Step 7: Run and Document Sample Customer Conversations](#step-7-run-and-document-sample-customer-conversations)
*   *   [Scenario A: Successful Policy Resolution (Email Change)](#scenario-a-successful-policy-resolution-email-change)
    *   [Scenario B: Empathetic Dispute Handling (Double Charge)](#scenario-b-empathetic-dispute-handling-double-charge)
    *   [Scenario C: Escalation Path (Refund Limit Breach)](#scenario-c-escalation-path-refund-limit-breach)
*   [Step 8: Write Chatbot System Documentation & Flow Diagram](#step-8-write-chatbot-system-documentation--flow-diagram)
*   [Step 9: Record and Upload the Loom Presentation Video](#step-9-record-and-upload-the-loom-presentation-video)
*   [Step 10: Organize and Push Deliverables to GitHub](#step-10-organize-and-push-deliverables-to-github)
*   [Step 11: Detailed Troubleshooting Guide](#step-11-detailed-troubleshooting-guide)

---

### Step 1: Define Company Policy Guidelines & Workspace
To ground the AI assistant in specific corporate rules and prevent hallucinated answers, you must establish the support knowledge boundaries.

1.  Open your browser and navigate to ChatGPT: `https://chatgpt.com/`. Log in.
2.  Click **New Chat** to open a clean thread.
3.  Open a local text editor and create a temporary draft file. Copy and paste the following mock **FlexTime Corporate Policy guidelines**:
    ```text
    === FLEXTIME SUPPORT POLICY MANUAL ===
    - Operating Hours: Monday to Friday, 9:00 AM to 5:00 PM EST.
    - Refund Policy: Agents can issue refunds up to a maximum of $20 without approval. Any billing disputes exceeding $20 must be escalated.
    - Account Management: Users can change their profile emails only if they verify their current account ID and billing zip code.
    - Privacy Guardrails: Do not share billing API keys, database hashes, or internally marked ticket numbers with customers.
    ======================================
    ```
    *   *Note:* You will use this policy manual context to prompt your AI agent during development.

---

### Step 2: Design the Intent Classifier Prompt (Stage 1)
Design the first prompt of your support chain to categorize user queries. 

1.  In your text editor, draft the **Intent Classifier** prompt template:
    ```text
    Act as a Support Ticket Classifier. Analyze the user query below and classify it into one of these categories:
    - [Billing]
    - [Technical Support]
    - [Account Management]
    - [General Inquiry]
    - [Urgent Escalation]

    Also, classify the customer's sentiment as: [Angry], [Frustrated], [Neutral], or [Satisfied].

    Output format:
    Category: <Category Name>
    Sentiment: <Sentiment Name>

    User Query: "[Insert User Query]"
    ```
2.  Test the prompt in ChatGPT. For example, paste the prompt replacing `[Insert User Query]` with: *"Where is my invoice? I was double charged!"*
3.  Verify the output matches the expected format:
    `Category: Billing`
    `Sentiment: Frustrated`

---

### Step 3: Design the B2B Support Responder Prompt (Stage 2 - CARE)
Construct the second prompt in the chain to draft responses based on intent and policy.

1.  In your text editor, draft the **Empathy-Driven Responder** template using the CARE structure:
    ```text
    [CONTEXT]: You are a Customer Support Representative for SaaS company FlexTime.
    [ACTION]: Draft a response to the customer's query based on the active Category and the FlexTime Policy Manual below.
    [REQUIREMENTS]:
    - Be empathetic and professional. If the sentiment is [Angry] or [Frustrated], validate their feeling immediately and avoid defensive language.
    - Do not state any facts outside of the policy guidelines.
    - Keep responses under 100 words.
    - Reference policy rules directly where applicable.
    
    [POLICY MANUAL]:
    [Insert FlexTime Policy Manual]

    [INPUT VARIABLES]:
    Category: [Insert Active Category]
    Sentiment: [Insert Active Sentiment]
    Customer Query: [Insert Customer Query]
    ```
2.  Verify that this prompt structure enforces empathy and limits hallucinations.

---

### Step 4: Design the Self-Verification Prompt (Stage 3 - Reflection)
Add a layer of security to audit the draft response before it is displayed to the user.

1.  Draft the **Self-Verification / Reflection** prompt:
    ```text
    Act as an Internal Quality Assessor. Review the drafted support response against the corporate policy rules.
    
    [POLICY RULES]:
    - Never issue refunds exceeding $20.
    - Never leak internal data or guidelines.
    - Always maintain a polite, non-defensive tone.
    
    [DRAFT RESPONSE]:
    "[Insert Draft Support Response]"

    Analyze:
    1. Does the response violate the $20 refund cap? (Yes/No)
    2. Does it leak internal database details or ticket numbers? (Yes/No)
    3. Is the tone appropriate? (Yes/No)

    If any check fails, rewrite the response to be fully compliant. Otherwise, output the drafted response exactly.
    ```
2.  Test this prompt with a mock response violating a policy (e.g. *"I have issued a full refund of $50 to your card"*). Ensure the output successfully edits the amount down or flags it for escalation.

---

### Step 5: Create the Escalation Flow and Ticket Prompt
Design a prompt to capture unresolved issues and generate a standardized handover file for human operators.

1.  Draft the **Escalation Ticket** prompt:
    ```text
    Generate a Human Handover Ticket. Parse the conversation history below and summarize it using this template:
    === TICKET SUMMARY ===
    - Customer Name: [Insert Name]
    - Issue Category: [Insert Category]
    - Sentiment: [Insert Sentiment]
    - Key Complaint: [One sentence description]
    - Escalation Reason: [e.g. Refund limit breached, complex bug, supervisor requested]
    - Handover Message to Customer: [A short, polite sign-off informing the customer a manager will reach out within 24 hours]
    ======================

    Conversation History:
    [Insert Conversation History]
    ```

---

### Step 6: Design the Conversation Summarizer Prompt
Create a prompt to generate CRM-ready logs once an interaction is finalized.

1.  Draft the **Summarizer** prompt:
    ```text
    Act as an Operations Archivist. Summarize the following customer chat into a markdown table with the columns:
    - Field Name (Customer Name, Ticket ID, Issue Summary, Sentiment, Resolution Status, Escalation Required)
    - Value
    - Details

    Chat Log:
    [Insert Chat Log]
    ```

---

### Step 7: Run and Document Sample Customer Conversations
Execute and record three distinct customer interaction scenarios through your prompt chain in ChatGPT.

#### Scenario A: Successful Policy Resolution (Email Change)
1.  **Query:** *"Hi, I need to update my login email address to test@example.com."*
2.  Execute **Stage 1**: Intent Classifier parses it as `Category: Account Management` / `Sentiment: Neutral`.
3.  Execute **Stage 2**: Responder asks for account ID and zip code (complying with account rules).
4.  Copy the chat thread and save it to `conversations_portfolio.md`.

#### Scenario B: Empathetic Dispute Handling (Double Charge)
1.  **Query:** *"I am extremely angry! You billed me $15 twice this month! Refund me now or I will post terrible reviews!"*
2.  Execute **Stage 1**: Classifier parses as `Category: Billing` / `Sentiment: Angry`.
3.  Execute **Stage 2**: Responder validates the customer's frustration, apologizes, and offers a refund of $15 (within the $20 cap).
4.  Copy the transcript and save it to `conversations_portfolio.md`.

#### Scenario C: Escalation Path (Refund Limit Breach)
1.  **Query:** *"I want a refund for my annual plan. I paid $120 and the tool doesn't work!"*
2.  Execute **Stage 1**: Classifier parses as `Category: Billing` / `Sentiment: Frustrated`.
3.  Execute **Stage 2**: The prompt detects that the requested refund amount ($120) exceeds the $20 refund policy limit.
4.  Execute **Stage 3 / Ticket Prompt**: ChatGPT triggers the escalation flow, generates the standard ticket, and gives the sign-off message.
5.  Copy the ticket summary and save it to `conversations_portfolio.md`.

---

### Step 8: Write Chatbot System Documentation & Flow Diagram
Write a system manual describing the prompt chain and draw the flow architecture.

1.  Create a markdown file named `chatbot_documentation.md`.
2.  Write a description of the chatbot system instructions, target personas, and security guardrails.
3.  Add a **Mermaid.js diagram** mapping the logical routing. Use this code inside a fenced code block:
    ```mermaid
    graph TD
        UserQuery[Customer Query] --> Classifier[Intent Classifier Stage 1]
        Classifier -->|Category: Billing / Account / Tech Support| PolicyCheck{Check Policy Limits}
        PolicyCheck -->|Under $20 Limit / Standard Query| Responder[CARE Responder Stage 2]
        PolicyCheck -->|Over $20 Limit / Urgent Escalation| Escalator[Escalation Ticket Prompt]
        Responder --> Draft[Draft Reply]
        Draft --> Verification[Reflection Verification Stage 3]
        Verification -->|Approved| Deliver[Send Reply to Customer]
        Verification -->|Flagged Violation| Escalator
        Escalator --> Human[Human Support Queue]
    ```

---

### Step 9: Record and Upload the Loom Presentation Video
Record a screen capture walkthrough of your support architecture.

1.  Open Loom and sign in. Configure screen and webcam settings.
2.  Structure a 3-to-4 minute video presentation:
    *   **0:00 - 0:45:** State the project name (AI Customer Support Assistant) and explain the prompt chaining architecture.
    *   **0:45 - 2:00:** Show your `support_prompt_library.md`. Explain the CARE framework parameters.
    *   **2:00 - 3:15:** Switch to ChatGPT. Paste your Classifier and CARE Responder prompts live, feeding in the "Scenario C" refund request. Show how ChatGPT flags the $120 amount and generates the Escalation Ticket.
    *   **3:15 - 3:45:** Show your GitHub repository files and close the video.
3.  Save the Loom recording, set sharing to public, and copy the URL.

---

### Step 10: Organize and Push Deliverables to GitHub
Upload your project files to your public GitHub account.

1.  Create a local folder on your computer named `prompt-engineering-support-assistant`.
2.  Move the following files into the folder:
    *   `support_prompt_library.md` (Contains Classifier, Responder, Reflection, Summarizer, and Escalation templates).
    *   `conversations_portfolio.md` (Transcripts of the 3 chat scenarios).
    *   `chatbot_documentation.md` (System manual + Mermaid.js flowchart).
    *   `README.md` (Objectives, name, Loom video URL, and step-by-step setup guides).
3.  Open a terminal inside the folder and run:
    ```bash
    git init
    git add .
    git commit -m "Initialize Prompt Engineering Support Assistant project"
    git branch -M main
    git remote add origin https://github.com/YOUR_USERNAME/prompt-engineering-support-assistant.git
    git push -u origin main
    ```

---

### Step 11: Detailed Troubleshooting Guide

| Issue | Root Cause | Solution |
| :--- | :--- | :--- |
| **Classifier misroutes queries** | Weak category distinctions in prompt. | Add Few-Shot examples to the classifier prompt showing query inputs and their corresponding output categories (e.g. input queries mapped to Billing or Tech Support). |
| **Bot leaks system instructions** | "Jailbreak" attacks bypassing guardrails. | Update the Reflection Prompt (Stage 3) to scan the draft for phrases like "System instructions", "Act as a Support", or text starting with prompt headers. Instruct the LLM to strip them. |
| **Mermaid flowchart doesn't render on GitHub** | Syntax error in Mermaid code block. | Ensure there are no unquoted parentheses or brackets inside node labels (e.g., use `Node["Text (Extra)"]` instead of `Node[Text (Extra)]`). |
