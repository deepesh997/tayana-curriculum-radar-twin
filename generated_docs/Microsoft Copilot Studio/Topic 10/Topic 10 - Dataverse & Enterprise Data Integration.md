# Dataverse & Enterprise Data Integration – Overview

## Lesson Overview

In this lesson, you will master integrating **Microsoft Dataverse** and enterprise relational data stores with Microsoft Copilot Studio. Microsoft Dataverse is the secure, hyperscale data backbone of the Microsoft Power Platform, storing everything from business-critical CRM records and ERP transactions to agent definitions, security roles, and full conversation transcripts.

You will explore Dataverse security architecture (Role-Based Access Control / RBAC, Business Units, and Security Roles), design normalized **Table Relationships** (1:N, N:N, and polymorphic lookups), execute high-performance **OData filter queries** (`$select`, `$filter`, `$expand`) and FetchXML, perform full transactional **CRUD operations** (Create, Read, Update, Delete) via agent actions, enforce strict **Row-Level Access Permissions** and record ownership, and implement enterprise security patterns for handling **Sensitive Enterprise Data** (PII masking and column-level security).

## Learning Objectives

By the end of this lesson, you will be able to:

- **Explain** the Dataverse security hierarchy—including Tenant Scope, Business Units, Security Roles, and Column-Level Security profiles.
- **Model and navigate** Dataverse table relationships (1-to-Many, Many-to-Many, and parent/child hierarchies) within conversational dialogs.
- **Formulate** optimized OData queries using `$filter`, `$select`, `$orderby`, `$top`, and `$expand` to minimize payload overhead.
- **Implement** complete transactional CRUD operations (Create, Read, Update, Delete) from Copilot Studio agent tools.
- **Differentiate and configure** User-Context Execution (delegated security) vs. Application User Execution (service principal).
- **Enforce** Data Loss Prevention (DLP), column security masking, and audit compliance when handling personally identifiable information (PII).

## Prerequisites

Learners should complete **Topic 1: Introduction to Microsoft Copilot Studio**, **Topic 2: Environment Setup & Getting Started with Copilot Studio**, and **Topic 5: Variables, Entities & Power Fx**.

---

## 1. Introduction & Enterprise Context

Enterprise conversational AI cannot operate in a vacuum—it must interact directly with the corporate System of Record. When a sales manager asks: *"Show me all open opportunities over $50,000 closing this month for Contoso Pharmaceuticals, and update the probability to 80%"*, the agent must query relational tables across Account, Opportunity, and Contact entities, verify that the sales manager owns those records, apply updates, and log an audit trail.

Microsoft Dataverse provides a relational, secure, and natively integrated data layer that enforces these compliance rules out of the box.

---

## 2. Core Concept & Architectural Deep-Dive

### Dataverse Security & Relational Architecture

```
┌─────────────────────────────────────────────────────────────────────────────────────────┐
│                              DATAVERSE SECURITY & DATA HIERARCHY                        │
├─────────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                         │
│  ┌───────────────────────────────────────────────────────────────────────────────────┐  │
│  │ 1. TENANT & ENVIRONMENT CONTAINER                                                 │  │
│  │    • Isolated Dataverse database per Power Platform environment (Dev/Test/Prod).  │  │
│  │    • Data Loss Prevention (DLP) connector boundaries.                             │  │
│  └─────────────────────────────────────────┬─────────────────────────────────────────┘  │
│                                            │                                            │
│                                            ▼                                            │
│  ┌───────────────────────────────────────────────────────────────────────────────────┐  │
│  │ 2. BUSINESS UNITS & SECURITY ROLES (RBAC)                                         │  │
│  │    • Root BU $\rightarrow$ Regional BUs (North America, EMEA, APAC).              │  │
│  │    • Security Roles: Basic User, Customer Service Rep, Sales Manager.             │  │
│  │    • Privilege Depths: User (Basic), Business Unit (Local), Organization (Global).│  │
│  └─────────────────────────────────────────┬─────────────────────────────────────────┘  │
│                                            │                                            │
│                                            ▼                                            │
│  ┌───────────────────────────────────────────────────────────────────────────────────┐  │
│  │ 3. ROW-LEVEL PERMISSIONS & COLUMN-LEVEL SECURITY                                  │  │
│  │    • Record Ownership: User/Team owned vs. Organization owned.                    │  │
│  │    • Column Security Profiles: Masked SSN, Credit Card, Salary fields.            │  │
│  └─────────────────────────────────────────┬─────────────────────────────────────────┘  │
│                                            │                                            │
│                                            ▼                                            │
│  ┌───────────────────────────────────────────────────────────────────────────────────┐  │
│  │ 4. RELATIONAL TABLES & ODATA QUERY ENGINE                                         │  │
│  │    • Standard Tables: `Account`, `Contact`, `Incident (Case)`, `KnowledgeArticle`.│  │
│  │    • Custom Tables: `contoso_DeviceAsset`, `contoso_ExpenseClaim`.                │  │
│  │    • Relationships: 1:N (`Account` ──► `Contacts`), N:N (`Assets` ──► `Projects`).│  │
│  └───────────────────────────────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────────────────────────────┘
```

