# Test Plan: N8N Hands-On Intermediate Assessment
## Topic 4: Support Ticket Priority Routing & Conditional Logic

### 🗺️ Document Navigation
[Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_4/concept_guide.md) | [Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_4/requirement_document.md) | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_4/implementation_plan.md) | **Test Plan**

---

### 1. Verification Scope
* **TC-001**: Immediate Webhook Acknowledgment for Incoming Ticket.
* **TC-002**: Rejection of Incomplete Ticket Missing Mandatory Field.
* **TC-003**: Routing of Low Priority Ticket to General Support.
* **TC-004**: Routing of Medium Priority Ticket to Tier 1 Queue.
* **TC-005**: Routing of High Priority Ticket to Tier 2 Queue.
* **TC-006**: Routing of Urgent Priority Ticket to On-Call Escalation.
* **TC-007**: Fallback Routing for Unrecognized Priority String.
* **TC-008**: Notification Payload Assembly and Dispatch Delivery.

---

### 2. Test Cases

#### TC-001: Immediate Webhook Acknowledgment
* **Description:** Verify webhook returns HTTP 200 with status `RECEIVED`.
* **Preconditions:** Workflow active on `/support-ticket`.
* **Execution Steps:** POST valid ticket payload.
* **Expected Result:** HTTP 200 returned in <100ms.
* **Priority:** High

#### TC-002: Rejection of Incomplete Ticket Missing Mandatory Field
* **Description:** Verify ticket lacking `customerEmail` is dropped.
* **Preconditions:** None.
* **Execution Steps:** POST payload missing `customerEmail`.
* **Expected Result:** `IF_HasRequiredFields` routes to `Log_RejectedTicket`.
* **Priority:** High

#### TC-003: Routing of Low Priority Ticket
* **Description:** Verify `priority: "Low"` routes to `Set_Email_Low`.
* **Preconditions:** Mock notification server active.
* **Execution Steps:** POST ticket with `priority: "Low"`.
* **Expected Result:** Recipient is `support-general@example.com`.
* **Priority:** Medium

#### TC-004: Routing of Medium Priority Ticket
* **Description:** Verify `priority: "Medium"` routes to `Set_Email_Medium`.
* **Preconditions:** Mock notification server active.
* **Execution Steps:** POST ticket with `priority: "Medium"`.
* **Expected Result:** Recipient is `support-tier1@example.com`.
* **Priority:** Medium

#### TC-005: Routing of High Priority Ticket
* **Description:** Verify `priority: "High"` routes to `Set_Email_High`.
* **Preconditions:** Mock notification server active.
* **Execution Steps:** POST ticket with `priority: "High"`.
* **Expected Result:** Recipient is `support-tier2@example.com`.
* **Priority:** High

#### TC-006: Routing of Urgent Priority Ticket
* **Description:** Verify `priority: "Urgent"` routes to `Set_Email_Urgent`.
* **Preconditions:** Mock notification server active.
* **Execution Steps:** POST ticket with `priority: "Urgent"`.
* **Expected Result:** Recipient is `oncall-escalation@example.com` with `URGENT P1 ESCALATION` in subject.
* **Priority:** High

#### TC-007: Fallback Routing for Unrecognized Priority String
* **Description:** Verify `priority: "CustomExpedited"` diverts to fallback.
* **Preconditions:** Mock notification server active.
* **Execution Steps:** POST ticket with `priority: "CustomExpedited"`.
* **Expected Result:** Recipient is `support-triage@example.com`.
* **Priority:** High

#### TC-008: Notification Payload Assembly and Dispatch Delivery
* **Description:** Verify `HTTP_MockDispatchNotification` receives unified payload and returns 200.
* **Preconditions:** None.
* **Execution Steps:** Run Test 1 through Test 3.
* **Expected Result:** `Code_BuildRoutingAudit` outputs `event: "TICKET_ROUTED_SUCCESSFULLY"`.
* **Priority:** High
