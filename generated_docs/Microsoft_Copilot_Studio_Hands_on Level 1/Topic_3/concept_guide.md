# Lesson 3: Customer Support Conversation Bot
## Concept Guide • Topic 3: Customer Support Conversation Bot

---

### Overview

While generative RAG is ideal for unstructured knowledge queries, structured business transactions—such as logging a customer service ticket or verifying account numbers—require deterministic precision. In Microsoft Copilot Studio, **Entities**, **Variables**, and **Conversation Nodes** form the foundation of transactional dialogs.

In this module, learners will build an interactive **Customer Support Conversation Bot** capable of greeting customers, collecting account numbers and issue descriptions, categorizing requests using custom entities with synonyms, and routing unresolved issues to specialized support tiers.

#### Learning Objectives
By the end of this guide, trainees will be able to:
1. **Explain** the role of **Entities** and **Slot-Filling** in conversational systems.
2. **Differentiate** between pre-built System Entities (Email, Phone, Number) and Custom Closed-List Entities.
3. **Configure** custom entity synonyms to handle colloquial variations in user speech.
4. **Manage** Variable scopes: Topic Variables, Global Variables, and System Variables.
5. **Implement** multi-turn slot-filling loops that validate customer identity before routing.
6. **Design** clear escalation flows to hand off complex tickets to human support specialists.

---

### 1. Entities and the Slot-Filling Paradigm

In conversational AI, an **Entity** represents a real-world unit of information that the bot extracts from natural language:

```mermaid
graph TD
    Input["User Input: 'Hi, I have a billing issue with invoice INV-99824 and my email is alex@contoso.com'"]
    
    subgraph EntityExtraction["Entity Extraction Engine"]
        E1["Support Category Entity: 'billing'"]
        E2["Regex Entity (Invoice ID): 'INV-99824'"]
        E3["System Entity (Email): 'alex@contoso.com'"]
    end
    
    subgraph TargetVariables["Conversation Memory (Variables)"]
        V1["varIssueType = 'Billing'"]
        V2["varInvoiceNumber = 'INV-99824'"]
        V3["varCustomerEmail = 'alex@contoso.com'"]
    end

    Input --> EntityExtraction
    E1 --> V1
    E2 --> V2
    E3 --> V3
```

#### What is Slot-Filling?
If the user provides all three pieces of data in their first message (*"My email is alex@contoso.com and my invoice INV-99824 has a billing error"*), the copilot extracts all three entities immediately and **skips** the individual question nodes. If any piece is missing, the copilot only asks for the missing "slot". This produces a smooth, human-like conversation.

---

### 2. Pre-Built System Entities vs. Custom Entities

Copilot Studio provides two primary categories of entities:

| Entity Type | Definition & Purpose | Examples |
| :--- | :--- | :--- |
| **System Entities** | Built-in extractors trained on massive linguistic datasets across multiple languages. Ready to use out-of-the-box. | `Email`, `Phone number`, `Person name`, `Date and time`, `Number`, `City`, `State`. |
| **Custom Entities (Closed List)** | A discrete dictionary of values defined by the bot author, each with synonyms. | Support Categories: `Billing` (synonyms: *invoice, charge, payment, refund*); `Technical` (synonyms: *bug, crash, outage, error*). |
| **Custom Entities (Regex / Regular Expression)** | Pattern-based extractors for formal enterprise IDs. | Employee ID: `EMP-[0-9]{5}`; Order Number: `ORD-[A-Z]{2}-[0-9]{4}`. |

---

### 3. Variable Scope Architecture

Variables store extracted information throughout the conversation lifecycle:

```mermaid
graph TD
    subgraph TopicScope["Topic Scope (e.g. varCustomerChoice)"]
        T1[Accessible only within the active topic]
        T2[Discarded when topic completes]
    end

    subgraph GlobalScope["Global Scope (e.g. Global.UserEmail)"]
        G1[Accessible across all topics during session]
        G2[Retained until conversation resets]
    end

    subgraph SystemScope["System Scope (e.g. System.User.DisplayName)"]
        S1[Pre-populated by channel authentication]
        S2[Read-only platform metadata]
    end
```

* **Topic Variables:** Clean and isolated; prevent accidental variable name collisions across large authoring teams.
* **Global Variables (`Global.VarName`):** Essential when user identity (e.g., `Global.CustomerID`) collected in the greeting must be used later in billing or scheduling topics.

---

### 4. Support Routing & Escalation Design

When an issue cannot be resolved by standard self-service dialogs, the conversation must branch cleanly into an **Escalation Path**:
1. **Tier 1 (Automated Guidance):** The bot attempts to provide immediate troubleshooting steps.
2. **Resolution Confirmation:** The bot asks: *"Did this fix your issue?"*
3. **Tier 2 Escalation:** If the user selects *"No"*, the bot gathers priority level and routes the ticket to the human escalation team with full session context.

---

### 5. Portfolio Showcase Value

Adding this project to your professional portfolio demonstrates:
* Mastery of multi-turn conversational dialog design and stateful variable management.
* Deep knowledge of NLU slot-filling, pre-built system entities, and custom entity dictionaries.
* Experience building realistic customer support triage workflows with fallback and escalation protocols.