---

## 3. Key Components & Concepts

### 1. Table Relationships (1:N, N:N, Lookups)

Dataverse structures data relationally:
- **1-to-Many (1:N):** One Account has many Cases. Inside Copilot Studio, querying the parent account can automatically retrieve related child cases using `$expand`.
- **Many-to-Many (N:N):** Many Employees assigned to many Training Courses.
- **Lookup Columns:** Foreign key references linking child rows to parent primary keys.

---

### 2. High-Performance OData Filtering & FetchXML

To retrieve precise data without blowing out LLM context windows or incurring latency:

```
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                              ODATA QUERY PARAMETERS MATRIX                             │
├─────────────────────────┬────────────────────────────┬─────────────────────────────────┤
│ Parameter               │ Purpose                    │ Example Query Expression        │
├─────────────────────────┼────────────────────────────┼─────────────────────────────────┤
│ `$select`               │ Restrict returned columns  │ `$select=name,telephone1,email` │
├─────────────────────────┼────────────────────────────┼─────────────────────────────────┤
│ `$filter`               │ Conditional row filtering  │ `$filter=statecode eq 0 and     │
│                         │ (Comparison & Logical)     │ revenue gt 100000`              │
├─────────────────────────┼────────────────────────────┼─────────────────────────────────┤
│ `$expand`               │ Join related parent/child  │ `$expand=primarycontactid       │
│                         │ navigation records         │ ($select=fullname,emailaddress1)`│
├─────────────────────────┼────────────────────────────┼─────────────────────────────────┤
│ `$orderby`              │ Sort ordering              │ `$orderby=createdon desc`       │
├─────────────────────────┼────────────────────────────┼─────────────────────────────────┤
│ `$top`                  │ Max row limit              │ `$top=5`                        │
└─────────────────────────┴────────────────────────────┴─────────────────────────────────┘
```

#### Complex OData String for Agent Tool:
```
accounts?$select=name,revenue,address1_city&$filter=address1_city eq 'Seattle' and revenue ge 500000&$orderby=revenue desc&$top=3
```

---

### 3. Transactional CRUD Operations via Agent Actions

```
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                        DATAVERSE CRUD OPERATIONS IN AGENTS                             │
├─────────────────────────┬────────────────────────────┬─────────────────────────────────┤
│ Operation               │ Action Mechanism           │ Security Consideration          │
├─────────────────────────┼────────────────────────────┼─────────────────────────────────┤
│ Create (Insert)         │ Dataverse Connector        │ Validate all required fields;   │
│                         │ `Add a new row`            │ verify user has Create rights.  │
├─────────────────────────┼────────────────────────────┼─────────────────────────────────┤
│ Read (Query / Get)      │ Dataverse Connector        │ Filter by `$select`; enforce    │
│                         │ `List rows` / `Get row`    │ security trimming on search.    │
├─────────────────────────┼────────────────────────────┼─────────────────────────────────┤
│ Update (Patch)          │ Dataverse Connector        │ Present confirmation card with  │
│                         │ `Update a row`             │ record diff before execution.   │
├─────────────────────────┼────────────────────────────┼─────────────────────────────────┤
│ Delete (Destroy)        │ Dataverse Connector        │ Soft delete (set `statecode=1`) │
│                         │ `Delete a row`             │ instead of physical row purge.  │
└─────────────────────────┴────────────────────────────┴─────────────────────────────────┘
```

---

### 4. Permissions, Row-Level Access & Record Ownership

- **User-Context Delegated Execution (Recommended):** The agent executes Dataverse queries under the calling user's Entra ID identity. If John Doe is a Tier-1 rep, the agent cannot view VIP executive cases that John's security role forbids.
- **Application User Execution (Service Principal):** The agent executes queries using a shared tenant system user. Used only for public knowledge bases or unauthenticated customer web portals.
- **Record Ownership:** Rows are owned by specific Users or Teams. Sharing rules grant temporary access without altering core security roles.

---

