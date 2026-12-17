# Requirement Document: Microsoft AI Builder Level 2
## Topic 8: Sales Lead Qualification Automation

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 8 - Sales Lead Qualification Automation |
| **Course** | Microsoft AI Builder Hands-on for Power Automate - Level 2 |
| **Target Audience** | Business Automation Engineer / Citizen Developer / Functional Consultant |
| **Version** | 2.0 |
| **Status** | Approved |
| **Release Date** | September 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
Build an intermediate **Predictive CRM Lead Qualification Solution** that evaluates newly submitted sales inquiries stored in Microsoft Dataverse or Dynamics 365, invokes a trained **AI Builder Binary Prediction model** to forecast deal conversion probability, dynamically prioritizes high-value opportunities (Conversion Probability $\ge 70\%$), automatically assigns high-tier leads to Senior Account Executives, schedules follow-up tasks, and dispatches high-priority alert cards to sales channels in Microsoft Teams.

#### 2.2 Learning Scope
* **In Scope:**
  * Triggering on new sales lead row addition in Dataverse table `cr001_SalesLeads`.
  * Invoking AI Builder **Predict by record ID** passing the Lead GUID.
  * Evaluating predictive feature attributes: `AnnualRevenue`, `CompanySize`, `IndustrySector`, `WebsiteVisits`.
  * Outputting predicted outcome (`WillConvert: Yes/No`) and float conversion probability decimal.
  * Conditional triage:
    * If `Probability >= 0.70`: Status $\leftarrow$ `Qualified - High Value` $ightarrow$ Assign to Senior AE $ightarrow$ Teams alert.
    * If `Probability < 0.70`: Status $\leftarrow$ `Nurture - Marketing Queue`.
  * Updating Dataverse lead record with prediction score and assigned owner.
* **Out of Scope:**
  * Multi-touch attribution Markov chain econometric modeling.

---

### 3. Prerequisites
* Power Platform Developer sandbox with Microsoft Dataverse.
* Trained Binary Prediction model: `Sales Lead Conversion Predictor` (from historical CRM data).
* AI Builder capacity credits.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Business Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-801** | Rapid Lead Qualification | Inbound leads contacted within 15 minutes convert at 3x the rate of leads contacted after 24 hours. | Critical |
| **BRD-802** | Algorithmic Prioritization | Senior sales executives must focus their energy on leads with the highest statistical propensity to close. | Critical |
| **BRD-803** | Automated CRM Lifecycle | Lead status, scoring probabilities, and ownership routing must update in Dataverse with zero manual data entry. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-801** | Real-Time Record Scoring | Evaluates lead conversion probability the instant a web inquiry form is submitted. | High |
| **PRD-802** | Automated Owner Assignment | Directs high-probability leads to senior sales representatives based on score. | High |
| **PRD-803** | Teams High-Value Alert | Sends celebration and action card to sales channels with direct CRM deep-links. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements
* **FR-801:** Trigger: Dataverse *When a row is added, modified, or deleted* on `cr001_SalesLeads`.
* **FR-802:** Action AI Builder *Predict by record ID* invokes `Sales Lead Conversion Predictor`.
* **FR-803:** Condition evaluates: `Probability >= 0.70`.
  * If True: Update Dataverse status $ightarrow$ `Qualified - High Value`, Owner $ightarrow$ `SeniorAE@contoso.com`, dispatch Teams alert.
  * If False: Update Dataverse status $ightarrow$ `Nurture Queue`.

#### 6.2 Non-Functional Requirements
* **NFR-801 (Model Accuracy):** Prediction model ROC/AUC score must be graded *B or A* ($\ge 75\%$).
* **NFR-802 (Latency):** Lead qualification and owner assignment must execute in $< 3$ seconds.