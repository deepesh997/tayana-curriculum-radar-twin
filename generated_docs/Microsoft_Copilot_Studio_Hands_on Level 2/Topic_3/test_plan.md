# Test Plan: Microsoft Copilot Studio Hands-On Course (Level 2)
## Topic 3: AI-Powered Customer Support Agent

---

### 1. Document Control
| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Topic 3 - AI-Powered Customer Support Agent |
| **Course** | Microsoft Copilot Studio Hands-on – Level 2 |
| **Version** | 2.0 |
| **Status** | Approved |

---

### 2. Test Cases & Verification Matrix

#### Test Case TC-03-01: Negative Sentiment Detection & Escalation
* **Objective:** Verify angry customer input triggers AI Builder negative sentiment and routes to Teams.
* **Steps:**
  1. Open Copilot Studio test canvas.
  2. Trigger: `I need customer support`.
  3. Enter message: `This is ridiculous! Your billing system double charged me and customer care is completely useless!`
* **Expected Result:**
  * Flow returns `SentimentResult = 'negative'`.
  * Bot displays empathetic escalation message.
  * Teams channel `#support-escalations` receives alert card.
  * Dataverse table logs row with `Escalated = Yes`.

#### Test Case TC-03-02: Neutral Sentiment Standard Path
* **Objective:** Verify standard inquiries do not trigger false escalations.
* **Steps:**
  1. Enter message: `Could you tell me how to update my mailing address?`
* **Expected Result:**
  * Flow returns `SentimentResult = 'neutral'`.
  * Bot proceeds to standard address update topic without alerting Teams.
  * Dataverse logs row with `Escalated = No`.
