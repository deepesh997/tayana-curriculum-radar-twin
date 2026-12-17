# Test Plan: Microsoft Copilot Studio Hands-On Course
## Topic 4: IT Service Desk Copilot with Power Automate

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Topic 4 - IT Service Desk Copilot with Power Automate |
| **Course** | Microsoft Copilot Studio Hands-on – Level 1 |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | September 2026 |

---

### 2. Test Environment Requirements

Verify prior to testing:
* Power Automate cloud flow `Create_IT_Support_Ticket_Flow` is turned **On** inside the solution.
* Copilot Studio topic `Log IT Incident` has the action node correctly mapped to the flow.
* Outlook 365 connection is authorized and healthy.
* Target mailbox is open to verify email receipt.

---

### 3. Test Cases & Verification Procedures

#### Test Case TC-04-01: Flow Invocation & Parameter Mapping
* **Description:** Verify the copilot collects user variables and transmits them into the Power Automate flow trigger.
* **Test Steps:**
  1. Open the Test pane in Copilot Studio.
  2. Type: `Log an IT support ticket`.
  3. Enter:
     * Subject: `Laptop battery swelling`
     * Urgency: `High`
     * Email: `testuser@contoso.com`
  4. Open Power Automate -> find `Create_IT_Support_Ticket_Flow` -> click **Run history**.
* **Expected Result:**
  * A new run is logged with status `Succeeded`.
  * The trigger inputs match the values typed into the copilot test pane.

---

#### Test Case TC-04-02: Ticket ID & Dynamic SLA Calculation
* **Description:** Verify the flow initializes the Ticket ID and calculates the correct SLA based on urgency level.
* **Test Steps:**
  1. Inspect the flow run execution outputs for a `High` urgency request.
  2. Verify that `AssignedTicketID` matches regex `^INC-\d{6}-\d{6}$`.
  3. Verify that `ResolutionTargetHours` evaluates to `4 Hours`.
  4. Repeat with a `Low` urgency ticket and verify SLA evaluates to `48 Hours`.
* **Expected Result:** Dynamic conditional expression calculates correct resolution target.

---

#### Test Case TC-04-03: Email Notification Delivery
* **Description:** Verify the Outlook connector dispatches the confirmation email with populated parameters.
* **Test Steps:**
  1. Execute a test with your real email address.
  2. Check your Outlook Inbox (or Junk folder).
* **Expected Result:**
  * An email arrives with subject: `IT Incident Confirmation: INC-...`.
  * The email body contains the HTML table detailing Subject, Urgency, Ticket ID, and SLA.

---

#### Test Case TC-04-04: Chat Canvas Output Rendering
* **Description:** Verify the copilot canvas ingests returned flow outputs and renders them to the user.
* **Test Steps:**
  1. Review the message node rendered in the test pane following flow execution.
* **Expected Result:**
  * The message node displays:
    *"🎉 Ticket Successfully Logged! • Ticket ID: INC-... • Resolution SLA: 4 Hours..."*
  * No unresolved variable tokens (e.g. `{varTicketOutput}`) appear as raw text.

---

#### Test Case TC-04-05: Connection Failure Resilience
* **Description:** Verify the system handles disconnected flow dependencies cleanly.
* **Test Steps:**
  1. Temporarily turn off the cloud flow in Power Automate.
  2. Trigger the topic in the copilot test pane.
* **Expected Result:**
  * The copilot does not crash.
  * The copilot reports: *"System error: The workflow could not be reached. Please contact IT directly."*
  * Turning the flow back **On** restores normal operation immediately.
