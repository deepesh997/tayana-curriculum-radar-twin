# Implementation Plan: Microsoft Copilot Studio Hands-On Course (Level 2)
## Topic 10: Enterprise Agentic AI Capstone Solution (Step-by-Step Guide)

This comprehensive, step-by-step implementation guide walks you through assembling, testing, hardening, and packaging the **Enterprise Agentic AI Capstone Solution** in **Microsoft Copilot Studio**. 

As the culmination of Level 2, learners will consolidate all components engineered across Topics 1 through 9 into a unified, autonomous master enterprise concierge:
1. Orchestrating five operational business domains (**ITSM**, **HR Lifecycle**, **Commercial Sales**, **Document Processing**, and **Procurement**) using **Generative Orchestration** and **ReAct tool selection**.
2. Configuring solution-aware **Environment Variables** and **Connection References** for enterprise Application Lifecycle Management (ALM).
3. Executing end-to-end multi-turn, multi-domain conversational test journeys.
4. Packaging, validating via **Power Apps Solution Checker**, and exporting the solution as a production-grade **Managed Solution**.

---

### Architecture & Master Orchestration Flow

```mermaid
sequenceDiagram
    autonumber
    actor Employee as Enterprise Staff
    participant Concierge as Master AI Concierge (Generative Orchestration)
    participant Catalog as Plugin & Action Catalog
    participant ITSM as ITSM_Orchestrator_Flow
    participant HR as HR_Lifecycle_Orchestrator_Flow
    participant Sales as Sales_Pricing_Meeting_Flow
    participant IDP as IDP_Invoice_Processor_Flow
    participant Procure as Procurement_Requisition_Flow
    participant Utility as Custom Connector (Contoso Telemetry)

    Employee->>Concierge: "Who is my manager, what is the health of cluster CLUSTER-US-EAST-01, and how much budget does IT have left?"
    
    Note over Concierge: ReAct Step 1: Reason<br/>Domain: HR & Directory<br/>Match: Graph_Get_Manager_Flow
    Concierge->>HR: Invoke Graph_Get_Manager_Flow(UserPrincipalName="sjenkins@contoso.com")
    HR-->>Concierge: Manager: Miriam Graham (Director of IT)

    Note over Concierge: ReAct Step 2: Reason<br/>Domain: Infrastructure Telemetry<br/>Match: Contoso Utility Connector
    Concierge->>Utility: Invoke GetServerClusterStatus(clusterId="CLUSTER-US-EAST-01")
    Utility-->>Concierge: Status: Healthy, CPU: 28.4%, Nodes: 12

    Note over Concierge: ReAct Step 3: Reason<br/>Domain: Procurement & Finance<br/>Match: Procurement_Requisition_Flow / Budget Check
    Concierge->>Procure: Query Available Budget for CC-IT-101
    Procure-->>Concierge: Available Budget: $20,500 USD

    Note over Concierge: ReAct Step 4: Synthesize<br/>Merge 3 distinct domains into a unified executive brief
    Concierge->>Employee: "Here is your consolidated executive update: 1. Manager: Miriam Graham. 2. Cluster Health: CLUSTER-US-EAST-01 is Healthy with 28.4% CPU load. 3. Budget: IT Infrastructure has $20,500 USD remaining."
```

---

### Prerequisites & Master Solution Inventory

Before beginning the capstone assembly, verify that your solution `Copilot_Studio_HandsOn_L2` contains all core assets created across previous topics:

#### Dataverse Relational Tables:
1. `IT Service Tickets` (`contoso_itserviceticket`)
2. `Employee Lifecycle Records` (`contoso_employeelifecyclerecord`)
3. `Support Conversation Logs` (`contoso_supportconversationlog`)
4. `Sales Product Catalogs` (`contoso_salesproductcatalog`)
5. `Corporate Invoices` (`contoso_corporateinvoice`)
6. `Department Budgets` (`contoso_departmentbudget`)
7. `Approved Vendor Registries` (`contoso_approvedvendorregistry`)
8. `Purchase Order Requisitions` (`contoso_purchaseorderrequisition`)
9. `Channel User Sessions` (`contoso_channelusersession`)

#### Cloud Flows:
* `ITSM_Orchestrator_Flow`
* `HR_Lifecycle_Orchestrator_Flow`
* `Support_Sentiment_Logger_Flow`
* `Sales_Pricing_Meeting_Flow`
* `IDP_Invoice_Processor_Flow`
* `Procurement_Requisition_Flow`
* `Sync_Channel_Session_Flow`
* `Graph_Get_Manager_Flow`

#### Custom Connectors:
* `Contoso_Enterprise_Utility_Connector`

---

### Phase 1: Solution Hardening & Environment Variables

In this phase, you will replace hardcoded URLs and channel IDs with solution-aware Environment Variables to ensure smooth promotion across Development, Test, and Production environments.

#### 1.1 Create Environment Variables

