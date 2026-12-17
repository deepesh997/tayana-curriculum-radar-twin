# Requirement Document: Tools Hands-On Course
## Topic 20: Browserflow Integration (No-Code Browser Automation)

### 🗺️ Document Navigation
**Requirement Document** | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_20/concept_guide.md) | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_20/implementation_plan.md) | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_20/test_plan.md)

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 20 - Browserflow Integration (No-Code Browser Automation) |
| **Course** | Tools Hands-On Course |
| **Target Audience** | Trainee / Employee |
| **Version** | 1.1 |
| **Status** | Approved |
| **Last Updated** | July 25, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The main objective of this learning module is to guide trainees through building an automated browser invoice harvesting agent using Browserflow's visual interface. Trainees will install the extension, configure login form automation, locate DOM CSS/XPath selectors, record click actions to download PDF files from tables, and build n8n workflows to upload harvested invoices to Google Drive directories and post Slack warnings.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Installing the Browserflow extension and setting up the desktop agent.
    *   Creating automated flows with navigation steps.
    *   Implementing form filling (injecting username/password credentials into target text inputs).
    *   Targeting DOM elements using CSS selectors and relative XPath directories.
    *   Structuring loops (for-each iterations) over table rows to download PDF files.
    *   Configuring local download directory overrides within the browser runner.
    *   Triggering external webhooks from n8n to sync files to Google Drive.
*   **Out of Scope:**
    *   Bypassing advanced biometric verification or multi-factor authentication (MFA) prompts.
    *   Writing custom Javascript Puppeteer/Playwright scripts (focused on Browserflow's visual editor).
    *   Automating captcha image solving (focused on standard text credentials login).

---

### 3. Target Audience Requirements (Pre-requisites)
To successfully complete this hands-on exercise, trainees must have:
*   Access to a Google Chrome web browser.
*   Access to a workflow automation platform (n8n) and a Google Drive account.
*   A sandbox supplier portal website URL to test login and downloads.
*   Basic understanding of HTML DOM structure, classes, IDs, and folder directory mapping.

---

### 4. Functional Requirements

Below are the key functional requirements that the Browserflow automation exercise must satisfy.

| Requirement ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **REQ-001** | Extension Install | The trainee shall install the Browserflow extension and configure the local run client. | High |
| **REQ-002** | Flow Creation | The trainee shall create a new automated flow script named `Supplier-Invoice-Downloader`. | High |
| **REQ-003** | Form Interaction | The flow shall navigate to login panels, fill text fields, and click submit elements. | High |
| **REQ-004** | Selector Recording | The trainee shall record unique CSS selectors for credentials inputs and tables. | High |
| **REQ-005** | Table Looping | The flow shall loop through target rows in a dynamic data table. | High |
| **REQ-006** | PDF Downloading | The flow shall locate and click download buttons, saving PDF files locally. | High |
| **REQ-007** | Local Storage Routing | The runner shall save downloaded files in a dedicated local folder. | High |
| **REQ-008** | Cloud Integration | The system shall trigger n8n workflows to upload downloaded files to Google Drive. | High |
| **REQ-009** | Rate-Limit Handling | The workflow must incorporate delay steps (throttling) to prevent server blocks. | Medium |

---

### 5. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | Chrome Extension | The automation must execute via the Browserflow Chrome extension running on Chrome v100+. |
| **TR-002** | Selector Targets | Target selectors must use specific CSS selectors (e.g. `input#email`, `button.btn-primary`) or stable XPaths. |
| **TR-003** | Delay Handling | Navigation actions must include explicit wait-for-selector steps to handle asynchronous page loading. |
| **TR-004** | File Handlers | The flow must configure local file download rules, suppressing standard browser print/save-as dialog windows. |

---

### 6. Stakeholders and Personas

| Persona | Role | Need |
| :--- | :--- | :--- |
| **Trainee / Developer** | Student | Needs to learn how to build visual browser scripts, loop over tables, record CSS elements, and trigger file exports. |
| **Accounts Payable Clerk** | Finance operator | Needs automated scripts to download daily supplier invoices, saving hours of manual downloading. |

---

### 7. Assumptions & Constraints

*   **Assumption 1 (ASM-001):** The supplier portal structure remains stable (classes and button selectors do not change daily).
*   **Assumption 2 (ASM-002):** The trainee's browser session maintains credentials without expiring midway.
*   **Constraint 1 (CON-001):** Visual automation requires an active browser window, preventing true headless execution on local free tiers.
*   **Constraint 2 (CON-002):** Anti-bot systems (Cloudflare, captchas) block automated form submission if actions run too quickly.
