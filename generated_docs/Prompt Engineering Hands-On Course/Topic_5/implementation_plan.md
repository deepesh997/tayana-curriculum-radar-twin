# Implementation Plan: Prompt Engineering Hands-On Course
## Topic 5: AI-Assisted Research & Knowledge Verification Architectures

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt%20Engineering%20Hands-On%20Course/Topic_5/requirement_document.md) | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt%20Engineering%20Hands-On%20Course/Topic_5/concept_guide.md) | **Step-by-Step Implementation Plan** | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt%20Engineering%20Hands-On%20Course/Topic_5/test_plan.md)

---

### 📋 Table of Contents
*   [Step 1: Set Up the Research Workspace & Choose a Topic](#step-1-set-up-the-research-workspace--choose-a-topic)
*   [Step 2: Execute Generated Knowledge Prompting](#step-2-execute-generated-knowledge-prompting)
*   [Step 3: Run the ERA Research Prompt (Drafting Baseline)](#step-3-run-the-era-research-prompt-drafting-baseline)
*   [Step 4: Execute the Chain of Verification (CoVe)](#step-4-execute-the-chain-of-verification-cove)
*   [Step 5: Identify Latent Assumptions & Biases](#step-5-identify-latent-assumptions--biases)
*   [Step 6: Compile the Comparison Matrix & Executive Summary](#step-6-compile-the-comparison-matrix--executive-summary)
*   [Step 7: Record and Upload the Loom Walkthrough Video](#step-7-record-and-upload-the-loom-walkthrough-video)
*   [Step 8: Organize and Push Deliverables to GitHub](#step-8-organize-and-push-deliverables-to-github)
*   [Step 9: Detailed Troubleshooting Guide](#step-9-detailed-troubleshooting-guide)

---

### Step 1: Set Up the Research Workspace & Choose a Topic
Initialize your research session and establish the target technical study.

1.  Open your browser and navigate to ChatGPT: `https://chatgpt.com/`. Log in.
2.  Click **New Chat** to clear the conversation context.
3.  We will use this session to compare three container orchestration technologies:
    *   **Kubernetes (K8s)**
    *   **Docker Swarm**
    *   **AWS Fargate (Serverless Containers)**

---

### Step 2: Execute Generated Knowledge Prompting
Generate background knowledge in a separate step before writing the report to prevent factual errors.

1.  In your text editor, draft the **Generated Knowledge** prompt template:
    ```text
    Generate a factual summary detailing the core architecture, scalability limits, setup complexity, and cost structures of the following three technologies:
    - Kubernetes
    - Docker Swarm
    - AWS Fargate

    Focus on raw specifications, documentation facts, and industry statistics. Do not write a comparison or recommendations yet. Keep your focus on compiling background knowledge.
    ```
2.  Paste the prompt into ChatGPT and run it.
3.  Review the output to verify the factual points (e.g. Kubernetes node limits, Docker Swarm built-in status, AWS Fargate pay-as-you-go pricing). Save this compilation as your background fact sheet.

---

### Step 3: Run the ERA Research Prompt (Drafting Baseline)
Use the ERA framework to write the initial, un-verified comparison draft.

1.  Draft the **ERA Research Prompt**:
    ```text
    [EXPECTATION]: I expect a detailed comparison report comparing Kubernetes, Docker Swarm, and AWS Fargate. Structure the response with H2 headers for: Introduction, Tech Overviews, Detailed Comparison, and Final Verdict. Do not write summary tables yet.
    [ROLE]: Act as a Lead Systems Architect.
    [ACTION]: Write the comparison report based on the following background facts:
    
    === BACKGROUND FACTS ===
    [Insert the fact sheet generated in Step 2]
    ========================
    ```
2.  Run the prompt in ChatGPT.
3.  Copy the output text and save it in a local scratch file labeled `baseline_draft.txt`.

---

### Step 4: Execute the Chain of Verification (CoVe)
Audit the baseline draft using self-correcting verification loops.

1.  Draft the **CoVe Question Formulation Prompt**:
    ```text
    Read the baseline draft comparison below. Formulate a list of exactly four specific verification questions that can be answered with absolute facts to audit the claims, numbers, and limitations stated in the text (e.g. check version limits, specific scalability numbers, or operational dependencies).
    
    [BASELINE DRAFT]:
    [Insert the text from baseline_draft.txt]
    ```
2.  Run the prompt. ChatGPT will output four questions (e.g., *"Does Docker Swarm require external key-value stores?"*, *"What is the node limit of Kubernetes?"*).
3.  Draft the **CoVe Question Answering Prompt**:
    ```text
    Answer each of the following verification questions one-by-one. Rely strictly on verified developer documentation facts:
    
    [Insert the four questions generated in the previous step]
    ```
4.  Run the prompt and capture the verified answers.
5.  Draft the **CoVe Correction Prompt**:
    ```text
    Review the original baseline draft. Rewrite the report incorporating the verified corrections below. Ensure the final report is fully accurate and resolved.
    
    [BASELINE DRAFT]: [Insert baseline_draft.txt]
    [VERIFIED CORRECTIONS]: [Insert the answers from the previous step]
    ```
6.  Execute the prompt in ChatGPT. Copy the corrected final output. This will form the core of your **Research Report**.

---

### Step 5: Identify Latent Assumptions & Biases
Audit the finalized research paper for hidden assumptions.

1.  Draft the **Assumption Audit Prompt**:
    ```text
    Analyze the finalized technology comparison below. Identify and list 3 hidden assumptions the writer makes regarding the technologies (e.g. assuming high capital expense always correlates with higher quality, or assuming simplicity is always better for small teams). Detail if these assumptions introduce bias.
    
    [FINALIZED REPORT]:
    [Insert the corrected report from Step 4]
    ```
2.  Execute the prompt in ChatGPT. Save the assumption list.

---

### Step 6: Compile the Comparison Matrix & Executive Summary
Create the final visual and summary assets.

1.  Instruct ChatGPT to create the **Comparison Matrix**:
    ```text
    Create a markdown table comparing Kubernetes, Docker Swarm, and AWS Fargate across these columns:
    - Technology
    - Scalability (High/Med/Low)
    - Setup Complexity (High/Med/Low)
    - Operational Overhead (High/Med/Low)
    - Cost Model (e.g. Pay-per-node, Pay-per-use, Free)
    ```
2.  Instruct ChatGPT to create the **Executive Summary**:
    ```text
    Write a 150-word executive summary synthesizing the comparison findings. Recommend the best technology for a fast-growing startup prioritizing speed over infrastructure scaling.
    ```

---

### Step 7: Record and Upload the Loom Walkthrough Video
Record a screen capture walkthrough of your research architecture.

1.  Sign in to Loom. Set up screen and webcam bubble.
2.  Deliver a **3-to-4 minute walkthrough**:
    *   **0:00 - 0:45:** State the project name (AI Research & Knowledge Assistant) and explain the CoVe methodology.
    *   **0:45 - 2:00:** Show your `prompt_documentation.md` file. Explain the ERA parameters and the 4 CoVe steps.
    *   **2:00 - 3:15:** Open your browser tab with ChatGPT. Paste your CoVe Question Answering prompt live and run it. Show how ChatGPT checks its own draft.
    *   **3:15 - 3:45:** Show the final Comparison Matrix table and close the video.
3.  Copy the public Loom share URL.

---

### Step 8: Organize and Push Deliverables to GitHub
Upload your project files to your public GitHub account.

1.  Create a local folder named `prompt-engineering-researcher`.
2.  Move the following files into the folder:
    *   `research_report.md` (Contains background, final verified text, and the 4 CoVe steps log).
    *   `executive_summary.md` (150-word summary).
    *   `comparison_matrix.md` (Scored table).
    *   `prompt_documentation.md` (Contains exact ERA and CoVe prompt templates with parameters).
    *   `README.md` (Title, objectives, your name, and the **Loom video URL**).
3.  Open a terminal inside the folder and run:
    ```bash
    git init
    git add .
    git commit -m "Initialize Prompt Engineering Research Assistant project"
    git branch -M main
    git remote add origin https://github.com/YOUR_USERNAME/prompt-engineering-researcher.git
    git push -u origin main
    ```

---

### Step 9: Detailed Troubleshooting Guide

| Issue | Root Cause | Solution |
| :--- | :--- | :--- |
| **CoVe questions are too vague** | Baseline draft lacked specifics. | Rewrite the baseline draft prompt (ERA step) to demand specific metrics (e.g. "State exact node limits, version counts, and memory thresholds"). The more specific the draft, the more targeted the verification questions will be. |
| **ChatGPT ignores verified corrections** | Correction prompt was weak. | Force compliance by adding: *"CRITICAL RULE: You must replace any conflicting facts in the baseline draft with the verified answers. Do not output any of the old, unverified statistics."* |
| **Mermaid flowchart doesn't render on GitHub** | Markdown block layout error. | Verify there is a blank line before and after the ` ```mermaid ` indicators. Ensure you do not use any special characters (like quotes or brackets) in node names without escaping them. |
