# Implementation Plan: Prompt Engineering Hands-On Course
## Topic 2: Prompt Engineering Foundations & Structured Frameworks

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt%20Engineering%20Hands-On%20Course/Topic_2/requirement_document.md) | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt%20Engineering%20Hands-On%20Course/Topic_2/concept_guide.md) | **Step-by-Step Implementation Plan** | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt%20Engineering%20Hands-On%20Course/Topic_2/test_plan.md)

---

### 📋 Table of Contents
*   [Step 1: Set Up ChatGPT Workspace](#step-1-set-up-chatgpt-workspace)
*   [Step 2: Draft and Run the 'Before' (Naive) Prompts](#step-2-draft-and-run-the-before-naive-prompts)
*   [Step 3: Design the 'After' (Optimized) Prompts](#step-3-design-the-after-optimized-prompts)
*   [Step 4: Execute Optimized Prompts and Capture Portfolios](#step-4-execute-optimized-prompts-and-capture-portfolios)
*   [Step 5: Create the Quality Comparison Table](#step-5-create-the-quality-comparison-table)
*   [Step 6: Write the Prompt Improvement Report](#step-6-write-the-prompt-improvement-report)
*   [Step 7: Record and Upload the Loom Walkthrough Video](#step-7-record-and-upload-the-loom-walkthrough-video)
*   [Step 8: Organize and Push Deliverables to GitHub](#step-8-organize-and-push-deliverables-to-github)
*   [Step 9: Detailed Troubleshooting Guide](#step-9-detailed-troubleshooting-guide)

---

### Step 1: Set Up ChatGPT Workspace
Before drafting your marketing prompts, initialize a clean workspace on ChatGPT to prevent previous conversation contexts from interfering with your outputs.

1.  Open your web browser and navigate to the ChatGPT portal: `https://chatgpt.com/`.
2.  Sign in with your free OpenAI account, or register a new account if you do not have one.
3.  Click the **New Chat** button in the top-left sidebar to open a clean chat thread.
4.  *Note:* You will use this session to test and execute your prompts. Ensure you keep the chat history organized so you can reference the responses later.

---

### Step 2: Draft and Run the 'Before' (Naive) Prompts
To establish a baseline for your prompt engineering quality improvements, draft and execute "naive" prompts for each of your six tasks. Naive prompts are simple, single-sentence commands lacking role, context, or style constraints.

1.  Open a text editor on your local computer (e.g., Notepad, VS Code) and save a scratch file named `before_prompts.txt`.
2.  Draft six basic prompts. For example:
    *   **Blog Post:** `Write a blog post about why remote work is good.`
    *   **LinkedIn Post:** `Write a LinkedIn post about learning prompt engineering.`
    *   **Email Campaign:** `Write a sales email promoting our new water bottle.`
    *   **Instagram Caption:** `Write an Instagram caption for a picture of a coffee cup.`
    *   **YouTube Script:** `Write a YouTube video script about how to start a business.`
    *   **Product Description:** `Write a product description for a wireless mouse.`
3.  Enter each of these basic prompts into ChatGPT one by one.
4.  Copy the output text of each response and save it in your scratch file. These represent your **"Before"** outputs. Notice how they are often generic, verbose, and use cliché language.

---

### Step 3: Design the 'After' (Optimized) Prompts
Now, redesign your prompts using the advanced techniques learned in your Concept Guide. To fulfill the course criteria, you must assign the techniques across your six content tasks as follows:

```
+---------------------------------------------------------------------------------------------------+
|                                      Optimized Prompts Strategy                                   |
+------------------------------+------------------------------------+-------------------------------+
| Blog Post (Task 1)           | LinkedIn Post (Task 2)             | Email Campaign (Task 3)       |
| • Technique: RGCCO + Style   | • Technique: Role + Zero-Shot      | • Technique: One-Shot         |
| • Variables: [Topic], [Ref]  | • Variables: [Theme], [Persona]    | • Variables: [Offer], [Ex]    |
+------------------------------+------------------------------------+-------------------------------+
| Instagram Caption (Task 4)   | YouTube Script (Task 5)            | Product Description (Task 6)  |
| • Technique: Few-Shot        | • Technique: Role + RGCCO          | • Technique: Few-Shot         |
| • Variables: [Image], [Exs]  | • Variables: [Goal], [Topic]       | • Variables: [Specs], [Exs]   |
+------------------------------+------------------------------------+-------------------------------+
```

1.  **Task 1: Blog Post** (Uses **RGCCO Framework** + **Style Transfer**)
    *   Find a short reference text from a popular blog post whose style you admire.
    *   Construct a prompt detailing the **R**ole (expert blog writer), **G**oal (write a blog post), **C**ontext (the benefits of remote work for B2B managers), **C**onstraints (no corporate fluff, active voice, short paragraphs), and **O**utput Format (H1 title, H2 sections, bulleted takeaways).
    *   Inject the Style Transfer instruction: *"Write in the style of the following text: [Insert Reference Text]"*.
2.  **Task 2: LinkedIn Post** (Uses **Role Prompting** + **Zero-Shot** with strict constraints)
    *   Instruct ChatGPT: *"Act as an expert Social Media Copywriter specializing in tech careers. Write a LinkedIn post about [Insert Topic]..."* Include strict constraints like word counts (under 150 words), no more than 2 emojis, and a single sentence hook.
3.  **Task 3: Email Campaign** (Uses **One-Shot** prompting)
    *   Provide ChatGPT with a high-performing email layout example.
    *   Construct the prompt:
        ```text
        [Role and Context instructions]
        
        Use this high-converting email template as a guide for your structure, tone, and CTA placement:
        === EXAMPLE EMAIL ===
        Subject: ...
        Body: ...
        ======================
        
        Now, write a B2B sales email promoting our new [Insert Product/Offer].
        ```
4.  **Task 4: Instagram Caption** (Uses **Few-Shot** prompting)
    *   Draft 3 different examples of engaging Instagram captions (incorporating hooks, emojis as bullet points, and grouped hashtags).
    *   Input these examples into your prompt so that ChatGPT learns the exact structure and spacing required.
5.  **Task 5: YouTube Video Script** (Uses **Role Prompting** + **RGCCO**)
    *   Construct a detailed prompt using the RGCCO framework. Set the Role to "Professional YouTube Video Creator". Under Output Format, specify a split-column markdown layout:
        *   Left Column: **[Visual/Camera Cue]** (e.g., [Camera zooms in on host], [Show graph on screen])
        *   Right Column: **[Spoken Voiceover Script]**
6.  **Task 6: Product Description** (Uses **Few-Shot** prompting)
    *   Create 2 examples showing a raw list of technical specifications transformed into an emotionally compelling product description highlighting consumer benefits.

Save these prompt configurations in a draft file. These will form the core of your **Prompt Library**.

---

### Step 4: Execute Optimized Prompts and Capture Portfolios
Run your optimized prompt templates in ChatGPT to generate the refined marketing copy.

1.  Navigate back to your ChatGPT chat thread.
2.  For each of the six optimized prompt templates you designed in Step 3, replace the bracketed variables (e.g. `[Insert Topic]`) with actual marketing copy details:
    *   *Topic:* "Why Remote Work Boosts B2B Software Engineering Efficiency"
    *   *Product:* "Apex Hydro 1-Liter Insulated Sport Bottle"
    *   *YouTube Topic:* "3 High-Income Skills You Can Self-Learn in 2026"
3.  Send the prompts to ChatGPT.
4.  If the output cut off mid-sentence, type `continue` in the chatbox.
5.  Review the outputs. If they do not meet all your constraints (e.g., they still contain generic buzzwords or exceed word counts), refine the constraints in your prompt and execute again.
6.  Once satisfied, copy the final outputs and save them in a markdown file named `generated_content.md`.

---

### Step 5: Create the Quality Comparison Table
To visualize your prompt engineering improvement results, compile a quality comparison matrix.

1.  Open your document editor and structure a markdown table.
2.  Evaluate each task across four dimensions: **Relevance, Tone, Formatting, and Length**. Grade each output on a scale of 1 (Poor) to 5 (Excellent) for both the "Before" (Naive) run and the "After" (Optimized) run.
3.  Use this format:

| Content Task | Prompt Version | Relevance (1-5) | Tone (1-5) | Formatting (1-5) | Length (1-5) | Total Score /20 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **1. Blog Post** | Before (Naive) <br> After (Optimized) | 3 <br> 5 | 2 <br> 5 | 2 <br> 5 | 3 <br> 5 | 10/20 <br> 20/20 |
| **2. LinkedIn Post** | Before (Naive) <br> After (Optimized) | ... | ... | ... | ... | ... |
| **3. Email Campaign**| Before (Naive) <br> After (Optimized) | ... | ... | ... | ... | ... |
| **4. Instagram** | Before (Naive) <br> After (Optimized) | ... | ... | ... | ... | ... |
| **5. YouTube Script**| Before (Naive) <br> After (Optimized) | ... | ... | ... | ... | ... |
| **6. Product Desc.** | Before (Naive) <br> After (Optimized) | ... | ... | ... | ... | ... |

---

### Step 6: Write the Prompt Improvement Report
Provide a brief qualitative breakdown for each of the six tasks.

1.  Create a markdown document named `improvement_report.md`.
2.  For each task, structure a short analysis under the following headings:
    *   **Objective:** What was the target goal?
    *   **The Issue with 'Before' Prompt:** Why was the naive prompt insufficient? (e.g. "It produced generic paragraphs, had no headings, and used marketing buzzwords").
    *   **The 'After' Strategy:** Which prompt engineering techniques did you apply? (e.g. "Used RGCCO framework to enforce formatting constraints and Style Transfer to mimic an editorial brand voice").
    *   **Quality Comparison Summary:** Explain the score difference from your Step 5 table.

---

### Step 7: Record and Upload the Loom Walkthrough Video
Demonstrate your practical proficiency and explain your prompting methodologies in a short screen recording.

1.  Navigate to [Loom](https://www.loom.com/) and log in.
2.  Launch the Loom desktop application or the Chrome extension.
3.  Configure your recording settings:
    *   **Screen & Camera** (Show your screen with your face in a bubble in the corner to verify identity).
    *   Ensure your microphone is active and clear.
4.  Plan a 3-to-4 minute walkthrough:
    *   **0:00 - 0:45:** Introduce yourself, state the project goal (Prompt Engineering Hands-On Course), and list the six content types and prompting techniques.
    *   **0:45 - 2:00:** Show your `prompt_library.md` in your text editor. Highlight one complex prompt (e.g., the RGCCO Blog Post prompt or Few-Shot Instagram prompt) and explain the structural elements.
    *   **2:00 - 3:00:** Switch to your browser tab with ChatGPT. Paste your optimized prompt template, fill in the parameters, and run it live on screen. Briefly highlight how the output conforms to your constraints.
    *   **3:00 - 3:45:** Review the Before vs After Comparison table and conclude the video.
5.  Stop the recording. Loom will generate a sharing page.
6.  Ensure the video's sharing permissions are set to public. Copy the share URL (e.g., `https://www.loom.com/share/your-video-id`).

---

### Step 8: Organize and Push Deliverables to GitHub
Organize your workspace files and upload them to a public GitHub repository.

1.  Create a local directory on your machine named `prompt-engineering-hands-on`.
2.  Structure the folder with the following markdown files:
    *   `prompt_library.md` (Contains your 6 optimized parameter-driven templates, clearly labeled with the techniques used).
    *   `generated_content.md` (Contains the raw outputs from ChatGPT for each of the 6 tasks).
    *   `improvement_report.md` (Contains your quality comparison table and the 6 narrative reports).
    *   `README.md` (Your project overview. Must include: Project Title, Objectives, your name, the **Loom video URL**, and instructions on how to use your prompt templates).
3.  Open a terminal or command prompt inside the `prompt-engineering-hands-on` folder.
4.  Initialize git and commit the files:
    ```bash
    git init
    git add .
    git commit -m "Initialize Prompt Engineering Hands-On project"
    ```
5.  Go to `https://github.com/` and log in.
6.  Click **New Repository**. Name it `prompt-engineering-hands-on`, set visibility to **Public**, and do not add a README, gitignore, or license (since you will push existing files). Click **Create repository**.
7.  Copy the remote repository setup commands from the GitHub instruction screen and run them in your terminal:
    ```bash
    git branch -M main
    git remote add origin https://github.com/YOUR_USERNAME/prompt-engineering-hands-on.git
    git push -u origin main
    ```
8.  Verify that your files render correctly on your public GitHub repository page.

---

### Step 9: Detailed Troubleshooting Guide

If you experience unexpected behavior during your runs or setup, check these quick fixes:

| Issue | Root Cause | Solution |
| :--- | :--- | :--- |
| **ChatGPT output is cut off** | Context limit or token processing boundary reached. | Type `continue` or `finish the output from the last sentence` in the prompt box and submit. ChatGPT will resume printing where it left off. |
| **ChatGPT ignores constraints (e.g., writes too many words)** | "Attention drift" or weak emphasis on constraints. | Put constraints at the very bottom of the prompt or surround them with stars/capitals (e.g., `***CONSTRAINT: DO NOT USE MORE THAN 2 EMOJIS***`). Moving instructions closer to the end of the input increases model compliance. |
| **Loom recording exceeds 5 minutes** | Free account limitation. | Prepare a script or list of bullets beforehand to keep your presentation focused. Avoid long pauses or writing prompts during the recording; copy-paste pre-written templates instead. |
| **GitHub push fails (Permission Denied)** | Missing SSH keys or expired HTTPS personal access tokens. | Authenticate your Git client using the GitHub Desktop app, or generate a **Personal Access Token (Classic)** on GitHub via *Settings > Developer Settings > Personal access tokens* and use it as your password in the terminal. |
