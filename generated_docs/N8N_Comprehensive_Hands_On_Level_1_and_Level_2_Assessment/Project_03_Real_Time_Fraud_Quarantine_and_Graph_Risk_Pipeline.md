# Requirement Document: n8n Full-Stack Automation Engineering
## Project 03: Omnichannel Real-Time Fraud Quarantine & Graph Risk Scoring Pipeline
### Cumulative Hands-On Assessment (Level 1 & Level 2)

---

### 🗺️ Document Navigation
[Master Assessment Charter](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_Comprehensive_Hands_On_Level_1_and_Level_2_Assessment/00_Master_Assessment_Charter_and_Evaluation_Guide.md) | [Directory README](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_Comprehensive_Hands_On_Level_1_and_Level_2_Assessment/README.md) | [Project 02: Logistics Manifest](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_Comprehensive_Hands_On_Level_1_and_Level_2_Assessment/Project_02_Unstructured_Logistics_PDF_Manifest_and_Fuzzy_Reconciliation.md) | **Project 03: Fraud Quarantine & Risk Scoring** | [Project 04: ITSM SLA Router](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_Comprehensive_Hands_On_Level_1_and_Level_2_Assessment/Project_04_Intelligent_ITSM_Service_Desk_and_Working_Hours_SLA_Router.md)

---

### 1. Document Control & Executive Charter

| Field | Value |
| :--- | :--- |
| **Document Title** | Project 03: Omnichannel Real-Time Fraud Quarantine & Graph Risk Scoring Pipeline |
| **Course** | n8n Full-Stack Automation Engineering (Cumulative Level 1 & Level 2) |
| **Project Code** | **N8N-CUMULATIVE-PRJ-03** |
| **Industry Domain** | Cyber Risk, E-Commerce Identity Protection & FinTech Security |
| **Lead Evaluator & Reviewer** | **Deepesh Jain** (Course Lead / Lead Evaluator) |
| **Allocated Practical Time** | **2.5 Hours** (Time-Boxed Practical Build & Verification) |
| **Passing Score Threshold** | Minimum **75.0 / 100.0 Points** (100% compliance on Zero-Tolerance Gates required) |
| **External Dependencies** | Zero Paid APIs. Uses local n8n instance, Node.js runtime, and free mock datastores. |

---

### 2. Business Problem & Automation Goal

#### 2.1 The Business Problem
An international digital goods platform processes 50,000 checkout registrations every hour. Syndicated card-testing botnets launch automated credential stuffing and payment fraud attacks:
1. **Algorithmic Burner Bot Usernames:** Fraudsters generate pseudorandom high-entropy usernames (e.g., `qx9zkw810pm@domain.com`) that pass simple regex email checks.
2. **Rotating Subnet Proxies:** Botnets rotate residential IP addresses within specific CIDR blocks to evade basic IP blacklists.
3. **High-Velocity Velocity Bursts:** Distributed bots hit checkout endpoints 10–20 times per minute per device fingerprint, slipping under standard per-minute IP rate limiters.

#### 2.2 The Automation Solution
Candidates must architect a **Real-Time Fraud Quarantine & Graph Risk Scoring Pipeline** in n8n synthesizing:
* **Level 1 Foundations:** Inbound Webhook trigger, Edit Fields transformation, IF conditional branches, Switch routing, Google Sheets ledger persistence, and Slack/Email incident alerting.
* **Level 2 Architecture:** Telephone normalization to `+E.164`, RFC 5322 email regex verification, disposable domain blacklisting, and Dead Letter Queue (DLQ) exception buffering.
* **Algorithmic Graph Scoring Constraints:** In a custom JavaScript **Code Node**, implement:
  * **Bitwise CIDR Subnet Parsing:** Validate whether incoming IP belongs to blocked enterprise CIDR ranges (`198.51.100.0/24`, `203.0.113.0/28`) using 32-bit integer bitmask math.
  * **Shannon Entropy Calculation:** Compute string entropy ($H = -\sum p_i \log_2 p_i$) on the email local-part to identify machine-generated random strings ($H \ge 3.4$).
  * **Sliding-Window Velocity Tracking:** Utilize `$getWorkflowStaticData('global')` to maintain a rolling 5-minute velocity window tracking attempts per `deviceFingerprint`.
  * **Composite Risk Engine:** Generate a normalized Fraud Risk Score ($0 - 100$) and quarantine all transactions scoring $\ge 65$.

