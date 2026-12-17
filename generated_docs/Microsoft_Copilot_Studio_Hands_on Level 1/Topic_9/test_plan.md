# Test Plan: Microsoft Copilot Studio Hands-On Course
## Topic 9: Sales Inquiry & Lead Qualification Copilot

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Topic 9 - Sales Inquiry & Lead Qualification Copilot |
| **Course** | Microsoft Copilot Studio Hands-on – Level 1 |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | September 2026 |

---

### 2. Test Environment Requirements

Verify prior to testing:
* Microsoft Dataverse table `Sales Lead Records` is created and active.
* Power Automate flow `Capture_Dataverse_Lead_Flow` is turned **On**.
* Dataverse connection reference is authenticated with row creation privileges.
* Copilot Studio topic `Sales Inquiry & Lead Capture` is saved and enabled.

---

### 3. Test Cases & Verification Procedures

#### Test Case TC-09-01: BANT Attribute Collection & Extraction
* **Description:** Verify all qualification parameters are captured and assigned to their respective variables.
* **Test Steps:**
  1. Open Test canvas.
  2. Type: `I would like to request enterprise software pricing`.
  3. Enter Name: `Carlos Mendez`.
  4. Enter Email: `carlos@mendezglobal.com`.
  5. Enter Company: `Mendez Global Logistics`.
  6. Select Budget: `$10,000 to $50,000`.
  7. Select Timeline: `1 to 3 months`.
* **Expected Result:**
  * All 5 variables populate in the test inspector without data corruption or blank values.

---

#### Test Case TC-09-02: Algorithmic Lead Scoring Evaluation (HOT Path)
* **Description:** Verify that a prospect with budget >$50k and immediate deployment timeline is assigned `HOT` priority.
* **Test Steps:**
  1. Execute topic with Budget = `Over $50,000` and Timeline = `Immediately (< 1 month)`.
* **Expected Result:**
  * Condition evaluates to True.
  * Variable `varRating` is set to `HOT`.
  * The copilot presents the priority message indicating 2-hour executive follow-up.

---

#### Test Case TC-09-03: Microsoft Dataverse Row Creation Audit
* **Description:** Verify that the cloud flow writes a new row directly into the Dataverse `Sales Lead Records` table.
* **Test Steps:**
  1. Complete Test Case TC-09-02.
  2. Open Power Apps (`make.powerapps.com`) -> **Tables** -> `Sales Lead Records` -> **Data** view.
  3. Locate the newest record.
* **Expected Result:**
  * A new row exists with:
    * `Prospect Name` = Carlos Mendez
    * `Work Email` = carlos@mendezglobal.com
    * `Company Name` = Mendez Global Logistics
    * `Lead Classification` = HOT

---

#### Test Case TC-09-04: High-Priority Sales Alert Email Dispatch
* **Description:** Verify an email alert is sent to the sales team inbox with all prospect details.
* **Test Steps:**
  1. Open the target sales inbox configured in the flow.
* **Expected Result:**
  * An email is received with subject: `🚨 NEW [HOT] INBOUND LEAD: Mendez Global Logistics`.
  * Email body contains the full table of captured attributes.

---

#### Test Case TC-09-05: Standard Lead Routing (Non-Hot)
* **Description:** Verify prospects with lower budget tiers receive standard follow-up messaging.
* **Test Steps:**
  1. Trigger topic with Budget = `Under $10,000` and Timeline = `6+ months`.
* **Expected Result:**
  * Rating is set to `STANDARD`.
  * Dataverse record is created with `Lead Classification` = `STANDARD`.
  * The copilot presents standard sales review acknowledgment.
