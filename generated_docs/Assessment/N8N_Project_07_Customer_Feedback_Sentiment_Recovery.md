# n8n Automation Engineering — Assessment Project 7
## Customer Feedback Sentiment Analysis & Service Recovery Workflow

## 💡 Project Understanding: What Needs to be Built Using the System

### 1. The Business Problem & Automation Goal
Customer retention and brand reputation heavily depend on how fast a company responds to user feedback. When satisfied customers provide 5-star ratings, marketing teams miss major opportunities if they fail to immediately prompt them for public reviews, testimonials, or referrals. Even more critically, when an unhappy customer submits a 1-star or 2-star review citing poor service or delivery delays, every hour of delay increases the risk of public social media backlash and customer churn.

The goal of this project is to build an automated, real-time **Customer Feedback Triage and Service Recovery Pipeline** in n8n. The system ingests survey submissions via webhooks, evaluates numerical sentiment ratings (1 to 5 stars), categorizes feedback into `PROMOTER` (4–5), `NEUTRAL` (3), or `DETRACTOR` (1–2), logs every submission into a Google Sheets feedback repository, and executes tailored engagement paths: promoters receive a thank-you note with an invitation to leave a public Google review, while detractors immediately receive an executive apology email and trigger an urgent service recovery ticket to the Customer Success team.

### 2. System Components & Architecture
* **Intake Layer (Webhook Node):** Ingests incoming customer survey responses (`customer_name`, `email`, `rating`, `feedback_text`) via HTTP `POST`.
* **Scoring & Sentiment Classification (Edit Fields Node):**
  * Parses numerical rating (1 to 5).
  * Assigns sentiment label: `PROMOTER` ($\ge 4$), `NEUTRAL` ($= 3$), or `DETRACTOR` ($\le 2$).
  * Generates an audit ID: `FBK-YYYYMMDD-XXXX`.
* **Central Persistence (Google Sheets Node):** Records every feedback entry in `Customer_Feedback_Repository` with timestamp, sentiment tag, and follow-up status.
* **Sentiment Routing Logic (IF Nodes):**
  * **Primary IF Node:** Checks if `Rating >= 4`.
    * **True (Promoter):** Routes to Promoter Engagement.
    * **False:** Evaluates secondary condition `Rating <= 2`.
      * **True (Detractor):** Routes to Urgent Recovery.
      * **False (Neutral):** Routes to General Thank You.
* **Promoter Engagement (Gmail Node):** Sends a warm email thanking the customer and providing a clickable link to leave a public review.
* **Service Recovery & Internal Alert (Gmail Nodes):**
  * **To Customer:** Apologetic email assuring them their issue has been escalated to management.
  * **To Support Manager:** Urgent alert with full customer comments, rating, and email for rapid intervention.

### 3. Architecture & Data Flow Diagram
```
[ Customer Survey Form ]
         │ (HTTP POST Submission JSON)
         ▼
[ Webhook Node: /v1/customer-feedback ]
         │
         ▼
[ Edit Fields: Sentiment Scoring ] ──> Generate Feedback_ID, Tag (PROMOTER/NEUTRAL/DETRACTOR)
         │
         ▼
[ Google Sheets: Append Row ] ──> Insert row in Customer_Feedback_Repository
         │
         ▼
[ IF Node 1: Rating >= 4? ]
   ├── TRUE (Promoter) ──> [ Gmail: Thank You & Google Review / Referral Request ]
   └── FALSE
         │
         ▼
[ IF Node 2: Rating <= 2? ]
   ├── TRUE (Detractor)──┬─> [ Gmail: Customer Apology & Escalation Notice ]
   │                     └─> [ Gmail: Urgent Alert to Customer Support Lead ]
   └── FALSE (Neutral) ───> [ Gmail: Standard Feedback Acknowledgment ]
         │
         ▼
[ Respond to Webhook Node ] ──> HTTP 200 {"status": "recorded", "feedback_id": "FBK-..."}
```

---

## Assessment Governance & Execution Charter

### 📌 Key Assessment Parameters

| Parameter | Specification |
| :--- | :--- |
| **Project Code** | **N8N-PRJ-07** |
| **Allocated Timeframe** | **1.5 Hours** (Time-boxed practical assessment) |
| **Lead Assessor & Reviewer** | **Deepesh Jain** (Course Lead / Lead Evaluator) |
| **Passing Score Threshold** | Minimum **70 / 100 points** (100% compliance on Zero-Tolerance Gates) |
| **Submission Format** | Exported workflow `.json`, Google Sheets link, test execution matrix, and walkthrough video |

