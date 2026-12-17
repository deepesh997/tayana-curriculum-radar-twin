# Requirement Document: Tools Hands-On Course
## Topic 21: Hygen Integration (Code & Project Scaffolding)

### 🗺️ Document Navigation
**Requirement Document** | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_21/concept_guide.md) | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_21/implementation_plan.md) | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_21/test_plan.md)

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 21 - Hygen Integration (Code & Project Scaffolding) |
| **Course** | Tools Hands-On Course |
| **Target Audience** | Trainee / Employee |
| **Version** | 1.1 |
| **Status** | Approved |
| **Last Updated** | July 25, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The main objective of this learning module is to guide trainees through building an automated code generator and project scaffolder using Hygen CLI. Trainees will establish scaffolding projects, write reusable code templates using EJS variables, define output configurations using YAML frontmatter properties, inject imports/exports into existing index registries, and manage file scaffolding operations.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Installing Hygen globally/locally and initializing generator folder trees.
    *   Writing EJS templates for code components (React components, API routes, docs).
    *   Configuring output file destinations using YAML frontmatter headers.
    *   Injecting code blocks dynamically into existing registry files using anchors (`after` / `before`).
    *   Executing generation commands via terminal scripts.
    *   Using prompt configuration variables to accept inputs interactively.
    *   Integrating scaffolding pipelines within n8n executing terminal commands.
*   **Out of Scope:**
    *   Writing complex compiler/transpiler rules for code conversion.
    *   Automating cloud server provisioning (focused strictly on local file directory scaffolding).
    *   Configuring CI/CD build scripts directly.

---

### 3. Target Audience Requirements (Pre-requisites)
To successfully complete this hands-on exercise, trainees must have:
*   Access to a web browser (Chrome, Firefox, or Edge).
*   A code editor (VS Code, Cursor, or similar).
*   Node.js (v18+) installed globally to execute npm scripts.
*   A workflow automation platform (n8n) with local execution node permissions.
*   Basic understanding of Javascript templates, EJS tags, and command line arguments.

---

### 4. Functional Requirements

Below are the key functional requirements that the Hygen scaffolding exercise must satisfy.

| Requirement ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **REQ-001** | CLI Installation | The trainee shall install the Hygen CLI tool and initialize project folders. | High |
| **REQ-002** | Template Setup | The trainee shall write template files inside targeted generator paths. | High |
| **REQ-003** | EJS Variables mapping | The system shall map template values (`{{name}}`, `{{props}}`) to generate custom code. | High |
| **REQ-004** | Destination Configuration | The system shall read YAML headers to determine output destinations. | High |
| **REQ-005** | API Code Scaffolding | The generator shall output structured API routes with standard REST methods. | High |
| **REQ-006** | Component Scaffolding | The generator shall output React components with matching test specs. | High |
| **REQ-007** | Dynamic Code Injection | The generator shall append new exports into shared index files automatically. | High |
| **REQ-008** | Automated Trigger | The system shall execute scaffolding commands when webhooks are triggered. | High |
| **REQ-009** | Error Handling | The CLI must stop and display warnings on invalid options or missing inputs. | Medium |

---

### 5. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | CLI Interface | Scaffolding must run via command line: `npx hygen [generator] [action] --[option] [value]`. |
| **TR-002** | EJS Compatibility | Templates must parse using standard EJS tags (`<%= name %>`). |
| **TR-003** | Frontmatter Specs | Templates must contain standard header blocks delimited by triple dashes `---`. |
| **TR-004** | Injection Anchors | Code injection rules must locate target anchor tags (e.g. `after: "// EXPORTS"`) to insert lines. |

---

### 6. Stakeholders and Personas

| Persona | Role | Need |
| :--- | :--- | :--- |
| **Trainee / Developer** | Student | Needs to learn how to automate repetitive file creation, write templates, and use frontmatter flags. |
| **DevOps Engineer** | Automation Lead | Needs standardized code generation templates to ensure consistency across microservices. |

---

### 7. Assumptions & Constraints

*   **Assumption 1 (ASM-001):** The target directory has read/write permissions to create folders and files.
*   **Assumption 2 (ASM-002):** Node.js executes CLI commands cleanly without terminal permission blocks.
*   **Constraint 1 (CON-001):** Code injections depend on static text anchors; if the index formatting changes, injections fail.
*   **Constraint 2 (CON-002):** Uncontrolled CLI run scripts can overwrite production files if overwrite flags are set.
