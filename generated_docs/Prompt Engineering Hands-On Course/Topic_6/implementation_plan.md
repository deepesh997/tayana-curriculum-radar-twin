# Implementation Plan: Prompt Engineering Hands-On Course
## Topic 6: AI-Driven Software Development Lifecycle (SDLC) Prompting

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt%20Engineering%20Hands-On%20Course/Topic_6/requirement_document.md) | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt%20Engineering%20Hands-On%20Course/Topic_6/concept_guide.md) | **Step-by-Step Implementation Plan** | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt%20Engineering%20Hands-On%20Course/Topic_6/test_plan.md)

---

### 📋 Table of Contents
*   [Step 1: Set Up the Coding Workspace & Target Project](#step-1-set-up-the-coding-workspace--target-project)
*   [Step 2: Generate Software Requirements & User Stories (Least-to-Most Stage 1)](#step-2-generate-software-requirements--user-stories-least-to-most-stage-1)
*   [Step 3: Design SQL Database Schemas (Stage 2)](#step-3-design-sql-database-schemas-stage-2)
*   [Step 4: Generate Route Controllers (Stage 3 - CRISPE)](#step-4-generate-route-controllers-stage-3---crispe)
*   [Step 5: Run Secure Code Reflection & Debugging (Stage 4)](#step-5-run-secure-code-reflection--debugging-stage-4)
*   [Step 6: Generate Swagger API Documentation & Unit Tests (Stage 5)](#step-6-generate-swagger-api-documentation--unit-tests-stage-5)
*   [Step 7: Compile the SRD, QA Test Matrix, and Prompt Library](#step-7-compile-the-srd-qa-test-matrix-and-prompt-library)
*   [Step 8: Record and Upload the Loom Presentation Video](#step-8-record-and-upload-the-loom-presentation-video)
*   [Step 9: Organize and Push Deliverables to GitHub](#step-9-organize-and-push-deliverables-to-github)
*   [Step 10: Detailed Troubleshooting Guide](#step-10-detailed-troubleshooting-guide)

---

### Step 1: Set Up the Coding Workspace & Target Project
Initialize your development session and define the software to build.

1.  Open your browser and navigate to ChatGPT: `https://chatgpt.com/`. Log in.
2.  Click **New Chat** to clear the conversation context window.
3.  We will build a B2B **"Task Tracker REST API"** handling:
    *   **Users** (Registration, Login, Auth tokens).
    *   **Tasks** (CRUD operations: Create, Read, Update, Delete).
    *   **Status Management** (Open, In Progress, Completed).

---

### Step 2: Generate Software Requirements & User Stories (Least-to-Most Stage 1)
Use Least-to-Most prompting to gather specifications and map user stories before writing code.

1.  In your text editor, draft the **Least-to-Most Requirements Prompt**:
    ```text
    Act as a Business Analyst. We want to design a backend REST API named 'Task Tracker API'.

    First, outline the system architecture scope and write 3 core B2B user stories (for User Signup, Task Creation, and Task Updates) with acceptance criteria. Do not write database schemas or backend code yet.
    ```
2.  Paste the prompt into ChatGPT and run it.
3.  Save the requirements and user stories to a file named `srd_draft.txt`.

---

### Step 3: Design SQL Database Schemas (Stage 2)
Draft database tables based on your Step 2 user stories.

1.  Draft the **SQL Database Schema Prompt**:
    ```text
    [CONTEXT]: We are building the database layer for our Task Tracker API.
    [ACTION]: Generate relational SQL table schemas matching the database requirements:
    - Table 'users': columns for id (primary key), name, email (unique), password_hash, and created_at.
    - Table 'tasks': columns for id (primary key), user_id (foreign key referencing users), title, description, status, due_date, and created_at.

    [REQUIREMENTS]:
    - Include SQL constraints (NOT NULL, UNIQUE, FOREIGN KEY, PRIMARY KEY).
    - Provide raw DDL SQL code block.
    ```
2.  Execute the prompt in ChatGPT. Save the SQL script.

---

### Step 4: Generate Route Controllers (Stage 3 - CRISPE)
Draft clean backend controller files using the CRISPE framework.

1.  Draft the **CRISPE Coding Prompt**:
    ```text
    - CAPACITY: Act as a Senior Backend Software Engineer.
    - RECIPIENT: Junior QA and developer team.
    - INSTRUCTION: Write API route controller logic in Node.js (using Express) or Python (using FastAPI) to handle:
      1. POST /api/v1/tasks (Create a new task, extracting title, description, due_date).
      2. GET /api/v1/tasks/:id (Read a specific task by ID).
    - STYLE: Follow DRY and SOLID design principles. Include clean error handling.
    - PARAMETERS: Use raw SQL queries matching the schemas created in Step 3. Do not use an ORM.
    - EVALUATION: Write inline comments explaining how parameters are parsed.
    ```
2.  Run the prompt in ChatGPT. Save the code draft in a local folder named `code_repository/`.

---

### Step 5: Run Secure Code Reflection & Debugging (Stage 4)
Audit your controllers for security exploits (like SQL injection) using Reflection prompting.

1.  To test the audit, copy a mock vulnerable SQL query endpoint:
    ```javascript
    // Vulnerable Express Route
    app.post('/api/v1/login', (req, res) => {
        let query = "SELECT * FROM users WHERE email = '" + req.body.email + "' AND password = '" + req.body.password + "'";
        db.query(query, (err, result) => {
            if (err) throw err;
            res.send(result);
        });
    });
    ```
2.  Draft the **Secure Reflection Prompt**:
    ```text
    Act as a Security Auditor. Scan the code block below for security vulnerabilities (e.g. SQL Injection, unhandled crashes).

    [CODE TO AUDIT]:
    [Insert the Vulnerable Express Route code above]

    Identify the issue, explain the risk, and write a refactored, secure version of this endpoint using parameterized SQL queries and try/catch blocks.
    ```
3.  Paste the prompt into ChatGPT and run it. Verify that the output prevents the injection using parameters (e.g., `db.query("SELECT * FROM users WHERE email = ? ...", [email, password])`).

---

### Step 6: Generate Swagger API Documentation & Unit Tests (Stage 5)
Generate standard OpenAPI documentation and matching unit tests.

1.  Draft the **API Documentation Prompt**:
    ```text
    Generate Swagger/OpenAPI yaml documentation for the two endpoints:
    - POST /api/v1/tasks
    - GET /api/v1/tasks/:id
    Include request schema, 200 success response block, and 400 error response blocks.
    ```
2.  Draft the **Unit Test Prompt**:
    ```text
    Act as a QA Automation Engineer. Write 2 unit tests in Jest/Supertest (or Python PyTest) to validate:
    - Test Case 1: Successful task creation (asserts status 201).
    - Test Case 2: Getting task with invalid ID (asserts status 404).
    ```
3.  Execute the prompts and save the YAML docs and test code.

---

### Step 7: Compile the SRD, QA Test Matrix, and Prompt Library
Assemble your final software deliverables.

1.  Create `api_documentation.md` (containing your Swagger YAML block).
2.  Create `test_cases.md` (containing your unit tests and a QA test matrix table).
3.  Create `prompt_library.md` (containing your exact CRISPE, Least-to-Most, and Reflection prompt templates with parameter variables).
4.  Create `software_requirement_document.md` (containing the user stories, SQL scripts, and final code controllers).

---

### Step 8: Record and Upload the Loom Presentation Video
Record a screen capture walkthrough of your development workspace.

1.  Sign in to Loom. Set up screen and webcam bubble.
2.  Pace a **3-to-4 minute walkthrough**:
    *   **0:00 - 0:45:** State the project name (AI Software Development Assistant) and explain the Least-to-Most prompting pipeline.
    *   **0:45 - 2:00:** Show your local folder files (`code_repository/` and markdown files). Explain the CRISPE variables.
    *   **2:00 - 3:15:** Open your browser tab with ChatGPT. Paste your Secure Reflection Prompt live with the vulnerable login route. Show how ChatGPT refactors the code to block SQL injection.
    *   **3:15 - 3:45:** Show the unit tests and conclude the video.
3.  Copy the public Loom share URL.

---

### Step 9: Organize and Push Deliverables to GitHub
Establish your public repository.

1.  Create a local directory named `prompt-engineering-developer`.
2.  Move the following files and folders into it:
    *   `software_requirement_document.md`
    *   `api_documentation.md`
    *   `test_cases.md`
    *   `prompt_library.md`
    *   `code_repository/` (folder containing SQL and controller code scripts).
    *   `README.md` (Title, objectives, your name, and the **Loom video URL**).
3.  Open a terminal inside the folder and run:
    ```bash
    git init
    git add .
    git commit -m "Initialize Prompt Engineering Developer project"
    git branch -M main
    git remote add origin https://github.com/YOUR_USERNAME/prompt-engineering-developer.git
    git push -u origin main
    ```

---

### Step 10: Detailed Troubleshooting Guide

| Issue | Root Cause | Solution |
| :--- | :--- | :--- |
| **SQL schema contains syntax errors** | Dialect mismatch. | Relational databases use different SQL dialects (MySQL, SQLite, PostgreSQL). Add an explicit rule in your prompt: `"Use PostgreSQL 15 SQL syntax conventions."` |
| **Code blocks run out of tokens** | Requesting too much code in a single prompt. | Use Least-to-Most prompting. Instead of asking for all CRUD routes in one prompt, instruct: *"Write only the route for POST /tasks. Do not write other routes yet."* Once completed, request the next endpoint. |
| **Loom share link requires permission** | Sharing defaults to private. | Open the video's sharing settings in Loom and ensure it is set to **"Anyone with the link can view"** instead of restricted workspace access. |
