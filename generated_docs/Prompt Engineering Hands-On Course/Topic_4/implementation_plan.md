# Implementation Plan: Prompt Engineering Hands-On Course
## Topic 4: Business Consultation Prompting & Analytical Reasoning Frameworks

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt%20Engineering%20Hands-On%20Course/Topic_4/requirement_document.md) | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt%20Engineering%20Hands-On%20Course/Topic_4/concept_guide.md) | **Step-by-Step Implementation Plan** | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt%20Engineering%20Hands-On%20Course/Topic_4/test_plan.md)

---

### 📋 Table of Contents
*   [Step 1: Set Up the Virtual Consulting Workspace & Case Study](#step-1-set-up-the-virtual-consulting-workspace--case-study)
*   *   [Apex Retail Group Case Study](#apex-retail-group-case-study)
*   [Step 2: Run the 'Assess' & 'Pinpoint' Stages (CoT Diagnosis)](#step-2-run-the-assess--pinpoint-stages-cot-diagnosis)
*   [Step 3: Run the 'Evaluate' Stage (Tree of Thoughts)](#step-3-run-the-evaluate-stage-tree-of-thoughts)
*   [Step 4: Build the Weighted Decision Matrix](#step-4-build-the-weighted-decision-matrix)
*   [Step 5: Run the 'Execute' Stage (Roadmapping & Risks)](#step-5-run-the-execute-stage-roadmapping--risks)
*   [Step 6: Compile the Business Analysis Report & Prompt Collection](#step-6-compile-the-business-analysis-report--prompt-collection)
*   [Step 7: Record and Upload the Loom Walkthrough Video](#step-7-record-and-upload-the-loom-walkthrough-video)
*   [Step 8: Organize and Push Deliverables to GitHub](#step-8-organize-and-push-deliverables-to-github)
*   [Step 9: Detailed Troubleshooting Guide](#step-9-detailed-troubleshooting-guide)

---

### Step 1: Set Up the Virtual Consulting Workspace & Case Study
Initialize your consultation environment and select the target B2B case study.

1.  Open your browser and navigate to ChatGPT: `https://chatgpt.com/`. Log in.
2.  Click **New Chat** to open a clean thread.
3.  Open a local text editor to create your draft workspace. Copy and paste the following B2B retail client metrics:
    ```text
    === CLIENT DOSSIER: APEX RETAIL GROUP ===
    - Background: Apex operates 45 brick-and-mortar apparel stores.
    - Financials: Annual revenue is $12M, but margins have declined by 15% due to inventory carry costs.
    - Foot Traffic: Decreased by 25% year-over-year.
    - E-commerce: Active online store, but cart abandonment is at 82% and conversion rate is low (1.2%).
    - Operational Bottlenecks: Over-stocked warehouses, slow shipping speeds (5-7 days), manual inventory tracking.
    =========================================
    ```

---

### Step 2: Run the 'Assess' & 'Pinpoint' Stages (CoT Diagnosis)
Apply Chain of Thought (CoT) and Persona prompting to analyze the client's current state and diagnose the core operational problems.

1.  In your text editor, draft the **APEX Diagnostic Prompt**:
    ```text
    Act as a Senior Management Consultant. We need to perform the ASSESS and PINPOINT stages for our B2B retail client, Apex Retail Group.
    
    [CLIENT METRICS]:
    - 45 physical stores.
    - Annual revenue: $12M. Margins down 15% due to inventory carry costs.
    - Foot traffic down 25%.
    - E-commerce conversion rate: 1.2%. Cart abandonment: 82%.
    - Bottlenecks: Over-stocked warehouses, 5-7 days shipping, manual inventory tracking.
    
    Let's think step-by-step to diagnose the situation:
    1. Conduct a SWOT analysis based on the metrics.
    2. Pinpoint the single most critical root-cause bottleneck. Explain your logic.
    3. Generate a gap analysis comparing their current state with an optimized state.
    ```
2.  Paste the prompt into ChatGPT and run it.
3.  Review the output. Verify that the model highlights how inventory carry costs and manual tracking are draining margins. Copy the diagnostics.

---

### Step 3: Run the 'Evaluate' Stage (Tree of Thoughts)
Use Tree of Thoughts (ToT) prompting to generate and evaluate three competitive solution alternatives.

1.  Draft the **ToT Evaluation Prompt**:
    ```text
    We need to evaluate strategic solutions for Apex Retail Group. Generate three distinct solution branches:
    - Branch A: E-Commerce & Logistics Overhaul (Optimize online checkout, integrate automated inventory, and switch to 3PL shipping).
    - Branch B: Retail Footprint Downsizing (Close the 15 lowest-performing stores, consolidate inventory, and reinvest capital).
    - Branch C: Hybrid B2B Licensing (Franchise physical stores, license the brand, and pivot corporate focus to online wholesale).

    Evaluate each branch in parallel. For each option, analyze:
    1. Estimated Impact on Margins (High/Med/Low).
    2. Capital Expenditure (CapEx) required (High/Med/Low).
    3. Execution Risk.
    
    Let's think step-by-step. Score each branch out of 10 and select the best candidate.
    ```
2.  Run the prompt in ChatGPT. Copy the output candidate paths.
3.  *Self-Consistency Check:* Open a new ChatGPT thread, paste the same prompt, and verify if it selects the same winning branch (usually Branch A or a combination of A & B).

---

### Step 4: Build the Weighted Decision Matrix
Create a mathematically sound evaluation matrix comparing the three options.

1.  Draft the **Decision Matrix Prompt**:
    ```text
    Act as an Analyst. Create a markdown table comparing Branch A, Branch B, and Branch C.
    Use these criteria and weights (weights must sum to 100%):
    - ROI (30% weight)
    - Low Execution Risk (20% weight)
    - Implementation Speed (20% weight)
    - Resource Alignment (30% weight)

    For each option, assign a score from 1 (poor) to 10 (excellent) for each criterion, calculate the weighted score, and sum them to find the winner.
    
    Format:
    | Solution | Criterion | Weight | Score (1-10) | Weighted Score |
    ```
2.  Verify the calculations:
    `Weighted Score = Raw Score * Weight` (e.g. if ROI is scored 9, the weighted score is `9 * 0.30 = 2.70`).
3.  Ensure the column sums are correct. Copy the Markdown table to your `decision_matrix.md` draft.

---

### Step 5: Run the 'Execute' Stage (Roadmapping & Risks)
Generate a phased 12-month roadmap and risk mitigation registry using Planning Prompting.

1.  Draft the **Roadmap Planning Prompt**:
    ```text
    We have selected Branch A (E-Commerce & Logistics Overhaul) as the winner. Act as a Project Manager.
    
    First, outline the three distinct implementation phases over a 12-month timeline. Pause and write only the phase names and durations.
    Once I say "Execute", write the detailed milestones, activities, and RACI assignments for each phase.
    ```
2.  Send the prompt. Once ChatGPT outputs the outline, type `Execute`.
3.  Draft the **Risk Log Prompt**:
    ```text
    For the selected overhaul strategy, identify 3 critical implementation risks.
    Format your response as a markdown table with columns:
    - Risk Event
    - Probability (Low/Med/High)
    - Impact (Low/Med/High)
    - Mitigation Strategy
    ```
4.  Copy the generated roadmap and risk logs.

---

### Step 6: Compile the Business Analysis Report & Prompt Collection
Combine all diagnostic texts, prompt libraries, and tables into markdown files.

1.  Draft `business_analysis_report.md` (containing background, SWOT, diagnostics, and final recommendation).
2.  Draft `prompt_collection.md` (containing your exact APEX, ToT, Matrix, and Roadmap prompt templates with bracketed variables, e.g. `[Insert Client Metrics]`).
3.  Draft `decision_matrix.md` (containing the scored matrix table).
4.  Draft `implementation_roadmap.md` (containing the 12-month phases, milestones, and risk logs).

---

### Step 7: Record and Upload the Loom Walkthrough Video
Record a video presentation explaining your prompt methodology.

1.  Sign in to Loom. Configure screen and webcam bubble.
2.  Follow this **3-to-4 minute walkthrough agenda**:
    *   **0:00 - 0:45:** Introduce yourself and outline the Apex Retail Group case study and the APEX/ToT framework.
    *   **0:45 - 2:00:** Show your `prompt_collection.md` file. Explain the difference between linear CoT prompting and multi-branch ToT prompting.
    *   **2:00 - 3:15:** Open your browser tab with ChatGPT. Paste your ToT Evaluation Prompt live and execute it. Briefly explain how the model scores and selects the winning strategic path.
    *   **3:15 - 3:45:** Review the final Decision Matrix table and conclude the video.
3.  Copy the public Loom share URL.

---

### Step 8: Organize and Push Deliverables to GitHub
Establish your public repository.

1.  Create a local directory named `prompt-engineering-consultant`.
2.  Move the following files into the folder:
    *   `business_analysis_report.md`
    *   `prompt_collection.md`
    *   `decision_matrix.md`
    *   `implementation_roadmap.md`
    *   `README.md` (Contains: Title, objectives, your name, and the **Loom video URL**).
3.  Open a terminal inside the folder and run:
    ```bash
    git init
    git add .
    git commit -m "Initialize Prompt Engineering Business Consultant project"
    git branch -M main
    git remote add origin https://github.com/YOUR_USERNAME/prompt-engineering-consultant.git
    git push -u origin main
    ```

---

### Step 9: Detailed Troubleshooting Guide

| Issue | Root Cause | Solution |
| :--- | :--- | :--- |
| **ChatGPT calculations are incorrect** | LLMs occasionally fail at floating-point arithmetic. | Instruct ChatGPT: *"Act as an accountant. Double-check your math. Show the math step-by-step: Score * Weight = Weighted Score."* Alternatively, verify the math manually before saving the table. |
| **Roadmap lacks detail** | Truncation due to token limits. | Use planning prompting. Instead of asking for the whole roadmap at once, instruct ChatGPT to write only Phase 1. Once completed, type *"Write Phase 2"* and then *"Write Phase 3"*. |
| **Mermaid flowchart doesn't render on GitHub** | Markdown block layout error. | Verify there is a blank line before and after the ` ```mermaid ` indicators. Ensure you do not use any special characters (like quotes or brackets) in node names without escaping them. |
