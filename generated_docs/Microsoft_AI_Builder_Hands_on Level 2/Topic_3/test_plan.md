# Test Plan: Microsoft AI Builder Level 2
## Topic 3: Customer Support Ticket Automation

---

### 1. Test Strategy & Objectives
Verify that the `HO03_L2 - Customer Support Ticket Automation` flow intercepts customer emails, successfully executes sequential chaining of Category Classification, Sentiment Analysis, and Entity Extraction, calculates dynamic priority, and routes alerts to Teams.

---

### 2. Test Matrix

| Test ID | Test Scenario | Input Email Payload | Expected Output | Status |
| :--- | :--- | :--- | :--- | :--- |
| **TC-301** | Frustrated Technical User | Negative sentiment + software crash description | Category = `Technical`; Sentiment = `Negative`; Priority = `Urgent`; Teams `#Support-Tech` alerted. | Ready |
| **TC-302** | Neutral Billing Question | Neutral sentiment + *"Please send August invoice copy"* | Category = `Billing`; Sentiment = `Neutral`; Priority = `Standard`; Teams `#Support-Billing` alerted. | Ready |
| **TC-303** | Sales Inquiry | Positive sentiment + *"Interested in purchasing 100 enterprise seats"* | Category = `Sales`; Sentiment = `Positive`; Priority = `Standard`; Teams `#Support-Sales` alerted. | Ready |
| **TC-304** | Security Verification | Flow execution audit history | Customer email body and extracted personal name masked in execution logs. | Ready |

---

### 3. Acceptance Sign-Off Checklist
- [ ] Email triggers flow within 5 seconds of arrival.
- [ ] Three cognitive models execute sequentially without failure.
- [ ] Priority expression correctly calculates `Urgent` for negative sentiment.
- [ ] Dataverse ticket row created with complete metadata.
- [ ] Teams channel receives rich markdown card.