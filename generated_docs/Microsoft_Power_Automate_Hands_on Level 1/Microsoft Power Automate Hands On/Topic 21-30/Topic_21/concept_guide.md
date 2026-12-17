# Lesson 21: Solutions
## Concept Guide • Topic 21: Solutions

---

### Overview

When building cloud flows, citizen developers often create them in their personal space. While simple, this blocks **Application Lifecycle Management (ALM)**. Individual flows cannot be version-controlled, cannot track dependency paths, and must be recreated card-by-card when moved to another environment.

To build production-grade workflows, developers use **Solutions**. This concept guide details ALM packaging, custom publishers, and the structural differences between Managed and Unmanaged solutions.

---

### 1. Application Lifecycle Management (ALM) in Power Platform

**ALM** is the lifecycle management of software assets, including development, testing, deployment, and maintenance.

```mermaid
graph LR
    A["Dev Environment (Build logic in Unmanaged Solution)"] -->|Export Managed Zip| B["UAT Environment (Verify in Locked Managed Solution)"]
    B -->|Import Managed Zip| C["Prod Environment (Run in Locked Managed Solution)"]
```

* **Development (Dev):** Flows are built, edited, and debugged.
* **User Acceptance Testing (UAT/Test):** Business stakeholders test and sign off on flows using mock data.
* **Production (Prod):** Active environment running live business operations.

Solutions act as container envelopes. Instead of moving individual files, developers package the entire solution folder containing flows, connection references, tables, and variables, and transport it as a single zip file.

---

### 2. Custom Publishers and Schema Prefixes

Every solution has a **Publisher**. The publisher represents the organization or developer who built the solution.
* **The prefix rule:** When you define a custom publisher, you set a unique prefix (e.g. `tr_` or `corp_`).
* When you create custom variables, tables, or columns inside the solution, the platform prepends the prefix to the schema name (e.g., `tr_EmailAddress`). This prevents naming collisions if you import third-party solutions into the same environment.

---

### 3. Managed vs. Unmanaged Solutions

When exporting a solution, you must choose its target type:

| Attribute | Unmanaged Solution | Managed Solution |
| :--- | :--- | :--- |
| **Purpose** | Development / Backup / Sharing source. | Production deployment / Release. |
| **Asset Modifiability** | Fully editable. Assets can be added, deleted, or altered. | Locked. Assets cannot be modified in the target environment. |
| **Deinstall Behavior** | Deleting the solution deletes the container but leaves the flows in the environment. | Deleting the solution purges the container and all nested assets completely. |
| **ALM Step** | Dev Environment. | UAT and Production Environments. |

By exporting flows as Managed solutions for Production, you prevent local users from altering workflows, protecting system stability.
 Richmond, USA
