# Test Plan: Microsoft Copilot Studio Hands-On Course
## Topic 8: Employee Onboarding & Task Assistant

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Topic 8 - Employee Onboarding & Task Assistant |
| **Course** | Microsoft Copilot Studio Hands-on – Level 1 |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | September 2026 |

---

### 2. Test Environment Requirements

Verify prior to testing:
* Power Automate flow `Provision_Onboarding_Tasks_Flow` is turned **On**.
* Topics `New Hire Onboarding`, `Onboarding_Engineering_Track`, and `Onboarding_General_Track` are saved and active.
* Test mailbox ready to receive onboarding emails.

---

### 3. Test Cases & Verification Procedures

#### Test Case TC-08-01: Global Variable Ingestion in Sub-Topic
* **Description:** Verify that variables declared as Global in the parent topic are accessible in the redirected sub-topic.
* **Test Steps:**
  1. In the test pane, type: `I want to start my onboarding`.
  2. Enter Name: `Marcus Vance`.
  3. Enter Email: `marcus.vance@contoso.com`.
  4. Select Department: `Engineering`.
* **Expected Result:**
  * When execution transfers to `Onboarding_Engineering_Track`, the flow executes with `NewHireName = Marcus Vance` and `NewHireEmail = marcus.vance@contoso.com`.
  * No empty or undefined parameter errors occur.

---

#### Test Case TC-08-02: Engineering Track Redirection
* **Description:** Verify that selecting Engineering redirects to the engineering setup track.
* **Test Steps:**
  1. Select `Engineering`.
  2. Observe the authoring canvas and chat pane.
* **Expected Result:**
  * The copilot displays the GitHub and dev machine setup text.
  * The canvas tracer highlights the `Onboarding_Engineering_Track` flow.

---

#### Test Case TC-08-03: General Corporate Track Redirection
* **Description:** Verify that selecting non-engineering departments routes to the general track.
* **Test Steps:**
  1. Reset session -> enter name and email.
  2. Select Department: `General Operations`.
* **Expected Result:**
  * The copilot routes to `Onboarding_General_Track`.
  * The message about Badges, Floor 1 Reception, and Benefits enrollment is displayed.

---

#### Test Case TC-08-04: Task Provisioning & Buddy Assignment
* **Description:** Verify flow output parameters are correctly returned and formatted in the chat.
* **Test Steps:**
  1. Inspect the summary card after running the Engineering track.
* **Expected Result:**
  * Text confirms: *"4 milestone tasks have been assigned to your profile."*
  * Buddy name displays: *"Sarah Chen (sarah.chen@contoso.com)"*.

---

#### Test Case TC-08-05: Checklist Email Delivery
* **Description:** Verify the new hire receives the structured HTML onboarding email.
* **Test Steps:**
  1. Check the target email inbox used during testing.
* **Expected Result:**
  * An email arrives with subject: `Welcome to Contoso! Your Engineering Onboarding Tasks`.
  * The email body lists the 4 structured milestones.
