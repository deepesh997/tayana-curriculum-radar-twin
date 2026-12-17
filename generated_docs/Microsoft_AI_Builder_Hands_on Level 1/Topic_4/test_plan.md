# Test Plan: Microsoft AI Builder Hands-On Course
## Topic 4: AI Email Classification Workflow

---

### 1. Test Strategy & Objectives
Verify that the `HO04 - AI Email Triage Router` triggers on incoming emails, sanitizes HTML, accurately executes Category Classification and Sentiment Analysis, and dispatches targeted Teams notifications.

---

### 2. Test Matrix

| Test ID | Test Scenario | Input Email Body | Expected Output | Status |
| :--- | :--- | :--- | :--- | :--- |
| **TC-401** | Billing Inquiry | *"Please send updated bank details for invoice wire transfer."* | Class: `Billing`; routes to `#Support-Billing`. | Ready |
| **TC-402** | Technical Glitch | *"Getting 500 error when clicking submit on checkout page."* | Class: `Technical Support`; routes to `#Support-Tech`. | Ready |
| **TC-403** | Sales Quote Request | *"Looking to purchase 50 enterprise seats. What are your volume discounts?"* | Class: `Sales Inquiries`; routes to `#Support-Sales`. | Ready |
| **TC-404** | Negative Frustrated User | *"Your app crashed and deleted my work! I demand a refund now!"* | Sentiment: `Negative`; high-urgency alert triggered. | Ready |
| **TC-405** | Ambiguous Input | *"Hello, I have a question about yesterday."* | Confidence $< 0.70$; routes to `#Support-General-Triage`. | Ready |

---

### 3. Acceptance Sign-Off Checklist
- [ ] Custom category classification model achieves $\ge 85\%$ accuracy.
- [ ] Flow triggers reliably within 10 seconds of email arrival.
- [ ] HTML email body is properly converted to plain text before AI analysis.
- [ ] Switch control accurately routes all 3 categories.
- [ ] Teams messages display correct sender, sentiment, and classification tokens.