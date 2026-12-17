# Requirement Document: Microsoft Copilot Studio Hands-On Course (Level 2)
## Topic 4: Intelligent Sales Assistant Copilot

---

### 1. Document Control
| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 4 - Intelligent Sales Assistant Copilot |
| **Course** | Microsoft Copilot Studio Hands-on – Level 2 |
| **Target Role** | Business Automation Engineer / AI Solution Architect / Functional Consultant |
| **Version** | 2.0 |
| **Status** | Approved |
| **Last Updated** | September 2026 |

---

### 2. Objectives & Scope

#### 2.1 Module Objective
The objective of this module is to engineer an **Intelligent Sales Assistant Copilot** that automates inbound BANT lead qualification, performs real-time product pricing queries against **Microsoft Dataverse / Dynamics 365**, computes tiered volume discounts algorithmically, automatically provisions customer meetings via **Office 365 Outlook (Create Event V4)** with Microsoft Teams links, and generates dynamic PDF sales proposals via **Power Automate**.

#### 2.2 Project Scope
* **In Scope:**
  * Automated BANT (Budget, Authority, Need, Timeline) conversational qualification.
  * Calculating algorithmic lead scoring (Tier 1 Hot vs Tier 2 Warm vs Unqualified).
  * Relational product pricing lookups against `sample_product_pricing.csv` loaded in Dataverse.
  * Tiered volume discount calculation using Power Automate mathematical expressions.
  * Auto-scheduling sales demonstration meetings in Outlook with dynamic Teams meeting coordinates.
  * Generating formatted HTML/PDF proposal quotations and emailing them to the prospective client.
* **Out of Scope:**
  * Direct payment gateway processing (Stripe / PayPal API).
  * Legal master services agreement (MSA) redlining.

---

### 3. Business Requirements Document (BRD)

| ID | Business Requirement | Business Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-401** | **Immediate Inbound Lead Qualification** | Leads contacted within 5 minutes are 9x more likely to convert. Automating initial BANT qualification ensures zero response lag for enterprise buyers. | Critical |
| **BRD-402** | **Accurate Tiered Pricing Calculations** | Manual sales quote calculations often result in erroneous discounts. Enforcing automated pricing rules guarantees margin protection. | High |
| **BRD-403** | **Frictionless Demo Scheduling** | Back-and-forth emails to schedule sales calls result in 30% drop-off. Direct calendar integration books calls immediately during conversational momentum. | High |

---

### 4. Product Requirements Document (PRD)

| ID | Feature Name | Product Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-401** | **Conversational BANT Engine** | Copilot gathers budget range, decision-maker status, use case urgency, and deployment timeline. | High |
| **PRD-402** | **Dynamic Discount Matrix** | Pricing engine evaluates order quantity against Tier 1 and Tier 2 volume discount thresholds. | High |
| **PRD-403** | **Outlook Calendar Provisioner** | Flow schedules meeting with available sales reps and injects Microsoft Teams video coordinates. | High |
| **PRD-404** | **Instant Quotation Delivery** | Flow generates an itemized quotation receipt and delivers it via email within 30 seconds. | High |

---

### 5. Software Requirements Specification (SRS)

#### 5.1 Functional Requirements
* **FR-401:** Copilot evaluates BANT inputs:
  * Budget > $10,000 -> 30 pts
  * Authority = 'Decision Maker' -> 30 pts
  * Timeline < 30 days -> 25 pts
  * Need = 'Mission Critical' -> 15 pts
  * Score >= 75: Flagged as `HOT LEAD`.
* **FR-402:** Flow queries Dataverse `Products` table using OData filter: `contoso_sku eq '{SKU}'`.
* **FR-403:** Pricing formula applies discount:
  ```text
  If Quantity >= Tier2Threshold -> BasePrice * (1 - Tier2DiscountPct)
  Else if Quantity >= Tier1Threshold -> BasePrice * (1 - Tier1DiscountPct)
  Else -> BasePrice
  ```
* **FR-404:** Flow calls Office 365 Outlook connector action `Create event (V4)` with `isOnlineMeeting = true`.
