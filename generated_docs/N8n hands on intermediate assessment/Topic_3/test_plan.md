# Test Plan: N8N Hands-On Intermediate Assessment
## Topic 3: Data Validation, Cleaning & Duplicate Prevention

### 🗺️ Document Navigation
[Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_3/concept_guide.md) | [Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_3/requirement_document.md) | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_3/implementation_plan.md) | **Test Plan**

---

### 1. Verification Scope
* **TC-001**: E.164 Phone Normalization on 10-Digit US Number.
* **TC-002**: International E.164 Preservation on UK Number.
* **TC-003**: Email Lowercasing and Whitespace Trimming.
* **TC-004**: Rejection of Malformed Email Syntax (`invalid-email@@nowhere`).
* **TC-005**: Blocking of Disposable Email Domain (`mailinator.com`).
* **TC-006**: Deduplication of Identical Email Submissions within Batch.
* **TC-007**: Quarantine Logging of Defective and Duplicate Records.
* **TC-008**: Successful Mock CRM Ingestion for Verified Clean Leads.

---

### 2. Test Cases

#### TC-001: E.164 Phone Normalization on 10-Digit US Number
* **Description:** Verify `(555) 234-5678` normalizes to `+15552345678`.
* **Preconditions:** Mock leads generated.
* **Execution Steps:** Check `Code_SanitizeAndFormat` output for `LD-001`.
* **Expected Result:** `phone` equals `"+15552345678"`.
* **Priority:** High

#### TC-002: International E.164 Preservation on UK Number
* **Description:** Verify `+44 20 7946 0919` cleanses spaces to `+442079460919`.
* **Preconditions:** None.
* **Execution Steps:** Check `Code_SanitizeAndFormat` output for `LD-005`.
* **Expected Result:** `phone` equals `"+442079460919"`.
* **Priority:** High

#### TC-003: Email Lowercasing and Whitespace Trimming
* **Description:** Verify uppercase email with trailing spaces is sanitized.
* **Preconditions:** None.
* **Execution Steps:** Inspect `email` on `LD-001`.
* **Expected Result:** `email` equals `"sarah.connor@skynet-resist.org"`.
* **Priority:** Medium

#### TC-004: Rejection of Malformed Email Syntax
* **Description:** Verify double `@` sign is caught and marked invalid.
* **Preconditions:** None.
* **Execution Steps:** Inspect `Code_ValidateLeadQuality` output for `LD-002`.
* **Expected Result:** `isValid` is `false`, `validationErrors` contains `"INVALID_EMAIL_SYNTAX"`.
* **Priority:** High

#### TC-005: Blocking of Disposable Email Domain
* **Description:** Verify `mailinator.com` is flagged as spam/disposable.
* **Preconditions:** None.
* **Execution Steps:** Inspect output for `LD-003`.
* **Expected Result:** `validationErrors` contains `"DISPOSABLE_EMAIL_DOMAIN_BLOCKED"`.
* **Priority:** High

#### TC-006: Deduplication of Identical Email Submissions
* **Description:** Verify second occurrence of Sarah Connor's lead is caught as duplicate.
* **Preconditions:** Valid leads passed through `Code_DeduplicateLeads`.
* **Execution Steps:** Inspect output for `LD-004`.
* **Expected Result:** `isDuplicate` is `true`.
* **Priority:** High

#### TC-007: Quarantine Logging of Defective and Duplicate Records
* **Description:** Verify invalid leads route to `Log_QuarantineInvalid` and duplicates to `Log_QuarantineDuplicate`.
* **Preconditions:** Full test execution.
* **Execution Steps:** Inspect execution history on quarantine nodes.
* **Expected Result:** 2 records on invalid quarantine, 1 record on duplicate quarantine.
* **Priority:** Medium

#### TC-008: Successful Mock CRM Ingestion for Verified Clean Leads
* **Description:** Verify exactly 2 valid leads are posted to mock CRM.
* **Preconditions:** Mock CRM webhook active.
* **Execution Steps:** Verify `HTTP_PostCleanLeadToCRM` execution count.
* **Expected Result:** Exactly 2 successful HTTP POST requests returning 201 Created.
* **Priority:** High
