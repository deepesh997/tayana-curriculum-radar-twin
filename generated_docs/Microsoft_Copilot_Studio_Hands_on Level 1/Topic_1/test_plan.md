# Test Plan: Microsoft Copilot Studio Hands-On Course
## Topic 1: Build Your First Employee Helpdesk Copilot

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Topic 1 - Build Your First Employee Helpdesk Copilot |
| **Course** | Microsoft Copilot Studio Hands-on – Level 1 |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | September 2026 |

---

### 2. Test Environment Requirements

Prior to test execution, verify that:
* The agent `Employee Helpdesk Copilot` has been created in your designated environment.
* Topics `HR Policies & Leave` and `IT Support & Password Reset` have status **On**.
* The **Greeting** and **Fallback** system topics are properly configured and saved.
* The latest snapshot has been successfully published to the **Demo Website** channel.

---

### 3. Test Cases & Verification Procedures

#### Test Case TC-01-01: Greeting & Welcome Menu Verification
* **Description:** Verify the agent welcomes the user and presents starter category options upon conversation initiation.
* **Preconditions:** Test canvas session is refreshed (click reset button in test pane).
* **Test Steps:**
  1. Open the Test pane in Copilot Studio.
  2. Send the message: `Hi` or `Good morning`.
* **Expected Result:**
  * The copilot responds with the customized greeting text:
    *"👋 Hello! Welcome to the Contoso Employee Helpdesk Copilot..."*
  * Three interactive multiple-choice buttons appear: `HR Policies & Leave`, `Office Hours & Facilities`, and `IT Support & Password Reset`.

---

#### Test Case TC-01-02: HR Policy Trigger & Multi-Branching Verification
* **Description:** Verify that HR inquiries trigger the correct topic and route according to user selection.
* **Test Steps:**
  1. In the chat, type: `Can you explain the annual vacation policy?`
  2. Verify that the agent triggers `HR Policies & Leave`.
  3. Select option: `Annual Leave Policy`.
  4. Verify the response states: *"Full-time employees accrue 20 days of Paid Time Off (PTO)..."*
  5. Check that the conversation presents the satisfaction survey (*"Did that answer your question?"*).
* **Expected Result:** The agent routes through the correct condition node and presents the exact PTO terms.

---

#### Test Case TC-01-03: IT Support & Password Reset Guidance
* **Description:** Verify IT password reset queries provide self-service URLs and ticket submission routes.
* **Test Steps:**
  1. Type: `I am locked out of my laptop and cannot sign in`.
  2. Verify the copilot displays the self-service reset portal link: `https://passwordreset.contoso.com`.
  3. Under the follow-up prompt, click: `Open Support Ticket`.
* **Expected Result:**
  * The agent provides the ticket logging URL (`https://helpdesk.contoso.com`) and the emergency hotline (ext. 4357).
  * The topic concludes cleanly without errors or hanging prompts.

---

#### Test Case TC-01-04: System Fallback & Edge-Case Evaluation
* **Description:** Verify that out-of-scope inquiries trigger the Fallback topic rather than giving incorrect answers.
* **Test Steps:**
  1. Type: `What is the chemical composition of lunar regolith?`
  2. Observe the agent response.
* **Expected Result:**
  * The NLU classifier registers a low confidence score across all custom topics.
  * The **Fallback** topic executes, providing an apology and the general contact email `support@contoso.com`.

---

#### Test Case TC-01-05: Demo Website Channel Validation
* **Description:** Verify the published agent functions in an external standalone browser environment.
* **Test Steps:**
  1. Copy the Demo website URL from the **Channels** tab.
  2. Open an Incognito/Private window in Edge or Chrome and paste the URL.
  3. Type: `What are your operating hours?`
* **Expected Result:**
  * The web interface renders correctly with the custom header and avatar.
  * The copilot responds immediately with corporate hours (*8:30 AM to 5:30 PM*).
