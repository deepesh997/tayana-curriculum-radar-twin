# Test Plan: Microsoft Copilot Studio Hands-On Course (Level 2)
## Topic 1: Enterprise IT Service Management Copilot

---

### 1. Document Control
| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Topic 1 - Enterprise IT Service Management Copilot |
| **Course** | Microsoft Copilot Studio Hands-on – Level 2 |
| **Version** | 2.0 |
| **Status** | Approved |

---

### 2. Test Environment Requirements
* Access to Copilot Studio test canvas.
* `ITSM_Orchestrator_Flow` enabled in `Copilot_Studio_HandsOn_L2`.
* Microsoft Lists `IT_Service_Tickets` accessible.

---

### 3. Test Cases & Verification Matrix

#### Test Case TC-01-01: End-to-End Incident Intake via Adaptive Card
* **Objective:** Verify that submitting the Adaptive Card triggers the flow and returns a generated ticket ID.
* **Steps:**
  1. In Copilot test canvas, trigger: `Report an incident`.
  2. Select `Submit New Request`.
  3. In the Adaptive Card, choose `Incident`, enter summary `VPN tunnel failing`, urgency `High`.
  4. Click `Dispatch Ticket to IT Queue`.
* **Expected Result:**
  * Copilot displays confirmation with format `INC-yyyyMMdd-...`.
  * SLA target reflects current time + 4 hours.
  * Record appears in `IT_Service_Tickets` list.

#### Test Case TC-01-02: Negative Test - Scope Catch Execution on Database Disconnection
* **Objective:** Verify flow fails gracefully when list or database is inaccessible.
* **Steps:**
  1. Temporarily modify flow connection to invalid URL or simulate permission revocation.
  2. Submit ticket from chat.
* **Expected Result:**
  * Flow executes `Scope_Catch`.
  * Copilot displays fallback message rather than raw runtime JSON error.

#### Test Case TC-01-03: SLA Computation Boundary Verification
* **Objective:** Verify SLA formulas for all 4 urgency tiers.
* **Matrix:**
  * `Critical`: Current UTC + 1 hour
  * `High`: Current UTC + 4 hours
  * `Medium`: Current UTC + 24 hours
  * `Low`: Current UTC + 48 hours
