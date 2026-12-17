# Concept Guide: Tools Hands-On Course
## Topic 21: Hygen Integration (Code & Project Scaffolding)

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_21/requirement_document.md) | **Concept Guide** | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_21/implementation_plan.md) | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_21/test_plan.md)

---

This concept guide details template engines, frontmatter metadata rules, CLI arguments mapping, and code injection mechanics.

---

### 1. Scaffolding Pipeline Architecture
Hygen parses template folders, replaces placeholders, and writes the output files to their configured destination directories.

```mermaid
graph TD
    subgraph CLI Terminal
        Cmd[hygen component new --name Button]
    end
    subgraph Hygen Engine
        Parser[Argument Parser]
        TemplateLoader[Template Directory Loader]
        Frontmatter[Frontmatter YAML Reader]
        EJS[EJS Template Compiler]
    end
    subgraph Project Directory
        NewFile[New React Component File]
        Index[Index Registry File]
    end

    Cmd -->|1. Trigger command| Parser
    Parser -->|2. Load component templates| TemplateLoader
    TemplateLoader -->|3. Read configuration headers| Frontmatter
    Frontmatter -->|4. Compile EJS template variables| EJS
    EJS -->|5. Write generated file| NewFile
    EJS -->|6. Inject export declaration| Index
```

---

### 2. Core Concepts & Definitions

#### 2.1 Code Scaffolding
Scaffolding automates the creation of starter code and folder structures. It ensures that components, API routes, and test files follow the same naming and folder standards across the project.

#### 2.2 Template Frontmatter Configuration
Hygen templates use YAML frontmatter headers to define output rules:
*   `to`: The destination path of the generated file (e.g. `src/components/<%= name %>/index.tsx`).
*   `inject`: Set to `true` to modify an existing file instead of creating a new one.
*   `after` / `before`: Specifies the text anchor where new code should be injected.

#### 2.3 EJS Templating Syntax
Embedded JavaScript (EJS) maps dynamic variables into templates:
*   `<%= name %>`: Renders the variable value.
*   `<%= h.changeCase.pascal(name) %>`: Applies built-in helper functions (like converting `my-button` to `MyButton`).
*   `<% if (props) { %> ... <% } %>`: Conditionally renders blocks of code.

#### 2.4 Code Registry Injection
Instead of forcing developers to manually import new files into index registries, the injector automates this step. It searches target index files for anchor comments (e.g. `// IMPORTS`) and appends the new import statement directly.

---

### 3. Template Structures
Standard formats for Hygen templates:

#### 3.1 Component Template EJS (`index.ejs.t`)
```ejs
---
to: src/components/<%= h.changeCase.pascal(name) %>/index.tsx
---
import React from 'react';

export interface <%= h.changeCase.pascal(name) %>Props {
  label: string;
}

export const <%= h.changeCase.pascal(name) %>: React.FC<<%= h.changeCase.pascal(name) %>Props> = ({ label }) => {
  return <button>{label}</button>;
};
```

#### 3.2 Index Export Injection EJS (`inject.ejs.t`)
```ejs
---
to: src/components/index.ts
inject: true
after: "// EXPORTS"
---
export * from './<%= h.changeCase.pascal(name) %>';
```
