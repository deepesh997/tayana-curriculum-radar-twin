# Test Plan: Microsoft Copilot Studio Hands-On Course
## Topic 6: Meeting Scheduler Copilot with Outlook 365

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Topic 6 - Meeting Scheduler Copilot with Outlook 365 |
| **Course** | Microsoft Copilot Studio Hands-on – Level 1 |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | September 2026 |

---

### 2. Test Environment Requirements

Verify prior to testing:
* Power Automate flow `Schedule_Outlook_Meeting_Flow` is turned **On**.
* Exchange Online mailbox connection is authenticated with active calendar access.
* Copilot Studio topic `Schedule Calendar Meeting` is enabled.
* Test canvas is refreshed.

---

### 3. Test Cases & Verification Procedures

#### Test Case TC-06-01: Multi-Entity Extraction Sequence
* **Description:** Verify the copilot correctly extracts Email, Date/Time, and Duration in sequence.
* **Test Steps:**
  1. In the test pane, type: `Book a meeting`.
  2. Subject: `Project Status Review`
  3. Attendee: `colleague@contoso.com`
  4. Start Time: `Friday at 10:00 AM`
  5. Duration: `45`
* **Expected Result:**
  * All 4 entities are parsed and stored without type mismatch errors.
  * Flow initiates successfully.

---

#### Test Case TC-06-02: End Time Duration Calculation Accuracy
* **Description:** Verify the flow expression adds the duration minutes correctly to the start timestamp.
* **Test Steps:**
  1. Schedule a meeting starting at `2026-11-20T14:00:00Z` with duration `45`.
  2. Inspect the execution logs of `Schedule_Outlook_Meeting_Flow` in Power Automate.
* **Expected Result:**
  * In the `Create event (V4)` action input, `End time` evaluates precisely to `2026-11-20T14:45:00Z`.

---

#### Test Case TC-06-03: Microsoft Teams Meeting Generation
* **Description:** Verify the calendar invite provisions a functional Microsoft Teams meeting link.
* **Test Steps:**
  1. Open the created calendar appointment in Outlook.
  2. Check the location/body properties.
* **Expected Result:**
  * The appointment includes the standard *"Join Microsoft Teams Meeting"* header and clickable meeting URL.

---

#### Test Case TC-06-04: Markdown WebLink Rendering
* **Description:** Verify the returned `EventWebLink` renders as a clickable Markdown link in the chat canvas.
* **Test Steps:**
  1. Examine the final confirmation message in the copilot test pane.
* **Expected Result:**
  * The text displays: `👉 [Click here to view this event in Outlook](https://outlook.office.com/...)`
  * Clicking the link opens Outlook on the web directly to the appointment.

---

#### Test Case TC-06-05: Single-Turn Booking Prompt
* **Description:** Verify the NLU engine can extract multiple booking entities from a single natural sentence.
* **Test Steps:**
  1. In a clean session, type: `Schedule a 30 minute call with alex@contoso.com next Monday at 11 AM regarding Q4 Budget`
* **Expected Result:**
  * Copilot extracts: Subject = `Q4 Budget`, Attendee = `alex@contoso.com`, Start = `next Monday at 11 AM`, Duration = `30`.
  * The copilot proceeds directly to booking without asking individual questions.