### 1. What Gets Assessed
* Webhook intake configuration and response delivery.
* Numerical comparison logic and sentiment categorization using nested IF nodes.
* Accurate Google Sheets column mapping and status logging.
* Conditional multi-branch email notifications via Gmail.
* Tone and dynamic personalization in customer communications.

### 📦 Mandatory Submission Package Specifications
1. **n8n Workflow JSON File (`.json`):** Exported workflow file with well-organized node layout and descriptive node labels.
2. **Supporting Documentation & Test Execution Matrix:** Google Sheet with recorded feedback entries across 5-star, 3-star, and 1-star submissions.
3. **Recorded Walkthrough Video (5–7 minutes):** Screen recording showing:
   * Submission of a 5-star review triggering promoter flow.
   * Submission of a 1-star review triggering detractor escalation and internal alert.
   * Verification of live rows in Google Sheets.

### 2. Official 100-Point Scoring Rubric

| Evaluation Dimension | Points | Scoring Criteria |
| :--- | :---: | :--- |
| **Functional Delivery** | **35** | Ingests feedback, scores sentiment, writes to Google Sheets, and sends appropriate emails across all rating categories. |
| **Conditional Logic & Routing** | **20** | IF nodes correctly separate Promoters, Neutrals, and Detractors without overlapping branches or misclassified ratings. |
| **Data Mapping & Expressions** | **15** | Accurate Feedback ID generation, rating normalization, and date formatting expressions. |
| **Google Sheets & Gmail Integration** | **15** | Spreadsheet columns correctly match schema; Gmail templates are tailored appropriately for each sentiment. |
| **Testing Evidence & Traceability** | **10** | Documented test execution runs (TC-001 to TC-003) with verifiable n8n execution IDs. |
| **Code Hygiene & Oral Defense** | **5** | Clean visual arrangement, sticky notes, and thorough oral explanation during evaluator review. |
| **Total** | **100** | **Passing Score: 70.0 / 100.0** |

### 🛑 Zero-Tolerance Quality Gates (Immediate Auto-Fail)
* **Gate 1: Missed Detractor Escalation:** Failing to trigger the internal support escalation alert when a 1-star or 2-star review is submitted.
* **Gate 2: Inverted Tone Communication:** Sending a 5-star review request to a 1-star detractor due to inverted condition logic.
* **Gate 3: Exposed Internal Credentials:** Hardcoding raw Google OAuth credentials or personal email passwords.

---

## Project Requirements Specification

### 1. Document Control
| Field | Value |
| :--- | :--- |
| Document Title | Requirement Document: Customer Feedback Sentiment Analysis & Service Recovery Workflow |
| Course | n8n Hands-On Automation Course (Topics 1–15) |
| Author / Reviewer | **Deepesh Jain** (Course Lead / Lead Evaluator) |
| Timeframe | **1.5 Hours** |
| Status | Approved for Learner Assessment |

### 2. Business Requirements Document (BRD)
* **BRD-001 (Immediate Feedback Capture):** System must capture feedback submissions immediately upon form submission.
* **BRD-002 (Sentiment Triage):** Ratings must be triaged into Promoter ($\ge 4$), Neutral ($= 3$), and Detractor ($\le 2$).
* **BRD-003 (Reputation Management):** Promoters must be invited to write public reviews; detractors must receive immediate service recovery.
* **BRD-004 (Central Repository):** All feedback must be archived in Google Sheets for ongoing CSAT/NPS analytics.

### 3. Product Requirements Document (PRD)
* **PRD-001:** Webhook node listening on `/v1/customer-feedback` for `POST` requests.
* **PRD-002:** Edit Fields node generating `FBK-YYYYMMDD-XXXX` IDs.
* **PRD-003:** Google Sheets node appending row to `Customer_Feedback_Repository`.
* **PRD-004:** Nested IF nodes evaluating sentiment.
* **PRD-005:** Gmail nodes dispatching targeted communications.

### 4. Software Requirements Specification (SRS)

