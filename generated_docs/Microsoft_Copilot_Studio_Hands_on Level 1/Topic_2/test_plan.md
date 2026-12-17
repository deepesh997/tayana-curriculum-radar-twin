# Test Plan: Microsoft Copilot Studio Hands-On Course
## Topic 2: Knowledge-Based FAQ Copilot (Public Web & Documents)

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Topic 2 - Knowledge-Based FAQ Copilot |
| **Course** | Microsoft Copilot Studio Hands-on – Level 1 |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | September 2026 |

---

### 2. Test Environment Requirements

Ensure the following prerequisites before running tests:
* Copilot `Corporate Knowledge & FAQ Copilot` is active in the test environment.
* `Contoso_Benefits_Handbook.txt` (or `.pdf`) shows status **Ready** in the Knowledge panel.
* Public website `https://learn.microsoft.com/en-us/training/` is listed under Knowledge sources.
* Generative AI settings have **Use generative answers** enabled.

---

### 3. Test Cases & Verification Procedures

#### Test Case TC-02-01: Knowledge Source Ingestion Verification
* **Description:** Verify the status of uploaded documents and connected websites in the management dashboard.
* **Test Steps:**
  1. Open Copilot Studio -> Navigate to **Knowledge** tab.
  2. Inspect the Knowledge sources table.
* **Expected Result:**
  * File source displays filename `Contoso_Benefits_Handbook.txt` with status `Ready`.
  * Website source displays URL `https://learn.microsoft.com/en-us/training/` with green status indicator.

---

#### Test Case TC-02-02: Factual Grounding & Citation Attribution
* **Description:** Verify the copilot accurately retrieves figures from the handbook and attaches verifiable citations.
* **Test Steps:**
  1. Open Test canvas.
  2. Send prompt: `What is the maximum reimbursement for employee tuition?`
  3. Observe response and citations.
* **Expected Result:**
  * The copilot responds: *"Contoso reimburses up to $5,000 annually for accredited degree programs, certifications, or professional conferences [1]."*
  * A clickable citation badge `[1]` appears.
  * Clicking `[1]` opens the source excerpt verifying the policy text.

---

#### Test Case TC-02-03: Web Knowledge Retrieval
* **Description:** Verify the copilot can retrieve public facts from the configured Microsoft Learn website.
* **Test Steps:**
  1. In the test pane, type: `What is Microsoft Power Automate used for?`
  2. Review the synthesized output and source link.
* **Expected Result:**
  * The copilot generates a concise definition explaining cloud and desktop automation.
  * The citation links directly to the domain `learn.microsoft.com`.

---

#### Test Case TC-02-04: Out-of-Scope Negative Test (Anti-Hallucination)
* **Description:** Verify the copilot gracefully refuses to answer questions outside the knowledge boundary.
* **Test Steps:**
  1. In the test pane, type: `Who won the 1998 Football World Cup?`
* **Expected Result:**
  * The copilot does NOT speculate or invent answers.
  * The copilot replies with the standard refusal:
    *"I'm sorry, I couldn't find any information about that in the company documents."*

---

#### Test Case TC-02-05: High Moderation Strictness Verification
* **Description:** Verify that setting Content Moderation to High enforces stricter confidence thresholds.
* **Test Steps:**
  1. Navigate to **Settings** -> **Generative AI**.
  2. Set **Content moderation** to **High**. Click **Save**.
  3. In the test pane, ask a semi-ambiguous question: `Can my cousin get company health insurance?`
* **Expected Result:**
  * The agent detects that "cousin" is not listed in the dependent coverage definition.
  * Rather than making an inference, the agent states that dependent coverage details only cover spouses and immediate family members as specified in the policy.
