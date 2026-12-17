# Lesson 9: Sales Inquiry & Lead Qualification Copilot
## Concept Guide • Topic 9: Sales Inquiry & Lead Qualification Copilot

---

### Overview

Generating high-quality sales pipeline is critical for any commercial enterprise. When prospective clients visit a website or customer portal, capturing their interest immediately and qualifying their purchasing intent can significantly improve sales conversion rates.

In this module, learners will build an autonomous **Sales Inquiry & Lead Qualification Copilot** in Microsoft Copilot Studio. This copilot engages inbound prospects in multi-turn dialogues, gathers project scope and budget requirements, computes a lead qualification score (Hot, Warm, Cold), inserts the structured record directly into **Microsoft Dataverse**, and dispatches instant sales alerts using Power Automate.

#### Learning Objectives
By the end of this guide, trainees will be able to:
1. **Explain** the role of Microsoft Dataverse as the relational data foundation for Copilot Studio and Power Platform.
2. **Design** a conversational sales discovery and qualification rubric (BANT framework: Budget, Authority, Need, Timeline).
3. **Capture** discrete prospect attributes: Contact details, company size, timeline, and budget.
4. **Insert and manage** structured records in a Dataverse table using Power Automate.
5. **Classify** lead urgency dynamically and alert account executives in real time.

---

### 1. Dataverse & Sales Pipeline Architecture

Microsoft Dataverse provides a secure, relational database native to the Power Platform. When the sales copilot interacts with a prospect, the gathered attributes are persisted into Dataverse tables for CRM reporting and sales rep follow-up:

```mermaid
sequenceDiagram
    autonumber
    actor Prospect as Prospective Buyer
    participant Copilot as Copilot Studio
    participant Flow as Power Automate
    participant Dataverse as Microsoft Dataverse (Lead Table)
    actor SalesRep as Sales Executive (Outlook / CRM)

    Prospect->>Copilot: "We want to implement enterprise AI for 500 users"
    Copilot->>Copilot: Conducts BANT discovery: Name, Email, Company, Budget, Timeline
    Note over Copilot: Computes Lead Score: "HOT" (Budget > $50k & Immediate Timeline)
    Copilot->>Flow: Passes lead attributes + Score
    Flow->>Dataverse: Executes "Add a new row" into 'Sales Leads' table
    Dataverse-->>Flow: Confirms Record ID (GUID)
    Flow->>SalesRep: Dispatches urgent lead notification email
    Flow-->>Copilot: Returns { Status: "Captured", LeadReferenceID: "LEAD-10492" }
    Copilot->>Prospect: "Thank you! An Enterprise Specialist will contact you within 2 business hours."
```

---

### 2. Conversational Lead Qualification (BANT Methodology)

To prevent sales reps from wasting time on unqualified leads, the copilot executes a structured qualification framework:

| BANT Dimension | Conversational Question Node | Extracted Entity & Variable |
| :--- | :--- | :--- |
| **Need** | *"What primary business problem are you looking to solve?"* | Text (`varNeedDescription`) |
| **Budget** | *"What is your estimated project budget?"* Options: `<$10k`, `$10k-$50k`, `>$50k` | Multiple Choice (`varBudgetTier`) |
| **Timeline** | *"When are you looking to deploy this solution?"* Options: `Immediately (<1 mo)`, `1-3 months`, `6+ months` | Multiple Choice (`varTimeline`) |
| **Authority & Contact** | Prospect Name, Corporate Email, and Company Name | System Entities (`Person name`, `Email`, `Text`) |

---

### 3. Dynamic Lead Scoring Matrix

The copilot evaluates the captured parameters to assign a priority rating:
* **HOT LEAD:** Budget `>$50k` AND Timeline `Immediately (<1 mo)`. Triggers immediate high-priority alert.
* **WARM LEAD:** Budget `$10k-$50k` OR Timeline `1-3 months`. Scheduled for standard SDR outreach.
* **COLD / NURTURE:** Budget `<$10k` OR Timeline `6+ months`. Directed to self-guided documentation and webinars.

---

### 4. Direct Table Operations in Microsoft Dataverse

Through Power Automate's **Microsoft Dataverse connector**, data collected in chat is committed directly to relational columns:
* Primary Column: `FullName`
* Email Column: `EmailAddress`
* Estimated Budget: `BudgetAmount`
* Lead Rating: `LeadRatingOptionSet` (Hot, Warm, Cold)
* Created Via: `Copilot Studio Web Agent`

---

### 5. Portfolio Showcase Value

Adding this project to your professional portfolio demonstrates:
* Enterprise CRM integration and lead lifecycle automation.
* Direct mastery of Microsoft Dataverse relational tables and column mappings.
* Implementation of algorithmic qualification logic directly inside conversational systems.
