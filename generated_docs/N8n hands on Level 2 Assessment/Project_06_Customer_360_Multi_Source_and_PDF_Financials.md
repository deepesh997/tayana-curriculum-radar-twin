# Requirement Document: n8n Automation Engineering (Level 2 / Intermediate)
## Project 06: Corporate Customer 360 Multi-Source Aggregator & Financial Reconciler (Topic 6)

### 🗺️ Document Navigation
[Master Assessment Charter](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20Level%202%20Assessment/00_Master_Assessment_Charter_and_Requirements.md) | [Project 05: Catalog Harvester](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20Level%202%20Assessment/Project_05_High_Throughput_Pagination_and_Rate_Limited_Throttler.md) | **Project 06: Customer 360** | [Project 07: OAuth2 Vault](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20Level%202%20Assessment/Project_07_Enterprise_OAuth2_Token_Lifecycle_Manager.md)

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Corporate Customer 360 Multi-Source Aggregator & Financial Reconciler |
| **Course** | n8n Automation Engineering — Level 2 / Intermediate |
| **Curriculum Topic** | **Topic 6: Multi-Source Aggregation, PDF Extraction & Workflow Synchronization** |
| **Project Code** | **N8N-L2-PRJ-06** |
| **Level / Complexity** | Intermediate–Advanced (Multi-Stream Merging & Reconciliation) |
| **Status** | Approved for Candidate Assessment |
| **Lead Evaluator & Reviewer** | **Deepesh Jain** |
| **Allocated Timeframe** | **2.0 Hours** (Time-Boxed Practical Assessment) |
| **Passing Score Threshold** | Minimum **70.0 / 100.0 Points** (100% compliance on Zero-Tolerance Gates) |

---

### 2. Business Problem & Automation Goal

#### 2.1 The Business Problem
Corporate banking underwriting and commercial lending desks evaluate loan applications by assembling financial data from three disconnected silos: customer profiles in CRM, live credit transaction histories via REST APIs, and itemized operational business expenses locked inside binary PDF statements. Credit analysts spend 3 to 4 hours per applicant manually collating records across spreadsheets to calculate the Debt-to-Income (DTI) ratio and net margin, delaying loan approval turnarounds.

#### 2.2 The Automation Goal
Build a unified Customer 360 financial profile aggregator in n8n strictly using **Topic 6** competencies:
1. **Multi-Source Ingestion:** Ingest applicant CRM profile JSON, query the mock transactions API, and extract expenses from an attached PDF statement.
2. **Key-Based Stream Merging:** Use n8n `Merge` nodes configured in `Merge By Key` mode using composite primary key `customerId` to join disparate streams into a singular unified object.
3. **Financial Ratio Computation:** Compute core corporate metrics:
   $$\text{Total Expenses} = \sum(\text{PDF Expenses})$$
   $$\text{Net Cash Flow} = \text{Gross Revenue} - \text{Total Expenses}$$
   $$\text{Debt-to-Income (DTI)} = \left(\frac{\text{Monthly Debt}}{\text{Monthly Revenue}}\right) \times 100\%$$
4. **Automated Risk Tiering:** Tag profile as `LOW_RISK` ($\text{DTI} \le 35\%$), `MODERATE_RISK` ($35\% < \text{DTI} \le 50\%$), or `HIGH_RISK` ($\text{DTI} > 50\%$).

---

### 3. Architecture & Data Flow Diagram

```mermaid
flowchart TD
    A[Trigger: Loan Application Intake customerId=CUST-104] --> B[Branch 1: Fetch CRM Profile REST API]
    A --> C[Branch 2: Fetch Transaction Ledger REST API]
    A --> D[Branch 3: Extract Expenses from Binary PDF Statement]
    
    B --> E[Merge Node 1: Join CRM + Transactions by 'customerId']
    C --> E
    D --> F[Code Node: Extract Itemized PDF Expense Sum]
    
    E --> G[Merge Node 2: Join Combined Profile + PDF Expense Data]
    F --> G
    
    G --> H[Code Node: Financial Ratio Engine Compute DTI, Net Margin, Risk Tier]
    H --> I[Output: Canonical Customer 360 Financial Profile JSON]
```

---

### 4. Input Schema & Multi-Stream Data

#### Stream 1: CRM Profile JSON
```json
{
  "customerId": "CUST-104",
  "companyName": "Apex Precision Engineering",
  "monthlyRevenue": 45000.00,
  "creditScore": 720
}
```

#### Stream 2: Transaction Ledger JSON
```json
{
  "customerId": "CUST-104",
  "monthlyDebtCommitments": 12500.00,
  "activeLoanCount": 2
}
```

#### Stream 3: PDF Expense Summary
```text
MONTHLY OPERATIONAL EXPENSES
Account: CUST-104
- Raw Materials: 14000.00
- Facility Lease: 6000.00
- Logistics & Shipping: 3500.00
Total Operating Expenses: 23500.00
```

---

### 5. Detailed Functional Requirements (FR)

* **FR-AGG-601 (Parallel Stream Execution):** Trigger simultaneous retrieval of CRM data, transaction API data, and PDF statement parsing.
* **FR-AGG-602 (Merge by Key Configuration):**
  * Configure Merge Node 1 to join Stream 1 and Stream 2 where `customerId == customerId`.
  * Set join mode to `Combine` (Keep matching).
* **FR-AGG-603 (PDF Extraction Integration):**
  * Extract expense total from Stream 3 text using regex `/Total Operating Expenses:\s*([\d.]+)/i`.
* **FR-AGG-604 (Merge Node 2 Joining):** Join combined data with PDF parsed expenses using key `customerId`.
* **FR-AGG-605 (Financial Risk Calculations):**
  * $\text{DTI} = (\text{monthlyDebtCommitments} / \text{monthlyRevenue}) \times 100\%$.
  * Assign `riskTier`: $\text{DTI} \le 35 \implies \text{'LOW'}$, $\le 50 \implies \text{'MEDIUM'}$, else $\text{'HIGH'}$.

---

### 6. Test Verification Matrix

* **TC-001 (Clean Low-Risk Applicant):** Submit data for customer with $45,000 revenue and $12,500 debt ($\text{DTI} \approx 27.7\%$). Verify Merge nodes join cleanly and risk tier is evaluated as `LOW`.
* **TC-002 (High-Risk DTI Breach):** Submit customer with $30,000 revenue and $18,000 debt ($\text{DTI} = 60\%$). Verify tier is flagged as `HIGH`.
* **TC-003 (Missing PDF Statement Stream):** Provide CRM and transaction data with missing PDF attachment. Verify workflow traps missing stream cleanly and outputs partial profile with audit notice.

---

### 7. Evaluation & Candidate Defense Checklist
- [ ] Merge nodes use explicit `customerId` keys without relying on row order.
- [ ] Precision math rounds all percentages to 2 decimal places.
- [ ] Candidate presents merged Customer 360 payload to **Deepesh Jain** during defense.
