# Requirement Document: Microsoft AI Builder Level 2
## Topic 6: Customer Feedback Intelligence Dashboard

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 6 - Customer Feedback Intelligence Dashboard |
| **Course** | Microsoft AI Builder Hands-on for Power Automate - Level 2 |
| **Target Audience** | Business Automation Engineer / Citizen Developer / Functional Consultant |
| **Version** | 2.0 |
| **Status** | Approved |
| **Release Date** | September 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
Build an intermediate **Customer Experience (CX) Intelligence Pipeline** that automatically captures customer feedback submitted via **Microsoft Forms** or inbound support emails, executes three sequential AI Builder cognitive models (**Sentiment Analysis**, **Custom Category Classification**, and **Key Phrase Generation**), writes structured sentiment analytics to Microsoft Dataverse, and automatically alerts department leadership via **Microsoft Teams** whenever a critical negative review (Detractor) is detected.

#### 2.2 Learning Scope
* **In Scope:**
  * Triggering on survey submission via Microsoft Forms *When a new response is submitted*.
  * Retrieving detailed survey answers using *Get response details*.
  * Chaining Model 1: **Analyze sentiment of text with the prebuilt model** (Determining overall valence and confidence scores).
  * Chaining Model 2: **Classify text into categories with your custom model** (Mapping comments to Product, Service, or Pricing).
  * Chaining Model 3: **Generate key phrases** (Extracting salient discussion themes).
  * Storing multi-dimensional analytics in Dataverse table `cr001_CustomerFeedbackAnalytics`.
  * Triggering an immediate high-priority alert card in Microsoft Teams `#Customer-Escalations` when negative sentiment score $\ge 0.85$.
* **Out of Scope:**
  * External social media Twitter/X streaming firehose API connection.

---

### 3. Prerequisites
* Power Platform Developer sandbox with Microsoft Dataverse.
* Microsoft Forms survey titled `Customer Satisfaction Survey` containing a text question `FeedbackComments`.
* Pre-trained Category Classification model.
* AI Builder capacity credits.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Business Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-601** | Real-Time CX Visibility | Feedback must be analyzed immediately upon submission rather than waiting for monthly reporting cycles. | Critical |
| **BRD-602** | Rapid Detractor Intervention | Customers expressing extreme dissatisfaction must be flagged for management outreach within 15 minutes. | Critical |
| **BRD-603** | Structured Feedback Mining | Free-form customer text must be categorized into operational buckets to identify product bug trends. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-601** | Automated Forms Integration | Seamlessly triggers the instant a survey is submitted online. | High |
| **PRD-602** | Granular Sentiment Probabilities | Captures individual positive, neutral, and negative probability decimals. | High |
| **PRD-603** | Executive Escalation Card | Dispatches rich Teams alert cards displaying customer identity, sentiment score, and top key phrases. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements
* **FR-601:** Trigger: Microsoft Forms *When a new response is submitted*.
* **FR-602:** Action: Microsoft Forms *Get response details* retrieves `FeedbackComments`.
* **FR-603:** Action: AI Builder *Analyze sentiment of text with the prebuilt model*.
* **FR-604:** Action: AI Builder *Classify text into categories with your custom model*.
* **FR-605:** Action: AI Builder *Generate key phrases*.
* **FR-606:** Action: Dataverse *Add a new row* (`Customer Feedback Analytics`).
* **FR-607:** Condition: If `Sentiment == 'Negative'` AND `NegativeScore >= 0.85`:
  * Post alert to Microsoft Teams `#Customer-Escalations`.

#### 6.2 Non-Functional Requirements
* **NFR-601 (Processing Speed):** Total pipeline from Form submission to Teams alert must execute in $< 5$ seconds.
* **NFR-602 (Security):** Secure Inputs and Outputs enabled on all cognitive actions.