### 5. Handling Sensitive Enterprise Data & PII Masking

- **Column-Level Security Profiles:** Restrict viewing of sensitive attributes (e.g., Credit Card Numbers, Bank Account Details, Date of Birth). If an agent attempts to query a secured column without permission, Dataverse returns `null` or masked asterisks (`****-****-****-1234`).
- **Data Loss Prevention (DLP):** Block the Dataverse connector from sharing data with non-business social or public connectors.
- **Auditing:** Enable Dataverse entity auditing to log every read, update, and delete executed by the AI agent.

---

## 4. How It Works in Practice: Step-by-Step Dataverse Query Setup

### Step 1: Author a Dataverse Query Cloud Flow
1. In your solution $\rightarrow$ Create a Cloud Flow: `QueryUserOpenCases`.
2. Trigger: **When Microsoft Copilot Studio calls a flow**.
   - Input: `UserEmail` (String).
3. Action: **Microsoft Dataverse $\rightarrow$ List rows**.
   - Table name: `Cases (incidents)`
   - Filter rows: `_customerid_value eq '@{triggerBody()['text']}' and statecode eq 0`
   - Select columns: `ticketnumber,title,prioritycode,createdon`
   - Sort by: `createdon desc`
   - Row count: `5`
4. Action: **Return value(s) to Microsoft Copilot Studio**.
   - Output: `CasesJson` $\rightarrow$ Serialize returned list to JSON.

### Step 2: Bind Dataverse Output to an Adaptive Card in Copilot Studio
1. In Copilot Studio $\rightarrow$ Call action `QueryUserOpenCases`.
2. Pass `User.Email`.
3. Parse the returned `CasesJson` using Power Fx `ParseJSON()`.
4. Render open cases inside a structured Adaptive Card container.

---

## 5. Practical Example: Power Fx Dataverse OData Filter

```powerfx
// Dynamically building OData filter string in Power Fx
Set(Topic.ODataFilterQuery, 
    $"statecode eq 0 and cr_urgency eq '{Topic.SelectedUrgency}' and contains(title, '{Topic.SearchKeyword}')"
)
```

---

## 6. Common Pitfalls & How to Avoid Them

- **Querying Without `$select` Column Limits:** Fetching all 150 columns of the `Account` table overloads token capacity and slows response times. *Remedy:* Always specify `$select` with only the 3–5 necessary fields.
- **Bypassing Row-Level Security with Service Principals:** Running all queries as an elevated admin exposes confidential records to unauthorized users. *Remedy:* Enforce user-delegated authentication.
- **Hard Deleting Dataverse Rows:** Calling physical delete actions makes data recovery impossible. *Remedy:* Update the `statuscode` or `statecode` to Inactive/Cancelled (soft delete).
- **Ignoring GUID Lookup Formatting:** In OData filters, lookup columns must be referenced using `_columnname_value eq GUID`. *Remedy:* Always use the `_value` suffix for foreign keys.

---

## 7. Best Practices

- **Create Dedicated Security Roles for Agents:** Follow the principle of least privilege, granting only necessary Read/Write access.
- **Index High-Frequency Filter Columns:** Add Dataverse database indexes on custom columns used in `$filter` clauses to ensure sub-second response times.
- **Use Views for Pre-Filtered Sets:** Query Dataverse System Views (e.g., `Active Cases`) instead of constructing complex manual queries.
- **Sanitize User Inputs to Prevent OData Injection:** Validate strings using regex before concatenating into `$filter` strings.

---

## 8. Summary & Key Takeaways

- **Microsoft Dataverse** is the enterprise relational data store powering Copilot Studio state, configuration, and business records.
- **Dataverse Security** spans Business Units, RBAC Security Roles, Record Ownership, and Column-Level Security profiles.
- **OData Filtering** (`$select`, `$filter`, `$expand`) ensures high-speed, token-efficient data retrieval.
- **PII Governance** protects sensitive enterprise assets through column masking, DLP policies, and audit trails.

---

## Review Questions & Exercises

1. **Security Evaluation:** What is the difference between User-Context execution and Application-User execution when an agent queries Dataverse?
2. **OData Query Construction:** Write an OData query that retrieves the `title`, `ticketnumber`, and `createdon` of the 5 most recent active cases where `prioritycode` is High.
3. **PII Protection:** How do Column Security Profiles prevent unauthorized employees from seeing salary data in an HR agent?
4. **Hands-On Dataverse Exercise:** In Copilot Studio, create a topic that accepts a customer's phone number, queries the Dataverse `Contact` table, and returns the customer's full name and account manager.
