# Test Plan: Microsoft Copilot Studio Hands-On Course
## Topic 3: Customer Support Conversation Bot

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Topic 3 - Customer Support Conversation Bot |
| **Course** | Microsoft Copilot Studio Hands-on – Level 1 |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | September 2026 |

---

### 2. Test Environment Requirements

Verify the following before testing:
* Custom entity `SupportCategoryEntity` is created and saved with `Billing`, `Technical Support`, and `Account Access`.
* Topic `Customer Support Intake` is active (**On**).
* System Entity `Email` is enabled in tenant language configurations.
* Test canvas is refreshed.

---

### 3. Test Cases & Verification Procedures

#### Test Case TC-03-01: Synonym Recognition & Category Extraction
* **Description:** Verify the bot maps user slang/synonyms to the official `SupportCategoryEntity` values.
* **Test Steps:**
  1. In the test pane, type: `I have a glitch on the website`.
  2. The bot asks for name and email. Provide: `Jordan Smith`, `jordan@contoso.com`.
  3. When asked for category, or if automatically evaluated, verify the bot routes to Technical Support.
* **Expected Result:** The word *"glitch"* correctly resolves to the `Technical Support` category, and the diagnostics message is displayed.

---

#### Test Case TC-03-02: Advanced Slot-Filling in a Single Prompt
* **Description:** Verify the bot extracts multiple parameters at once without redundant questions.
* **Test Steps:**
  1. In a clean session, type: `Hi, my name is Morgan Lee, my email is morgan@sample.org, and I want a refund on my bill.`
  2. Observe the authoring canvas trace.
* **Expected Result:**
  * The bot skips the Name, Email, and Category question nodes.
  * The bot directly displays the Billing Department message: *"To review recent statements or request a refund..."*
  * All three variables are populated in the variables inspector panel.

---

#### Test Case TC-03-03: System Entity Email Validation
* **Description:** Verify that invalid email formats are rejected by the system entity extractor.
* **Test Steps:**
  1. Start the support topic.
  2. Enter Name: `Taylor Reed`.
  3. When prompted for email, enter: `taylor.reed.at.gmail` (missing `@` and domain).
* **Expected Result:**
  * The bot detects invalid email syntax.
  * The bot re-prompts: *"I didn't get that. Please enter a valid email address (like name@example.com)."*
  * Execution does not proceed until a valid email (e.g., `taylor@gmail.com`) is provided.

---

#### Test Case TC-03-04: Global Variable Persistence Across Topics
* **Description:** Verify that `Global.CustomerEmail` remains accessible when redirecting to another topic.
* **Test Steps:**
  1. Complete the intake flow using email: `globaltest@enterprise.com`.
  2. When prompted, select: `Escalate to Agent`.
  3. Observe the summary message before transfer.
* **Expected Result:**
  * The ticket summary dynamically displays: `Email: globaltest@enterprise.com`.
  * When transferred to the System `Escalate` topic, the global variable value is preserved in memory.

---

#### Test Case TC-03-05: Full Escalation Handoff Verification
* **Description:** Verify that choosing human escalation transfers to the Escalate system topic.
* **Test Steps:**
  1. At the resolution check prompt, click `Escalate to Agent`.
* **Expected Result:**
  * The transfer message renders with customer name, email, and chosen category.
  * The session redirects to the built-in `Escalate` topic without errors.
