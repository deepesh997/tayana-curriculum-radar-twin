# Requirement Document: n8n Full-Stack Automation Engineering
## Project 06: Enterprise Customer 360 Multi-Source Aggregator & Ragged Tree Normalizer
### Cumulative Hands-On Assessment (Level 1 & Level 2)

---

### 🗺️ Document Navigation
[Master Assessment Charter](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_Comprehensive_Hands_On_Level_1_and_Level_2_Assessment/00_Master_Assessment_Charter_and_Evaluation_Guide.md) | [Directory README](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_Comprehensive_Hands_On_Level_1_and_Level_2_Assessment/README.md) | [Project 05: Catalog Harvester](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_Comprehensive_Hands_On_Level_1_and_Level_2_Assessment/Project_05_High_Throughput_Catalog_Harvester_and_Adaptive_Rate_Limiter.md) | **Project 06: Customer 360 & Ragged Tree** | [Project 07: OAuth2 Mutex](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_Comprehensive_Hands_On_Level_1_and_Level_2_Assessment/Project_07_Zero_Downtime_OAuth2_Token_Mutex_and_JWT_Lifecycle.md)

---

### 1. Document Control & Executive Charter

| Field | Value |
| :--- | :--- |
| **Document Title** | Project 06: Enterprise Customer 360 Multi-Source Aggregator & Ragged Tree Normalizer |
| **Course** | n8n Full-Stack Automation Engineering (Cumulative Level 1 & Level 2) |
| **Project Code** | **N8N-CUMULATIVE-PRJ-06** |
| **Industry Domain** | Enterprise Master Data Management (MDM), CRM & B2B SaaS Operations |
| **Lead Evaluator & Reviewer** | **Deepesh Jain** (Course Lead / Lead Evaluator) |
| **Allocated Practical Time** | **2.5 Hours** (Time-Boxed Practical Build & Verification) |
| **Passing Score Threshold** | Minimum **75.0 / 100.0 Points** (100% compliance on Zero-Tolerance Gates required) |
| **External Dependencies** | Zero Paid APIs. Uses local n8n instance, native Merge nodes, and mock endpoints. |

---

### 2. Business Problem & Automation Goal

#### 2.1 The Business Problem
A global enterprise B2B SaaS conglomerate manages software licenses across multinational client holdings. Client account architectures suffer from severe data fragmentation:
1. **Ragged Organizational Hierarchies:** Client corporate structures arrive as deeply nested, asymmetric JSON trees (*Enterprise → Subsidiaries → Operating Divisions → Cost Centers → Software Entitlements*). Standard flat automation tools fail because branches have variable depths (some subsidiaries lack divisions; some cost centers have no licenses).
2. **Data Silo Disconnect:** Corporate account profiles live in Salesforce CRM, billing payments live in Stripe/Billing systems, and actual license consumption lives in internal telemetry databases. Disjointed data causes duplicate billing and missed renewal revenues.
3. **Database Write Overload:** Running nightly syncs overwrites thousands of unchanged records, creating database deadlocks and inflated cloud storage I/O costs.

#### 2.2 The Automation Solution
Candidates must build an **Enterprise Customer 360 Multi-Source Aggregator & Ragged Tree Normalizer** in n8n synthesizing:
* **Level 1 Foundations:** Scheduled Cron trigger, Set/Edit Fields data normalization, multi-stream data merging, Google Sheets database updates, and summary email alerts.
* **Level 2 Architecture:** Composite key joins (`Merge` node in `Merge By Key` mode), Luxon UTC ISO 8601 timestamps, error taxonomy routing, and Continue on Fail resilience.
* **Complex Algorithmic Reshaping & Delta Detection:**
  * In a custom JavaScript **Code Node** (`Run Once for All Items`), recursively traverse the 4-level ragged hierarchy, flattening all leaf licenses into a canonical 1D array while preserving parent metadata (`enterpriseId`, `subsidiaryCode`, `divisionCode`, `costCenterId`).
  * Triangulate data across 3 separate streams using composite matching keys: `enterpriseId + '_' + subsidiaryCode`.
  * Compute an MD5/SHA-256 state hash of each consolidated record, compare against historical records, and emit only rows where a genuine **Delta / State Change** occurred (`isDelta === true`).

