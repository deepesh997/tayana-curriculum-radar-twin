# Requirement Document: Microsoft AI Builder Hands-On Course
## Topic 1: Create Your First AI Builder Flow

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 1 - Create Your First AI Builder Flow |
| **Course** | Microsoft AI Builder Hands-on for Power Automate - Level 1 |
| **Target Audience** | Business Automation Engineer / Citizen Developer / Functional Consultant |
| **Version** | 1.0 |
| **Status** | Approved |
| **Release Date** | September 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The primary objective of this module is to guide first-time learners through provisioning a governed Power Platform development sandbox, navigating the Power Automate AI Hub interface, constructing their first cognitive cloud workflow using an AI Builder action card, connecting inputs/outputs, and testing execution to establish foundational mastery of AI-driven automation.

#### 2.2 Learning Scope
* **In Scope:**
  * Navigating the Power Platform maker portal (`https://make.powerautomate.com/`) and verifying the active Developer/Sandbox environment.
  * Navigating to the **AI hub** and exploring prebuilt models versus custom model builders.
  * Creating a unified sandbox **Solution** container (`AIBuilderHandsOnSandbox`) for enterprise ALM portability.
  * Building an **Instant Cloud Flow** triggered manually with user-provided text inputs.
  * Adding and configuring the AI Builder action card: **Analyze sentiment of text with the prebuilt model**.
  * Configuring action parameters, inspection settings, and reading output tokens (`Sentiment`, `Confidence scores`).
  * Formatting output notifications via email or Teams message.
* **Out of Scope:**
  * Custom neural model training or dataset labeling (covered in Topics 3–7).
  * On-premises gateway or desktop RPA configurations.

---

### 3. Prerequisites
* Active Microsoft 365 / Power Platform trial or developer tenant.
* Access to a Dataverse database enabled within the environment.
* Sufficient AI Builder trial capacity credits allocated.
* Office 365 Outlook connection authorized.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Business Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-101** | Rapid Cognitive Triage | Organizations receive thousands of customer comments weekly and require automated real-time sentiment evaluation without manual reading. | High |
| **BRD-102** | Governed Solution Packaging | All AI automation assets must reside in Power Platform Solutions to ensure seamless deployment across Dev, Test, and Prod environments. | High |
| **BRD-103** | Low-Code Accessibility | Business analysts must be able to deploy cognitive machine learning capabilities without writing custom Python or Azure ML scripts. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-101** | Interactive Input Interface | Allows users to submit custom text strings on-demand to test sentiment classification immediately. | High |
| **PRD-102** | Multi-Class Sentiment Output | System outputs clear sentiment labels (`Positive`, `Negative`, `Neutral`) alongside granular probability scores. | High |
| **PRD-103** | Immediate Notification | The flow automatically dispatches an email summary detailing the AI Builder sentiment verdict to the maker. | Medium |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements
* **FR-101:** The system shall execute within a Power Platform Solution named `AIBuilderHandsOnSandbox`.
* **FR-102:** The trigger shall be an Instant Cloud Flow (*Manually trigger a flow*) with a required text parameter `CustomerFeedbackText`.
* **FR-103:** The flow shall invoke the AI Builder action *Analyze sentiment of text with the prebuilt model*, passing `CustomerFeedbackText` and language `en`.
* **FR-104:** The flow shall inspect the output token `Sentiment` and dispatch an Outlook email with subject `[AI Evaluation] Feedback Sentiment Analysis`.

#### 6.2 Non-Functional Requirements
* **NFR-101 (Performance):** The sentiment prediction action must execute and return structured JSON in under 3.0 seconds.
* **NFR-102 (Reliability):** Transient HTTP 429 rate limit exceptions must be mitigated using an exponential back-off retry policy.
* **NFR-103 (Security):** Action inputs and outputs must be eligible for masking via flow run security settings.

---

### 7. Technical Specifications & Data Contracts

#### Input Data Contract (Trigger Payload)
```json
{
  "CustomerFeedbackText": "I am absolutely thrilled with the fast turnaround time of your support team! Excellent job."
}
```

#### Output Data Contract (AI Builder Sentiment Schema)
```json
{
  "sentiment": "positive",
  "confidenceScores": {
    "positive": 0.98,
    "neutral": 0.01,
    "negative": 0.01
  },
  "sentences": [
    {
      "text": "I am absolutely thrilled with the fast turnaround time of your support team!",
      "sentiment": "positive",
      "confidenceScores": { "positive": 0.99, "neutral": 0.01, "negative": 0.00 }
    },
    {
      "text": "Excellent job.",
      "sentiment": "positive",
      "confidenceScores": { "positive": 0.97, "neutral": 0.02, "negative": 0.01 }
    }
  ]
}
```