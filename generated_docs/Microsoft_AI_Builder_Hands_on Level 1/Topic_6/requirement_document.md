# Requirement Document: Microsoft AI Builder Hands-On Course
## Topic 6: Customer Churn Prediction Workflow

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 6 - Customer Churn Prediction Workflow |
| **Course** | Microsoft AI Builder Hands-on for Power Automate - Level 1 |
| **Target Audience** | Business Automation Engineer / Citizen Developer / Functional Consultant |
| **Version** | 1.0 |
| **Status** | Approved |
| **Release Date** | September 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
Train and deploy a binary **Prediction Model** in AI Builder to forecast customer churn using historical Microsoft Dataverse account records. Integrate the trained model into an automated Power Automate cloud workflow using the **Predict by record ID** action card to evaluate customer risk scores dynamically and dispatch proactive retention tasks to account managers.

#### 2.2 Learning Scope
* **In Scope:**
  * Understanding Binary Prediction (Yes/No), Multi-Class, and Numerical Prediction models.
  * Preparing a clean, balanced historical Dataverse table (`cr001_CustomerAccounts`) with target column `HasChurned` (Two Options: Yes/No).
  * Selecting predictive feature columns (e.g., `SupportTicketsCount`, `MonthlySpend`, `TenureMonths`, `DaysSinceLastLogin`).
  * Training and evaluating the model performance score (ROC/AUC score $\ge 75\%$) and examining feature influence charts.
  * Building an automated flow triggered when an account is updated or on a recurring schedule.
  * Consuming the model via **Predict by record ID** passing the Dataverse Account GUID.
  * Evaluating probability thresholds ($> 0.75$) and posting Teams high-risk alerts.
* **Out of Scope:**
  * Advanced hyperparameter tuning via Azure Machine Learning Notebooks.

---

### 3. Prerequisites
* Power Platform Developer sandbox with Dataverse.
* Historical customer accounts table in Dataverse with at least 1,000 historical records (or at least 100 per binary class for training).
* AI Builder capacity credits.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Business Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-601** | Proactive Churn Prevention | Acquiring new customers costs 5x more than retaining existing accounts. Churn must be predicted before contract expiration. | Critical |
| **BRD-602** | Explainable AI Predictions | Account managers need to know *why* an account is at risk (e.g., low login frequency vs. open tickets). | High |
| **BRD-603** | Automated Account Triage | High-risk accounts must trigger immediate follow-up tasks in Dynamics 365 or Teams. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-601** | Binary Predictive Classification | Predicts `Yes` or `No` churn outcome with float probability decimal. | High |
| **PRD-602** | Feature Explanation Token | Returns top contributing factors influencing each individual prediction. | High |
| **PRD-603** | Automated Alert Dispatch | Automatically creates a high-priority task and alerts the account manager when churn probability exceeds 75%. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements
* **FR-601:** Model shall be trained as a **Binary Prediction Model** named `Customer Churn Risk Predictor`.
* **FR-602:** Target column: `cr001_HasChurned` (`Yes` / `No`).
* **FR-603:** Flow shall trigger when a customer account row in Dataverse is modified.
* **FR-604:** Flow shall invoke the action **Predict by record ID** passing the Account GUID.
* **FR-605:** If predicted probability $\ge 0.75$, flow shall post an alert card in Microsoft Teams `#Account-Retention` and update Dataverse column `cr001_ChurnRiskScore`.

#### 6.2 Non-Functional Requirements
* **NFR-601 (Model Performance):** Model performance score must be graded *B or A* (ROC/AUC $\ge 75\%$).
* **NFR-602 (Data Leakage Guardrail):** Columns containing future knowledge (e.g., `TerminationDate`) must be excluded from features.