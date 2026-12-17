# Requirement Document: N8N Hands-On Intermediate Assessment
## Topic 15: Production-Ready Business Automation Capstone (Document AI, Multi-System Orchestration & Resilient Rollback)

### 🗺️ Document Navigation
**Requirement Document** | [Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_15/implementation_plan.md) | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_15/concept_guide.md) | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_15/test_plan.md)

---

### 1. Document Control
- **Document Version**: 2.0.0 (Enterprise Document AI & Capstone Portfolio Upgrade)
- **Status**: APPROVED
- **Author**: Principal Automation Architect

---

### 2. Business Context
Onboarding new enterprise employees involves coordinating multiple independent SaaS platforms: verifying signed employment contracts, creating employee profiles in BambooHR (HRIS), provisioning corporate identities in Okta (IdP), allocating role-based hardware in Jira Service Management, and posting team welcome announcements in Slack. 

Manual processing leads to provisioning delays, data transcription errors, and critical security vulnerabilities when orphaned accounts remain active after provisioning aborts midway. This capstone implements an end-to-end, resilient orchestration engine featuring intelligent PDF contract parsing, itemized asset batching, and automated compensating rollbacks upon failure.

---

### 3. Functional Requirements (FR)
- **FR-01 (Webhook Intake & Idempotency)**: Ingest candidate intake events and signed PDF contract attachments via webhook, generating an SHA-256 idempotency fingerprint.
- **FR-02 (PDF Contract Extraction)**: Parse binary PDF employment agreements using n8n's **Extract from File (PDF)** node.
- **FR-03 (Regex Contract Verification)**: Extract candidate full name, offered role, department, base salary, and signed status from unstructured text using a **Transform Data / Code** node.
- **FR-04 (Multi-SaaS Mock Provisioning)**: Dispatch sequential API requests to mock endpoints for HRIS (BambooHR), Identity Provider (Okta), Asset Requisition, and Slack using [DummyJSON Custom Response](https://dummyjson.com/custom-response) or Postman Mocks.
- **FR-05 (Dynamic Hardware Allocation)**: Calculate role-specific hardware packages (e.g., MacBook Pro 64GB + Dual 4K Monitors for Engineering) and split items using n8n's **Item Lists** node.
- **FR-06 (Compensating Rollback Engine)**: Catch downstream step failures via an **Error Trigger** node and execute automated rollback procedures (revoking IdP access and archiving HR profile).
