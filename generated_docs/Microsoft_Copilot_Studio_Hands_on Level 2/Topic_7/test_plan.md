# Test Plan: Microsoft Copilot Studio Hands-On Course (Level 2)
## Topic 7: Multi-Channel Customer Engagement Copilot

---

### 1. Document Control
| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Topic 7 - Multi-Channel Customer Engagement Copilot |
| **Course** | Microsoft Copilot Studio Hands-on – Level 2 |
| **Version** | 2.0 |
| **Status** | Approved |

---

### 2. Test Cases & Verification Matrix

#### Test Case TC-07-01: Channel Detection - Teams Persona
* **Objective:** Verify bot identifies Teams channel and delivers internal employee greeting.
* **Steps:**
  1. Open the copilot deployed inside Microsoft Teams app.
  2. Send message: `Hello`.
* **Expected Result:**
  * Greeting displays: *"Welcome to your Contoso Teams Workplace Hub!"*.

#### Test Case TC-07-02: Channel Detection - Web Chat Persona
* **Objective:** Verify bot identifies Web Chat and delivers customer support persona.
* **Steps:**
  1. Open embedded Web Chat iframe in browser.
  2. Send message: `Hello`.
* **Expected Result:**
  * Greeting displays: *"Welcome to Contoso Online Support"*.

#### Test Case TC-07-03: Cross-Channel Session State Logging
* **Objective:** Verify interaction persists to Dataverse `Channel User Sessions`.
* **Expected Result:**
  * New row created in Dataverse logging `UserKey`, `ActiveChannel`, and current timestamp.