---

### 3. Architecture & Data Flow Diagram

```mermaid
flowchart TD
    A[Trigger: Webhook POST /v1/mdm/sync-trigger or Scheduled Cron] -->|Start Sync| B1[Stream A: Fetch CRM Account Metadata REST API]
    A --> B2[Stream B: Fetch ERP Ragged Corporate Hierarchy JSON]
    A --> B3[Stream C: Fetch Billing Invoices & Stripe Balances REST API]
    
    B2 --> C[Phase 1: Recursive Ragged Tree Flattening Code Node]
    C -->|Output: Normalized 1D Array with Parent Lineage| D[Phase 2: Prorated License Math & Discount Calculator]
    
    B1 --> E[Phase 3: Stream Normalization & Clean +E.164 Phones]
    B3 --> F[Phase 4: Billing Currency & Luxon Date Normalization]
    
    D --> G1[Phase 5: Multi-Stream Merge Node: Stream A CRM + Stream B Flattened]
    E --> G1
    
    G1 --> G2[Phase 5: Secondary Merge Node: Add Stream C Billing on Composite Key]
    F --> G2
    
    G2 --> H[Phase 6: Delta State Hash Engine MD5/SHA-256 Code Node]
    H -->|Compare with Historical Master Store| I{State Change Detected?}
    
    I -->|Yes: isDelta == true| J[Phase 7: Upsert Modified Record to Customer 360 Google Sheet / DB]
    I -->|No: Unchanged| K[Skip DB Write & Increment Clean Counter]
    
    J --> L[Phase 8: Dispatch Executive Delta Summary Email Alert]
```

---

### 4. Technical Specifications & Phase-by-Phase Requirements

#### Phase 1: Algorithmic Recursive Ragged Tree Flattening
* **Input Schema:** An enterprise payload with uneven branches:
  `Enterprise -> Subsidiaries[] -> OperatingDivisions[] -> CostCenters[] -> SoftwareEntitlements[]`.
* **Code Node Implementation (`Run Once for All Items`):**
  * Use a recursive walker or defensive nested loops:
    * Check for existence of arrays (`subsidiaries || []`, `operatingDivisions || []`, `costCenters || []`, `softwareEntitlements || []`).
    * Propagate top-level metadata: `enterpriseId`, `enterpriseName`, `corporateTier`.
    * Propagate subsidiary metadata: `subsidiaryCode`, `country`.
    * Propagate division metadata: `divisionCode` (default to `"GENERAL_OPERATIONS"` if division level is absent).
    * Propagate cost center metadata: `costCenterId`.
  * For each leaf entitlement, calculate:
    * `baseCost = seatCount * unitPrice`
    * `discountFactor = seatCount > 500 ? 0.20 : (seatCount > 100 ? 0.10 : 0.00)`
    * `annualCost = baseCost * (1 - discountFactor)`
  * Return flat list wrapped in n8n format: `return flattened.map(item => ({ json: item }));`.

#### Phase 2 & 3: CRM Profile & Contact Normalization (Stream A)
* **Phone & Email Hygiene:**
  * Normalize CRM contact phone numbers to international `+E.164`.
  * Validate domain and standardize timestamps using Luxon to UTC ISO 8601.

#### Phase 4: Billing Stream Ingestion (Stream C)
* **Financial Alignment:**
  * Parse active subscription balances.
  * Standardize currency codes (ISO 4217).

#### Phase 5: Multi-Stream Composite Key Merge Node Triangulation
* **Merging Logic:**
  * Merge Step 1: Merge Stream A (CRM) and Flattened Stream B using Primary Key: `enterpriseId`.
  * Merge Step 2: Merge the resulting dataset with Stream C (Billing) using Composite Join Key: `compositeKey = enterpriseId + '_' + subsidiaryCode`.
  * Mode: `Merge By Key` with `Join Mode: Left Join` (ensuring unbilled internal cost centers are preserved).