#### 4.1 Functional Requirements
* **FR-001 (Intake Webhook):** Accepts `customer_name`, `email`, `rating` (integer 1-5), and `feedback_text`.
* **FR-002 (ID & Sentiment Scoring):**
  * `feedback_id`: `='FBK-' + $now.toFormat('yyyyMMdd') + '-' + Math.floor(1000 + Math.random() * 9000)`
  * `sentiment`: `={{ Number($json.rating) >= 4 ? 'PROMOTER' : (Number($json.rating) <= 2 ? 'DETRACTOR' : 'NEUTRAL') }}`
* **FR-003 (Google Sheets Write):** Append row to `Customer_Feedback_Repository`.
* **FR-004 (Promoter Flow):** If `rating >= 4`, send Gmail thank-you email with link to Google Reviews.
* **FR-005 (Detractor Flow):** If `rating <= 2`, send customer apology email and internal urgent alert to `support-manager@company.com`.
* **FR-006 (Neutral Flow):** If `rating == 3`, send standard thank-you email.
* **FR-007 (Webhook Response):** Return HTTP 200 with JSON payload `{"status": "recorded", "feedback_id": "FBK-..."}`.

#### 4.2 Non-Functional Requirements
* **NFR-001 (Execution Speed):** Total pipeline execution must complete within 2,500 ms.
* **NFR-002 (Input Validation):** Ratings outside 1–5 must be clamped or flagged as invalid.

---

## Technical Specifications & Integration Details

### 1. Google Sheets Data Schema (`Customer_Feedback_Repository`)
| Column Name | Data Type | Required | Sample Value | Description |
| :--- | :--- | :---: | :--- | :--- |
| `Feedback_ID` | String | Yes | `FBK-20261016-9012` | Autogenerated unique ID |
| `Submitted_At` | DateTime | Yes | `2026-10-16 15:10:00` | Ingestion timestamp |
| `Customer_Name`| String | Yes | `Emily Watson` | Reviewer name |
| `Customer_Email`| String | Yes | `emily.watson@gmail.com`| Contact email |
| `Rating` | Number | Yes | `1` | Numerical score (1–5) |
| `Feedback_Text`| String | Yes | `Delivery was 3 days late with zero tracking.`| Full review comment |
| `Sentiment_Type`| String | Yes | `DETRACTOR` | `PROMOTER` / `NEUTRAL` / `DETRACTOR` |
| `Follow_Up_Status`| String| Yes | `Escalated` | Lifecycle state |

### 2. Sample Inbound Webhook Payload
```json
{
  "customer_name": "Emily Watson",
  "email": "emily.watson@gmail.com",
  "rating": 1,
  "feedback_text": "Delivery was 3 days late with zero tracking updates. Package arrived damaged."
}
```

### 3. Node Expression Formulas
* **Sentiment Determination:**
  ```javascript
  ={{ Number($json.rating) >= 4 ? 'PROMOTER' : (Number($json.rating) <= 2 ? 'DETRACTOR' : 'NEUTRAL') }}
  ```
* **Follow-Up Status Expression:**
  ```javascript
  ={{ Number($json.rating) <= 2 ? 'Escalated' : 'Completed' }}
  ```

---

## Test Execution Matrix

| Test ID | Test Scenario | Input Data | Expected Outcome | Execution Evidence Required |
| :--- | :--- | :--- | :--- | :--- |
| **TC-001** | **5-Star Promoter Review** | Rating: `5`, positive text | Row recorded as `PROMOTER`; user receives review link; internal alert skipped. | Screenshot of Google Sheet row + 1 customer Gmail message |
| **TC-002** | **1-Star Detractor Review** | Rating: `1`, complaint text | Row recorded as `DETRACTOR`; user receives apology; manager receives urgent escalation. | Screenshot of Google Sheet row + 2 Gmail messages |
| **TC-003** | **3-Star Neutral Review** | Rating: `3`, neutral text | Row recorded as `NEUTRAL`; user receives standard thank-you; no escalation sent. | Screenshot of Google Sheet row + 1 customer Gmail message |

---

## 📌 Candidate Pre-Submission Checklist
- [ ] Workflow is exported as `N8N_PRJ_07_Feedback_Sentiment.json`.
- [ ] Webhook node returns HTTP 200 response upon submission.
- [ ] Both Promoter and Detractor branches have been tested with live email verification.
- [ ] Google Sheet schema matches table columns exactly.
- [ ] 5-minute video walkthrough demonstrates submission and dual email delivery.
