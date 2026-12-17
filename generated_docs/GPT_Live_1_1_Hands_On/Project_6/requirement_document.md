# 📋 Project 6: Order Status & Refund Support Agent (CarePulse)
## Requirement Document (`requirement_document.md`)
### Lead Course Director: Deepesh Jain

---

### 1. Project Scope
Build a production-style customer support voice agent combining **Decisions** (deterministic refund eligibility & escalation rules) with **Responses** (dynamic order database lookup and policy QA), ensuring `gpt-live-1.1` never promises unauthorized refunds.

### 2. Functional & Non-Functional Requirements
| ID | Requirement | Priority | Acceptance Criteria |
| :---: | :--- | :---: | :--- |
| **REQ-01** | WebRTC Support Call UI | Must Have | Voice interface + live Order Card & Policy Decision badge. |
| **REQ-02** | Order Lookup via Responses | Must Have | `lookup_order(order_id)` retrieves real status, items, and delivery date from `orders.json`. |
| **REQ-03** | Refund Gate via Decisions | Must Have | Decisions checks 7-day return window deterministically before approving or denying a refund. |
| **REQ-04** | Zero Hallucinated Promises | Must Have | Agent never promises refunds outside `policy.json`. |
| **REQ-05** | Angry Caller Escalation | Nice to Have | Repeated frustration triggers human escalation ticket creation. |

### 3. Security, Privacy & Latency Gates
* Keep `OPENAI_API_KEY`, `orders.json`, and refund approval logic strictly on the server.
* Require `order_id` verification before reading order details or initiating a refund.
* Log all refund approvals/denials with timestamps in the backend audit log.