---

### 3. Architecture & Data Flow Diagram

```mermaid
flowchart TD
    A[Trigger: Webhook POST /v1/checkout/risk-audit] -->|Order Payload| B[Phase 1: Basic Hygiene Firewall +E.164 & RFC Email]
    B -->|Basic Syntax Failure| X1[Quarantine: MALFORMED_CONTACT & Terminate]
    B -->|Valid Syntax| C[Phase 2: Shannon Entropy Engine Code Node]
    
    C -->|Calculate H score on username| D[Phase 3: Bitwise CIDR IP Subnet Filter]
    D -->|Evaluate IP against CIDR Blacklist| E[Phase 4: In-Memory Velocity Tracker via Static Data]
    
    E -->|Sliding 300s Device Window| F[Phase 5: Composite Risk Score Calculator]
    F --> G{Risk Score Threshold Evaluator}
    
    G -->|Score >= 65: High Risk| H[Phase 6: Quarantine Holding Sheet & Urgent Slack Alert]
    G -->|35 <= Score < 65: Medium Risk| I[Phase 6: Step-Up Authentication Flag & Manual Review]
    G -->|Score < 35: Clean Low Risk| J[Phase 7: Forward to Order Processing Gateway]
    
    J -->|Order Processed| K[Phase 8: Write to Master Ledger Sheet & Send Confirmation]
    H --> L[Halt Downstream Disbursement]
```

---

### 4. Technical Specifications & Phase-by-Phase Requirements

#### Phase 1: Contact Hygiene & Disposable Blacklist
* **Sanitization:**
  * Normalize `contactPhone` to international `+E.164` format (e.g. `(555) 019-2831` -> `+15550192831`).
  * Validate `contactEmail` against RFC 5322 regex.
  * Check domain against disposable blacklist: `['mailinator.com', 'throwawaymail.com', 'tempmail.org', '10minutemail.com']`.
  * If disposable domain detected, assign immediate $+40$ risk points.

#### Phase 2: Algorithmic Shannon Entropy Detection
* **Entropy Math in Code Node:**
  * Extract the local part of the email (text before `@` symbol).
  * Compute Shannon Entropy:
    $$H = -\sum_{i=1}^{n} p(x_i) \log_2 p(x_i)$$
  * Example: `"john.smith"` has repetitive characters and English letter frequencies ($H \approx 2.4$), whereas `"q8z9x2a0f1"` has near-uniform random distribution ($H \ge 3.4$).
  * If $H \ge 3.4$ and string length $\ge 8$, flag as `ALGORITHMIC_BOT_GENERATED` and assign $+35$ risk points.

#### Phase 3: Bitwise CIDR Subnet Parsing (No External Libraries)
* **IP Address Evaluation:**
  * Input: `clientIp` (e.g., `198.51.100.45`).
  * Target Subnet Blacklist: `["198.51.100.0/24", "203.0.113.0/28"]`.
  * In a JavaScript **Code Node**, convert both the IPv4 string and CIDR prefix to 32-bit unsigned integers:
    $$\text{ipInt} = (o_1 \ll 24) + (o_2 \ll 16) + (o_3 \ll 8) + o_4$$
    $$\text{mask} = -1 \ll (32 - \text{prefixLength})$$
  * Evaluate: `(ipInt & mask) === (subnetInt & mask)`.
  * If match found, flag `MALICIOUS_SUBNET_MATCH` and assign $+40$ risk points.