#### Phase 6: Differential State Hash Detection (The Delta Engine)
* **Delta Computation in Code Node:**
  * For each merged record, construct an invariant canonical string of state properties:
    `rawString = [r.enterpriseId, r.subsidiaryCode, r.seatCount, r.annualCost, r.subscriptionStatus].join('|')`
  * Compute SHA-256 state hash: `crypto.createHash('sha256').update(rawString).digest('hex')`.
  * Retrieve historical hash from previous run (stored in Google Sheets / Datastore / `$getWorkflowStaticData`).
  * If `newHash === historicalHash`, set `isDelta = false`.
  * If `newHash !== historicalHash`, set `isDelta = true` and record `previousHash: historicalHash`.

#### Phase 7 & 8: Delta Upsert & Executive Notification
* **Filter & Storage:**
  * Filter workflow: Only pass items where `isDelta === true` into Google Sheets / Database Upsert node.
  * Send executive email summary displaying: Total Records Evaluated, Unchanged Records Skipped, Delta Records Updated.

---

### 5. Synthetic Mock Payloads & Schemas

#### Stream B: Ragged Corporate Hierarchy Payload
```json
{
  "enterpriseId": "ENT-CORP-8801",
  "enterpriseName": "Titan Global Media Holdings",
  "corporateTier": "TIER_1_GLOBAL",
  "subsidiaries": [
    {
      "subsidiaryCode": "SUB-NORTH-AMERICA",
      "country": "US",
      "operatingDivisions": [
        {
          "divisionCode": "DIV-STREAMING",
          "costCenters": [
            {
              "costCenterId": "CC-101",
              "softwareEntitlements": [
                { "licenseSku": "LIC-ENTERPRISE-CLOUD", "seatCount": 600, "unitPrice": 120.00 }
              ]
            }
          ]
        }
      ]
    },
    {
      "subsidiaryCode": "SUB-EUROPE",
      "country": "DE",
      "costCenters": [
        {
          "costCenterId": "CC-808",
          "softwareEntitlements": [
            { "licenseSku": "LIC-PRO-ANALYTICS", "seatCount": 80, "unitPrice": 45.00 }
          ]
        }
      ]
    }
  ]
}
```
*(Notice: `SUB-EUROPE` has no `operatingDivisions` array, demonstrating ragged asymmetrical depth).*

---

### 6. Rigorous Test Matrix (5 Scenarios)

| Test ID | Scenario | Input Conditions | Expected Behavior |
| :---: | :--- | :--- | :--- |
| **TC-01** | **Ragged Depth Normalization** | Hierarchy with asymmetric depths (one with division, one without). | Code node traverses both branches without throwing `undefined` errors; outputs 2 flat leaf items with correct parent metadata. |
| **TC-02** | **Tiered Volume Discount Calculation** | Seat count = 600 (threshold > 500). | 20% volume discount applied ($120 \times 600 \times 0.80 = \$57,600$); correct annualCost computed. |
| **TC-03** | **Composite Key Merge Triangulation** | Joining CRM + Flattened ERP + Billing on `ENT-CORP-8801_SUB-NORTH-AMERICA`. | Multi-stream merge links correct subscription status and CRM account tier to each license record. |
| **TC-04** | **Delta State Detection (Unchanged)** | Input record matches historical SHA-256 hash in storage. | Marked `isDelta = false`; skipped from database write; saves database write operations. |
| **TC-05** | **Delta State Detection (Modified)** | Seat count increases from 600 to 650. | Hash mismatch detected; marked `isDelta = true`; updates database and includes in delta email report. |

---

### 7. Evaluator's Secret Grilling & Defense Guide (Deepesh Jain)
* **Question 1:** *"Why does a standard n8n Item Lists node fail when flattening this hierarchical JSON structure?"*
  * **Expected Answer:** Item Lists only un-nests one single array property at a fixed key path. When a payload has multi-tiered nesting with uneven depths (where some branches omit intermediate keys like `operatingDivisions`), static nodes throw null reference errors or drop parent metadata. A recursive Code node dynamically tests for array existence and preserves parent state down the entire tree.
* **Question 2:** *"Explain why hashing the canonical string state (`enterpriseId|seatCount|annualCost...`) is faster for delta detection than doing field-by-field database comparisons."*
  * **Expected Answer:** Comparing a single fixed-length 64-character SHA-256 hash string takes $O(1)$ time and minimal memory. Doing deep field-by-field object comparisons across hundreds of properties requires expensive iterative object traversals and generates massive database read traffic.

