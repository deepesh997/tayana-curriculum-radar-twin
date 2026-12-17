# Step-by-Step Implementation Plan: Tools Hands-On Course
## Topic 21: Hygen Integration (Code & Project Scaffolding)

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_21/requirement_document.md) | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_21/concept_guide.md) | **Step-by-Step Implementation Plan** | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_21/test_plan.md)

---

### 📋 Table of Contents
*   [Step 1: Install Hygen Globally](#step-1-install-hygen-globally)
*   [Step 2: Initialize the Templates Folder](#step-2-initialize-the-templates-folder)
*   [Step 3: Create Component EJS Templates](#step-3-create-component-ejs-templates)
*   [Step 4: Create Index Export Injections](#step-4-create-index-export-injections)
*   [Step 5: Setup the Base Registry File](#step-5-setup-the-base-registry-file)
*   [Step 6: Execute Scaffolding Commands (CLI)](#step-6-execute-scaffolding-commands-cli)
*   [Step 7: Verify File Generation Layouts](#step-7-verify-file-generation-layouts)
*   [Step 8: Construct n8n Scaffolding Webhooks](#step-8-construct-n8n-scaffolding-webhooks)
*   [Step 9: End-to-End Scaffolding Run & Verification](#step-9-end-to-end-scaffolding-run--verification)

---

This step-by-step guide walks you through installing Hygen, creating EJS templates, configuring code injection points, and automating scaffolding runs.

---

### Step 1: Install Hygen Globally
Install the CLI tool:

1.  Open your terminal and install Hygen:
    ```bash
    npm install -g hygen
    ```
2.  Verify the installation:
    ```bash
    hygen --version
    ```

---

### Step 2: Initialize the Templates Folder
1.  Navigate to your sandbox project root directory in the terminal.
2.  Initialize the template folder structure:
    ```bash
    hygen init self
    ```
3.  Verify a `_templates` directory is created in your root.

---

### Step 3: Create Component EJS Templates
Create a new generator for React components:

1.  Create the generator directory: `mkdir -p _templates/component/new`.
2.  Create the template file: `_templates/component/new/index.ejs.t`.
3.  Paste the template content:
    ```ejs
    ---
    to: src/components/<%= h.changeCase.pascal(name) %>/index.tsx
    ---
    import React from 'react';

    export const <%= h.changeCase.pascal(name) %> = () => {
      return <div><%= h.changeCase.pascal(name) %> component</div>;
    };
    ```

---

### Step 4: Create Index Export Injections
Automate registering new components:

1.  Create an injection template file: `_templates/component/new/inject.ejs.t`.
2.  Paste the template content:
    ```ejs
    ---
    to: src/components/index.ts
    inject: true
    after: "// EXPORTS"
    ---
    export * from './<%= h.changeCase.pascal(name) %>';
    ```

---

### Step 5: Setup the Base Registry File
Ensure the injection target file exists:

1.  Create the base directory: `mkdir -p src/components`.
2.  Create the index file: `src/components/index.ts`.
3.  Add the export anchor comment:
    ```typescript
    // EXPORTS
    ```

---

### Step 6: Execute Scaffolding Commands (CLI)
Run the generator to scaffold a new component:

1.  Open your terminal in the project root.
2.  Run the generation command:
    ```bash
    hygen component new --name Button
    ```
3.  Check the terminal output: verify it displays the created component path and modified index file.

---

### Step 7: Verify File Generation Layouts
1.  Open `src/components/Button/index.tsx`. Verify the code is generated and Pascal-cased:
    ```typescript
    import React from 'react';
    export const Button = () => ...
    ```
2.  Open `src/components/index.ts`. Verify the export statement was injected below the anchor comment:
    ```typescript
    // EXPORTS
    export * from './Button';
    ```

---

### Step 8: Construct n8n Scaffolding Webhooks
Trigger code generation programmatically:

1.  Open n8n and add a **Webhook Node** listening for POST requests.
2.  Add an **Execute Command Node**:
    *   Command: `hygen component new --name {{ $json.componentName }}`.
    *   Set the working directory to your project root.
3.  Activate the n8n workflow.

---

### Step 9: End-to-End Scaffolding Run & Verification
1.  Send a POST request to your n8n webhook: `{"componentName": "Card"}`.
2.  Confirm the n8n execution runs successfully.
3.  Open your file explorer: verify the folder `src/components/Card` is created.
4.  Open `src/components/index.ts`: confirm `export * from './Card';` is injected.