#### Phase 4: Stateful Sliding-Window Device Velocity Tracker
* **Static Memory Management:**
  * Key: `deviceFingerprint`.
  * In `$getWorkflowStaticData('global')`, maintain array of execution timestamps per device: `staticData.deviceHistory[deviceFingerprint] = [t1, t2, ...]`.
  * Prune timestamps older than 300,000 ms (5 minutes).
  * Count attempts within the last 5 minutes:
    * If attempts $\ge 5$, assign $+30$ risk points.
    * If attempts $\ge 10$, assign $+60$ risk points.

#### Phase 5 & 6: Composite Risk Engine & Quarantine Routing
* **Scoring Matrix:**
  * $\text{RiskScore} = \text{DisposableDomainPts} + \text{EntropyPts} + \text{CidrPts} + \text{VelocityPts}$.
  * Constrain between $0$ and $100$.
  * **Routing Rules (Switch Node):**
    * Score $\ge 65$: Route to **Fraud Quarantine Sheet**, dispatch critical Slack alert, and abort payment flow.
    * $35 \le \text{Score} < 65$: Route to **Step-Up Verification Review**.
    * Score $< 35$: Route to **Approved Clearinghouse Dispatch**.

#### Phase 7 & 8: Approved Transaction Dispatch & Master Ledger
* **Disbursement:**
  * Dispatch approved transactions to Core Settlement endpoint.
  * Append successful records into the **Approved Order Ledger** with assigned risk score, entropy value, and live n8n execution ID.

---

### 5. Synthetic Mock Payloads & Schemas

#### Inbound Checkout Payload (`POST /v1/checkout/risk-audit`)
```json
{
  "orderId": "ORD-2026-99214",
  "deviceFingerprint": "DEV-FP-88301-XYZ",
  "clientIp": "198.51.100.45",
  "contactEmail": "x89fqz2a0p91@acme-corp.com",
  "contactPhone": "(555) 912-3849",
  "orderAmount": 850.00,
  "currency": "USD",
  "submittedAt": "2026-10-28T11:00:00Z"
}
```

---

### 6. Rigorous Test Matrix (5 Scenarios)

| Test ID | Scenario | Input Conditions | Expected Behavior |
| :---: | :--- | :--- | :--- |
| **TC-01** | **Clean Low-Risk Checkout** | Normal email `john.miller@acme.com` ($H < 2.8$), clean IP, 1st attempt. | Risk Score < 20; approved; dispatches to payment API; logged to Approved Ledger. |
| **TC-02** | **High-Entropy Bot Detection** | Email local-part `x89fqz2a0p91` ($H \ge 3.4$), clean IP. | Entropy detected (+35 pts); flags bot suspicion; routed to Step-Up Review. |
| **TC-03** | **Blacklisted CIDR Subnet Hit** | IP `198.51.100.45` matches `198.51.100.0/24`. | Bitwise match triggers (+40 pts); combined with any other indicator trips Score $\ge 65$; quarantined. |
| **TC-04** | **Velocity Burst Flood** | Same `deviceFingerprint` sent 6 times in 2 minutes. | Static data tracks 6 timestamps (+30 pts); score exceeds 65; triggers immediate fraud alert. |
| **TC-05** | **Disposable Burner Domain** | Email `user@throwawaymail.com`. | Disposable blacklist hit (+40 pts); quarantined to Fraud Holding Sheet. |

---

### 7. Evaluator's Secret Grilling & Defense Guide (Deepesh Jain)
* **Question 1:** *"Why is Shannon Entropy more resilient at identifying bot generation than standard dictionary regex lists?"*
  * **Expected Answer:** Botnets constantly invent new random character combinations to bypass keyword blocklists. Shannon entropy measures the statistical uncertainty/information density of the character distribution, catching algorithmically randomized strings regardless of what characters are used.
* **Question 2:** *"Explain the bitwise operations `(ipInt & mask) === (subnetInt & mask)`. Why do we shift octets by 24, 16, and 8?"*
  * **Expected Answer:** An IPv4 address is four 8-bit octets totaling 32 bits. Shifting octet 1 by 24, octet 2 by 16, and octet 3 by 8 packs them into a single 32-bit integer. The subnet mask zeros out the host bits, allowing a single bitwise equality check to determine if the IP falls within the network range.

