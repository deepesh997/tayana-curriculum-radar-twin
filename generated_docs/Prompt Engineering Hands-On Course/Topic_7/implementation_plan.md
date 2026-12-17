# Implementation Plan: Prompt Engineering Hands-On Course
## Topic 7: Capstone: AI-Powered Business Automation & Decision Systems

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt%20Engineering%20Hands-On%20Course/Topic_7/requirement_document.md) | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt%20Engineering%20Hands-On%20Course/Topic_7/concept_guide.md) | **Step-by-Step Implementation Plan** | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt%20Engineering%20Hands-On%20Course/Topic_7/test_plan.md)

---

### 📋 Table of Contents
*   [Step 1: Select the Enterprise Case Study Scenario](#step-1-select-the-enterprise-case-study-scenario)
*   [Step 2: Run Meta-Prompting to Generate Specialized Research Prompts](#step-2-run-meta-prompting-to-generate-specialized-research-prompts)
*   [Step 3: Execute the Q-GoT Vendor Evaluation (Salesforce vs. HubSpot vs. Zoho)](#step-3-execute-the-q-got-vendor-evaluation-salesforce-vs-hubspot-vs-zoho)
*   [Step 4: Build the Weighted Cost-Benefit Decision Matrix](#step-4-build-the-weighted-cost-benefit-decision-matrix)
*   [Step 5: Generate the Phased Gantt Roadmap & Risk Registry](#step-5-generate-the-phased-gantt-roadmap--risk-registry)
*   [Step 6: Write the B2B Business Proposal & Executive Presentation Slides](#step-6-write-the-b2b-business-proposal--executive-presentation-slides)
*   [Step 7: Compile the Lessons Learned Post-Mortem Report](#step-7-compile-the-lessons-learned-post-mortem-report)
*   [Step 8: Record and Upload the Loom Capstone Video](#step-8-record-and-upload-the-loom-capstone-video)
*   [Step 9: Organize and Push Deliverables to GitHub](#step-9-organize-and-push-deliverables-to-github)
*   [Step 10: Detailed Capstone Troubleshooting Guide](#step-10-detailed-capstone-troubleshooting-guide)

---

### Step 1: Select the Enterprise Case Study Scenario
Establish your enterprise parameters before executing prompts.

1.  Open your browser and navigate to ChatGPT: `https://chatgpt.com/`. Log in.
2.  Click **New Chat** to clear the conversation window.
3.  We will evaluate CRM migration options for **Apex Cloud Services**:
    *   **User Count:** 150 active sales representatives.
    *   **Current State:** Tracking client data in offline spreadsheets; high data fragmentation.
    *   **Financial Metrics:** Salesforce ($150/user/mo + $25k setup), HubSpot ($90/user/mo + $10,000 setup), Zoho ($40/user/mo + $5,000 setup).

---

### Step 2: Run Meta-Prompting to Generate Specialized Research Prompts
Prompt ChatGPT to write its own prompt templates for specialized research.

1.  In your text editor, draft the **Meta-Prompt**:
    ```text
    Act as an expert Prompt Engineer. I need to write a system prompt that turns ChatGPT into a specialized B2B CRM Pricing and Feature Researcher.
    The generated prompt must:
    - Focus on comparing Salesforce Enterprise, HubSpot Sales Hub, and Zoho CRM.
    - Set constraints to request only verified licensing models.
    - Enforce a structured Markdown list output.

    Write the system prompt inside a single markdown code block. Do not write anything else.
    ```
2.  Paste the prompt into ChatGPT.
3.  Copy the generated prompt block. This demonstrates **Meta-Prompting**. Save it in your `prompt_portfolio.md` collection.

---

### Step 3: Execute the Q-GoT Vendor Evaluation (Salesforce vs. HubSpot vs. Zoho)
Use a CO-STAR structured template combined with Q-GoT non-linear calculations to find the Total Cost of Ownership (TCO).

1.  Draft the **CO-STAR Q-GoT Evaluation Prompt**:
    ```text
    # CONTEXT:
    Apex Cloud Services is migrating 150 sales reps to a CRM. We are evaluating Salesforce ($150/user/month + $25,000 setup fee), HubSpot ($90/user/month + $10,000 setup fee), and Zoho ($40/user/month + $5,000 setup fee).

    # OBJECTIVE:
    Run a Quantitative Graph of Thoughts (Q-GoT) evaluation to calculate the 1-year and 3-year Total Cost of Ownership (TCO) for each vendor.

    # SYSTEM CONTROLS & LOGIC STEPS:
    1. Calculate 1-Year TCO for Salesforce, HubSpot, and Zoho (User Count * Cost/mo * 12 + Setup Fee).
    2. Calculate 3-Year TCO for each (User Count * Cost/mo * 36 + Setup Fee).
    3. Self-Check Math Check: Print the arithmetic step-by-step to confirm calculation values.

    # STYLE: McKinsey Strategy Consultant.
    # TONE: Objective, analytical, finance-first.
    # AUDIENCE: CEO and Board of Directors.
    # RESPONSE: Write a structured markdown analysis detailing calculations and recommend the most cost-effective option.
    ```
2.  Execute the prompt in ChatGPT. Save the output calculations.

---

### Step 4: Build the Weighted Cost-Benefit Decision Matrix
Calculate weighted scores to find the mathematical candidate winner.

1.  Draft the **Decision Matrix Prompt**:
    ```text
    Act as a Financial Analyst. Create a markdown table comparing Salesforce, HubSpot, and Zoho.
    Use these criteria and weights (weights must sum to 100%):
    - TCO Cost Model (30% weight)
    - Customization & Scale (20% weight)
    - Setup Speed (25% weight)
    - User Adoption Ease (25% weight)

    For each vendor, assign a raw score from 1 (poor) to 10 (excellent), calculate the weighted scores, and sum them. Show the math steps.
    ```
2.  Verify the calculation: Weighted Score = Raw Score * Weight (e.g. if Zoho's TCO Cost is scored 10, the weighted score is 10 * 0.30 = 3.00).
3.  Ensure weights sum to exactly 1.0 (or 100%). Save the matrix to `decision_matrix.md`.

---

### Step 5: Generate the Phased Gantt Roadmap & Risk Registry
Generate roadmaps and risk logs.

1.  Draft the **Roadmap & Gantt Prompt**:
    ```text
    Act as a Project Manager. The board selected HubSpot CRM as the optimal solution.
    Create a phased 6-month implementation roadmap.
    Represent the timeline as a markdown text Gantt chart showing:
    - Phase 1: Planning & Data Cleanup (Month 1)
    - Phase 2: System Configuration & Pilot (Months 2-3)
    - Phase 3: Full Migration & Staff Training (Months 4-5)
    - Phase 4: Post-Launch Optimization (Month 6)

    Format the Gantt visualization using ASCII or markdown progress blocks.
    ```
2.  Draft the **Risk Registry Prompt**:
    ```text
    For the HubSpot CRM migration, identify 3 implementation risks. Format as a table:
    | Risk Event | Probability (Low/Med/High) | Impact (Low/Med/High) | Mitigation |
    ```
3.  Save the timeline and logs to `implementation_plan.md`.

---

### Step 6: Write the B2B Business Proposal & Executive Presentation Slides
Generate the proposal report and presentation slide deck.

1.  Draft the **Executive Presentation Prompt**:
    ```text
    Act as a Strategy Consultant. Prepare a 6-slide executive deck summarizing our CRM vendor selection.

    Format: Use standard markdown slide format where slides are separated by exactly three dashes (---).
    Include:
    Slide 1: Title & Executive Overview
    Slide 2: Client Problem & Current Metrics
    Slide 3: Vendor Candidates (Salesforce, HubSpot, Zoho)
    Slide 4: Cost-Benefit Analysis & TCO
    Slide 5: Decision Matrix & Recommendation
    Slide 6: Phased Roadmap & Immediate Next Steps
    ```
2.  Save the slides to `executive_presentation.md` and the full proposal text to `business_proposal.md`.

---

### Step 7: Compile the Lessons Learned Post-Mortem Report
Reflect on the capabilities and limitations of Large Language Models when used as automation partners.

1.  Create `lessons_learned_report.md` on your computer.
2.  Include sections detailing:
    *   **Hallucination Prevention:** Document how Generated Knowledge and step-by-step math audits prevented calculation errors.
    *   **Context Window Wind-down:** Explain how model performance degrades as threads grow longer (loss of attention/forgetting constraints) and how to manage this (e.g. starting clean threads, using prompt chaining).
    *   **Framework Alignment:** Guidelines on when to select RGCCO (creative/copy), CARE (interactive dialogues), ERA (quick queries), or CO-STAR (presentations/proposals).

---

### Step 8: Record and Upload the Loom Capstone Video
Record a screen walkthrough demonstrating your capstone system.

1.  Sign in to Loom. Set up screen and webcam bubble.
2.  Pace a **4-to-6 minute walkthrough**:
    *   **0:00 - 1:00:** Introduce yourself and summarize the B2B CRM migration case study.
    *   **1:00 - 2:00:** Walk through your `prompt_portfolio.md` library. Explain CO-STAR and Q-GoT techniques.
    *   **2:00 - 4:00:** Open ChatGPT. Paste your CO-STAR Q-GoT vendor evaluation prompt live and run it. Show the model calculating 1-year and 3-year TCOs step-by-step.
    *   **4:00 - 5:00:** Show the `executive_presentation.md` slide formatting and explain the `lessons_learned_report.md` insights.
3.  Copy the public Loom share URL.

---

### Step 9: Organize and Push Deliverables to GitHub
Upload your project files to your public GitHub account.

1.  Create a local directory named `prompt-engineering-capstone`.
2.  Move the following files into the folder:
    *   `prompt_portfolio.md` (Contains templates of all prompts used across all projects).
    *   `decision_matrix.md` (Calculations and weights).
    *   `business_proposal.md` (Vendor comparisons).
    *   `implementation_plan.md` (Timeline Gantt calendar and risk logs).
    *   `executive_presentation.md` (Markdown slide deck).
    *   `lessons_learned_report.md` (Post-mortem study).
    *   `README.md` (Title, objectives, your name, and the **Loom video URL**).
3.  Open a terminal inside the folder and run:
    ```bash
    git init
    git add .
    git commit -m "Initialize Prompt Engineering Capstone project"
    git branch -M main
    git remote add origin https://github.com/YOUR_USERNAME/prompt-engineering-capstone.git
    git push -u origin main
    ```

---

### Step 10: Detailed Capstone Troubleshooting Guide

| Issue | Root Cause | Solution |
| :--- | :--- | :--- |
| **Gantt timeline layout breaks** | Markdown renders backslashes or hashes poorly. | Use raw markdown text code blocks (using three backticks) to encapsulate your ASCII Gantt timelines. This prevents markdown compilers from rendering progress lines as headings or lists. |
| **Model ignores CO-STAR constraints** | Token overflow in long chats. | As a chat session grows, the model's memory of initial system prompts degrades. Save your inputs, click **New Chat**, paste the CO-STAR system prompt, and proceed. |
| **Loom share link requires permission** | Sharing defaults to private. | Open the video's sharing settings in Loom and ensure it is set to **"Anyone with the link can view"** instead of restricted workspace access. |