1. Sign in to [`https://make.powerapps.com/`](https://make.powerapps.com/) and open solution `Copilot_Studio_HandsOn_L2`.
2. Click **+ New** -> **More** -> **Environment variable**.
3. Configure **Variable 1 (SharePoint Knowledge Base)**:
   * **Display name:** `env_SharePoint_Policy_URL`
   * **Schema name:** `contoso_env_sharepoint_policy_url`
   * **Data type:** String
   * **Default value:** `https://[your-tenant].sharepoint.com/sites/ContosoKnowledge/Public_Company_Policies`
   * Click **Save**.

4. Click **+ New** -> **More** -> **Environment variable**.
5. Configure **Variable 2 (Teams Alert Channel ID)**:
   * **Display name:** `env_Support_Alert_Channel`
   * **Schema name:** `contoso_env_support_alert_channel`
   * **Data type:** String
   * **Default value:** Channel ID for `#it-ops-alerts` or `#support-escalations`
   * Click **Save**.

---

### Phase 2: Configure the Master Enterprise Concierge Agent

In this phase, you will configure the central cognitive agent in Copilot Studio, author the master system prompt, and register all domain actions.

#### 2.1 Provision / Open the Master Agent

1. Open Copilot Studio: [`https://copilotstudio.microsoft.com/`](https://copilotstudio.microsoft.com/).
2. Select your course agent: `Contoso Enterprise Operations Agent`.
3. In the top navigation, click **Settings** -> **Generative AI**.
4. Under **How should your agent decide how to respond?**, select:
   * ✅ **Generative (dynamic tool selection)**
5. Set **Content moderation** to **Medium**.
6. Click **Save**.

#### 2.2 Author the Master System Prompt (Instructions)

In Copilot Studio, click **Overview** -> locate the **Instructions** (System Prompt) field, and paste the complete master operating prompt:

```text
You are the Contoso Global Enterprise Operations Concierge.
You serve as the unified, authoritative AI assistant for all Contoso corporate personnel, executives, and clients.

Operational Guidelines & Tool Selection:
1. TECHNICAL SUPPORT & ITSM:
   - When users report computer issues, broken hardware, network incidents, or request new equipment, invoke the "ITSM_Orchestrator_Flow" tool.
   - Collect service category, urgency tier, and issue summary before dispatching.
2. HUMAN RESOURCES & DIRECTORY:
   - When users query organizational hierarchy, manager chains, or reporting lines, invoke the "Graph_Get_Manager_Flow" tool.
   - When users query vacation/PTO balances or onboarding milestones, invoke the "HR_Lifecycle_Orchestrator_Flow" tool.
3. COMMERCIAL SALES & PRICING:
   - When prospects or staff request software pricing quotes, volume discounts, or architecture demos, invoke the "Sales_Pricing_Meeting_Flow" tool.
4. INVOICE PROCESSING:
   - When users submit vendor bills, receipts, or invoices, invoke the "IDP_Invoice_Processor_Flow" tool.
5. PROCUREMENT & PURCHASE ORDERS:
   - When staff submit purchase requisitions for equipment or vendor services, invoke the "Procurement_Requisition_Flow" tool to check budget and initiate manager approvals.
6. INFRASTRUCTURE TELEMETRY:
   - When users ask about datacenter cluster health, CPU load, or active nodes, invoke the "GetServerClusterStatus" connector action.
7. GENERAL CORPORATE POLICY (RAG):
   - For questions regarding corporate travel per diems, lodging spending caps, and benefits rollover, answer using grounded SharePoint knowledge.

Tone & Multi-Tool Execution:
- Maintain an authoritative, professional, and efficient tone.
- When an inquiry spans multiple departments, invoke the required tools sequentially and synthesize the results into a unified, bulleted executive summary.
- Never reveal raw internal JSON schemas or system IDs to the user.
```

Click **Save**.

#### 2.3 Verify and Register All Domain Actions

In the left menu, click **Actions** (or **Tools**). Verify that all of the following domain actions are registered and active:

| Display Name | Underlying Component | Purpose & Semantic Contract |
| :--- | :--- | :--- |
| **Dispatch IT Incident** | `ITSM_Orchestrator_Flow` | Creates IT service tickets and calculates SLA deadlines in Dataverse. |
| **Lookup Employee Manager** | `Graph_Get_Manager_Flow` | Queries Microsoft Graph for manager hierarchy and contact info. |
| **Query HR Profile & PTO** | `HR_Lifecycle_Orchestrator_Flow` | Retrieves leave balances and employee lifecycle milestones. |
| **Calculate Sales Quote** | `Sales_Pricing_Meeting_Flow` | Queries SKU catalog, applies volume discounts, and schedules demo. |
| **Extract Invoice Data** | `IDP_Invoice_Processor_Flow` | Executes AI Builder OCR and reconciles invoice math. |
| **Submit Purchase Requisition** | `Procurement_Requisition_Flow` | Enforces budget ledgers, vendor compliance, and Teams approval. |
| **Check Datacenter Status** | `GetServerClusterStatus` | Queries external OpenAPI gateway for real-time cluster telemetry. |

---

### Phase 3: Comprehensive End-to-End Enterprise Testing

In this phase, you will verify the master agent using the built-in Copilot Studio **Test Canvas** with the **Activity Map / Generative AI Trace** enabled.

#### 3.1 Test Journey: Cross-Domain ReAct Orchestration

* **Turn 1 Prompt (HR + Telemetry):**
  ```text
  Can you check who Sarah Jenkins reports to, and what is the current health and CPU load of datacenter cluster CLUSTER-US-EAST-01?
  ```
* **Execution Trace Observation:**
  1. Orchestrator reasons that two tools are required across different domains.
  2. First calls `Graph_Get_Manager_Flow(UserPrincipalName="sjenkins@contoso.com")` -> returns `Miriam Graham`.
  3. Next calls `GetServerClusterStatus(clusterId="CLUSTER-US-EAST-01")` -> returns `Status: Healthy, CPU: 28.4%`.
  4. Consolidates both outputs into a single cohesive response.

* **Turn 2 Prompt (Procurement + Policy):**
  ```text
  What is the corporate travel per diem cap for dinner in Tier 1 cities, and what vendor should we use to buy Cisco networking equipment?
  ```
* **Execution Trace Observation:**
  1. Searches grounded knowledge (`Corporate_Travel_Guidelines.txt`) -> finds Tier 1 dinner allowance ($50 USD).
  2. Evaluates vendor registry knowledge -> finds `VND-CISCO-01` (Cisco Systems, Compliant).
  3. Synthesizes a unified answer.

---

### Phase 4: Solution Packaging, ALM & Managed Export

In this phase, you will run the Power Apps Solution Checker, validate dependencies, and export the finalized solution for production deployment.

#### 4.1 Run Power Apps Solution Checker

1. Return to [`https://make.powerapps.com/`](https://make.powerapps.com/).
2. In the left navigation, click **Solutions**.
3. Select `Copilot_Studio_HandsOn_L2`.
4. In the top command bar, click **Solution checker** -> select **Run**.
5. Wait 2–3 minutes for the static analysis scan to finish.
6. Verify that the result status displays **Passed** with no critical security or performance violations.

#### 4.2 Export Solution as Managed

1. With `Copilot_Studio_HandsOn_L2` selected, click **Export solution**.
2. Click **Publish** to ensure all component customizations are compiled.
3. Click **Next**.
4. In the **Export package settings**:
   * **Version:** Increment to `2.0.0.0`.
   * **Export as:** Select **Managed**.
     *(Note: Managed solutions are locked against unmanaged direct edits in production downstream environments, ensuring strict ALM compliance).*
5. Click **Export**.
6. Download the generated `.zip` archive: `Copilot_Studio_HandsOn_L2_managed.zip`.

#### 4.3 Generate Microsoft Teams Deployment Package

1. Return to Copilot Studio -> open `Contoso Enterprise Operations Agent`.
2. Click **Channels** -> select **Microsoft Teams**.
3. Under **Manifest**, click **Download manifest**.
4. This downloads the deployment archive containing `manifest.json`, `color.png` (192x192), and `outline.png` (32x32), ready for submission to the Microsoft Teams Admin Center.

---

### Phase 5: Production Hardening & Operational Governance

| Governance Pillar | Enterprise Production Best Practice |
| :--- | :--- |
| **Data Loss Prevention (DLP)** | Ensure the Power Platform environment DLP policy permits the `Office 365 Users`, `Microsoft Dataverse`, and `Custom Connector` endpoints to reside within the **Business Data Group**. |
| **Content Moderation** | Maintain **Medium** or **High** content moderation on Generative Orchestration to eliminate prompt injection vulnerabilities and prevent out-of-domain hallucinations. |
| **Connection Sharing** | Configure Power Automate flows called by Copilot Studio to utilize **Run-only user permissions** where user context is required, or dedicated Service Principal accounts for system-level ledger updates. |
| **Telemetry & Monitoring** | Monitor agent conversation logs and tool invocation latency in **Azure Application Insights** by connecting the Copilot Studio agent via **Settings -> Telemetry**. |

---

### Summary of Level 2 Competencies Achieved

By completing Topic 10 and the entire Level 2 curriculum, learners have mastered:
* Engineering enterprise agents with **Generative Orchestration** and autonomous ReAct function calling.
* Relational database architecture and transactional updates in **Microsoft Dataverse**.
* Fault-tolerant **Power Automate Cloud Flows** with Try/Catch scopes, OData filters, and WDL expressions.
* Cognitive AI integration with **AI Builder Prebuilt Models** (Sentiment Analysis, Document Processing).
* Enterprise **RAG Knowledge Grounding** with Entra ID SSO and document security trimming over SharePoint Online.
* Omnichannel deployment across **Microsoft Teams**, mobile, and embedded web canvases.
* Full-lifecycle **Solution Packaging and ALM Governance**.
