# Implementation Plan: Microsoft Copilot Studio Hands-On Course (Level 2)
## Topic 9: Enterprise AI Agent with Plugins & External APIs (Step-by-Step Guide)

This comprehensive, step-by-step implementation guide walks you through designing, building, configuring, and verifying an **Autonomous Enterprise AI Agent** in **Microsoft Copilot Studio**. 

Rather than relying on static trigger phrases and rigid dialog trees, you will configure **Generative Orchestration** powered by the **ReAct (Reason + Act)** loop. Your agent will dynamically inspect a catalog of tools, autonomously decide which tool to invoke based on natural language user queries, extract parameters, and synthesize multi-source enterprise answers.

You will integrate two enterprise tools:
1. **External OpenAPI Custom Connector**: Telemetry microservice API (`Contoso_Enterprise_Utility_Connector`) that queries real-time datacenter cluster health, CPU load, and active node counts.
2. **Microsoft Graph & Directory Plugin Flow**: Power Automate instant cloud flow (`Graph_Get_Manager_Flow`) leveraging the Office 365 Users connector to retrieve organizational hierarchy, manager contacts, and job roles.

---

### Architecture & Orchestration Flow

```mermaid
sequenceDiagram
    autonumber
    actor User as Enterprise Employee
    participant Copilot as Copilot Studio (Generative Orchestration)
    participant Flow as Power Automate (Graph_Get_Manager_Flow)
    participant O365 as Office 365 Users / MS Graph
    participant Connector as Custom Connector (Contoso Utility API)
    participant Telemetry as Datacenter Telemetry Service

    User->>Copilot: "Who is Adele Vance's manager and is datacenter cluster CLUSTER-US-EAST-01 healthy?"
    Note over Copilot: ReAct Step 1: Reason<br/>Identify intent 1: Lookup manager for Adele Vance.<br/>Tool Match: "Lookup Employee Manager"
    Copilot->>Flow: Invoke Graph_Get_Manager_Flow(UserPrincipalName="adelev@contoso.com")
    Flow->>O365: Get Manager (V2)
    O365-->>Flow: { displayName: "Miriam Graham", mail: "miriamg@contoso.com", jobTitle: "Director" }
    Flow-->>Copilot: { ManagerName: "Miriam Graham", ManagerEmail: "miriamg@contoso.com", ... }
    
    Note over Copilot: ReAct Step 2: Reason<br/>Identify intent 2: Check datacenter cluster health.<br/>Tool Match: "Check Datacenter Cluster Status"
    Copilot->>Connector: Invoke GetServerClusterStatus(clusterId="CLUSTER-US-EAST-01")
    Connector->>Telemetry: GET /api/telemetry/status?clusterId=CLUSTER-US-EAST-01
    Telemetry-->>Connector: { status: "Healthy", cpuLoadPct: 28.4, activeNodes: 12 }
    Connector-->>Copilot: Telemetry Payload
    
    Note over Copilot: ReAct Step 3: Synthesize<br/>Combine directory data & telemetry data into a professional response
    Copilot->>User: "Adele Vance reports to Miriam Graham (Director of IT, miriamg@contoso.com). Datacenter cluster CLUSTER-US-EAST-01 is currently Healthy with 28.4% CPU load and 12 active nodes."
```

---

### Prerequisites & Lab Environment Checklist

Before beginning this module, verify that you have:
* Access to **Microsoft Copilot Studio** (`https://copilotstudio.microsoft.com/`) with an active trial or developer license.
* Access to **Power Apps / Power Automate** (`https://make.powerapps.com/`).
* The course solution `Copilot_Studio_HandsOn_L2` created in your dedicated training environment.
* Appropriate permissions for the **Office 365 Users** connector in your Microsoft 365 tenant (standard user profile read access).
* A text editor (Visual Studio Code, Notepad++, or browser) to inspect and save JSON definitions.

---

### Phase 1: Build Custom OpenAPI Tool Specification & Connector

In this phase, you will define an OpenAPI 3.0 specification for an external REST API and register it as a Custom Connector in your Power Platform solution.

#### 1.1 Author the OpenAPI 3.0 JSON Definition

Power Platform Custom Connectors and Copilot Studio require strict OpenAPI conventions:
* A valid `servers` object with a base URL.
* A clear `operationId` (Copilot Studio uses this as the unique action identifier).
* Comprehensive `summary` and `description` tags (the Generative Orchestrator uses these to decide *when* and *why* to call the tool).
* Explicit parameter schemas with descriptions.

1. On your workstation, create a new file named `contoso_telemetry_openapi.json` (or use the template located in `sample_data/contoso_telemetry_openapi.json`).
2. Paste the following specification:

```json
{
  "openapi": "3.0.1",
  "info": {
    "title": "Contoso Enterprise Utility API",
    "description": "Enterprise telemetry and operational health microservice for Contoso datacenter infrastructure.",
    "version": "1.0.0"
  },
  "servers": [
    {
      "url": "https://api.contoso-telemetry.com",
      "description": "Production Contoso Datacenter Telemetry Gateway"
    }
  ],
  "paths": {
    "/api/telemetry/status": {
      "get": {
        "summary": "GetServerClusterStatus",
        "description": "Retrieves real-time operational health, CPU load percentage, active node count, and region for an enterprise datacenter cluster by its cluster ID.",
        "operationId": "GetServerClusterStatus",
        "parameters": [
          {
            "name": "clusterId",
            "in": "query",
            "required": true,
            "description": "The alphanumeric identifier of the datacenter cluster (e.g., CLUSTER-US-EAST-01, CLUSTER-EU-WEST-02).",
            "schema": {
              "type": "string"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "Successful retrieval of cluster operational metrics.",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "clusterId": {
                      "type": "string",
                      "description": "The queried cluster identifier."
                    },
                    "status": {
                      "type": "string",
                      "description": "Current health status: Healthy, Degraded, or Critical."
                    },
                    "cpuLoadPct": {
                      "type": "number",
                      "description": "Current average CPU utilization percentage (0 to 100)."
                    },
                    "activeNodes": {
                      "type": "integer",
                      "description": "Number of healthy online server nodes currently active in the cluster."
                    },
                    "datacenterLocation": {
                      "type": "string",
                      "description": "Geographic datacenter region hosting the cluster."
                    },
                    "lastCheckedUtc": {
                      "type": "string",
                      "description": "ISO 8601 UTC timestamp of the telemetry reading."
                    }
                  }
                }
              }
            }
          },
          "404": {
            "description": "Cluster ID not found in inventory."
          },
          "500": {
            "description": "Internal server telemetry service error."
          }
        }
      }
    }
  }
}
```

3. Save the file to your local computer.

#### 1.2 Import as Solution Custom Connector in Power Apps

To ensure Application Lifecycle Management (ALM) compliance, you must create the Custom Connector *inside* your solution.

1. Open a browser and navigate to the Power Apps maker portal: [`https://make.powerapps.com/`](https://make.powerapps.com/).
2. In the top-right environment picker, verify you are in your assigned course sandbox.
3. In the left navigation, click **Solutions** and open `Copilot_Studio_HandsOn_L2`.
4. Click **+ New** from the command bar -> select **Automation** -> **Custom connector** -> **Import an OpenAPI file**.
5. Configure the import modal:
   * **Connector name:** `Contoso_Enterprise_Utility_Connector`
   * **OpenAPI file:** Click **Import** and select the `contoso_telemetry_openapi.json` file you created in Step 1.1.
   * Click **Continue**.

#### 1.3 Step-by-Step Custom Connector Wizard Configuration

The Custom Connector editor opens with a 4-step wizard at the top:

1. **Step 1: General Information**
   * **Scheme:** Ensure `HTTPS` is selected.
   * **Host:** Verify `api.contoso-telemetry.com`.
   * **Base URL:** Verify `/`.
   * **Description:** Ensure the description reflects the microservice telemetry capabilities.

2. **Step 2: Security**
   * Under **Authentication type**, select **No authentication** (for this lab exercise/mock telemetry gateway).
   * *(Note: In production enterprise environments, this would be configured with API Key or OAuth 2.0 Azure AD / Entra ID).*

3. **Step 3: Definition**
   * Under the **Actions** list on the left, click **GetServerClusterStatus**.
   * Review the metadata:
     * **General:**
       * **Summary:** `GetServerClusterStatus`
       * **Description:** `Retrieves real-time operational health, CPU load percentage, active node count, and region for an enterprise datacenter cluster by its cluster ID.`
       * **Operation ID:** `GetServerClusterStatus`
       * **Visibility:** Set to `important` (this ensures Copilot Studio prioritizes this operation).
     * **Request:**
       * Click the `clusterId` parameter box -> click **Edit**.
       * Ensure **Required** is set to `Yes`.
       * Ensure **Type** is `string`.
       * Verify the **Description** explains sample formats (e.g., `CLUSTER-US-EAST-01`).
       * Click the back arrow `<-` to return to the Definition overview.
     * **Response:**
       * Click `200` response. Verify the default payload schema has properties: `clusterId`, `status`, `cpuLoadPct`, `activeNodes`, `datacenterLocation`, `lastCheckedUtc`.

4. **Step 4: Create and Test Connector**
   * At the top of the screen, click **✓ Create connector** (or **Update connector**). Wait for the green notification confirming creation.
   * Navigate to the **5. Test** tab:
     * Under **Connections**, click **+ New connection**. A new browser tab opens; click **Create** to establish the unauthenticated connection instance.
     * Return to the Custom Connector wizard tab and refresh the connection picker.
     * Select your newly created connection.
     * In the **GetServerClusterStatus** test section, enter `clusterId`: `CLUSTER-US-EAST-01`.
     * *(Note: If testing against a live mock gateway such as Beeceptor or mock server, click **Test operation** to verify a 200 OK payload. If using the placeholder domain, verify the request parameters construct accurately).*
   * Click **Close** to return to the solution explorer.
   * Verify that `Contoso_Enterprise_Utility_Connector` appears in the solution components list.

---

### Phase 2: Build Microsoft Graph Directory Plugin Flow

In this phase, you will build an Instant Cloud Flow in Power Automate that interacts with the Microsoft Graph ecosystem via the **Office 365 Users** connector to look up an employee's organizational manager.

#### 2.1 Create the Instant Cloud Flow in the Solution

1. In [`https://make.powerapps.com/`](https://make.powerapps.com/), inside solution `Copilot_Studio_HandsOn_L2`:
2. Click **+ New** -> **Automation** -> **Cloud flow** -> **Instant**.
3. In the flow creation dialog:
   * **Flow name:** `Graph_Get_Manager_Flow`
   * Under **Choose how to trigger this flow**, search for `Copilot Studio` or `Power Virtual Agents`.
   * Select **When Copilot Studio calls a flow** (or **When Power Virtual Agents calls a flow**).
   * Click **Create**.

#### 2.2 Configure Trigger Inputs

1. Click on the trigger card: **When Copilot Studio calls a flow**.
2. Click **+ Add an input**.
3. Select **Text**.
4. Configure the input field:
   * **Input Name:** `UserPrincipalName`
   * **Description / Helper text:** `Corporate email address or User Principal Name (UPN) of the employee whose manager is being queried (e.g., alexw@contoso.com).`

#### 2.3 Add Office 365 Users Action (`Get manager (V2)`)

1. Click **+** (Insert action) below the trigger card -> search for **Office 365 Users**.
2. In the actions list, select **Get manager (V2)**.
3. If prompted to create a connection, ensure your organizational M365 account is connected.
4. In the **User (UPN)** field:
   * Click the input box -> click the **Dynamic Content** icon (lightning bolt).
   * Select `UserPrincipalName` from the trigger outputs.
   * *(Expression equivalent: `triggerBody()?['UserPrincipalName']`)*.

#### 2.4 Add Enterprise Error Handling (Graceful Null Fallback)

In enterprise directories, high-level executives (e.g., the CEO) or external guest accounts do not have a manager. Without handling this, the flow would fail with an HTTP 404 error.

1. Click **+** -> **Add an action** -> select **Scope** (Control). Rename it to `Scope - Directory Lookup`.
2. Move the **Get manager (V2)** card inside this Scope.
3. Below the Scope, click **+** -> search for **Compose** (Data Operation).
4. Rename the Compose action to `Compose_ManagerName`.
5. In the **Inputs** field, switch to the **Expression (fx)** tab and enter:
   ```text
   if(empty(body('Get_manager_(V2)')?['displayName']), 'No direct manager on record', body('Get_manager_(V2)')?['displayName'])
   ```
   Click **Add**.
6. Repeat for `Compose_ManagerEmail`:
   ```text
   if(empty(body('Get_manager_(V2)')?['mail']), 'N/A', body('Get_manager_(V2)')?['mail'])
   ```
7. Repeat for `Compose_ManagerJobTitle`:
   ```text
   if(empty(body('Get_manager_(V2)')?['jobTitle']), 'Standard Employee / Unassigned', body('Get_manager_(V2)')?['jobTitle'])
   ```

#### 2.5 Configure the Return Values Action

1. Click on the terminal card: **Return value(s) to Copilot Studio** (or **Respond to Power Virtual Agents**).
2. Click **+ Add an output** to define 5 structured output properties:

| Output Type | Output Parameter Name | Dynamic Content / Expression Value |
| :--- | :--- | :--- |
| **Text** | `ManagerName` | `outputs('Compose_ManagerName')` *(or `body('Get_manager_(V2)')?['displayName']`)* |
| **Text** | `ManagerEmail` | `outputs('Compose_ManagerEmail')` *(or `body('Get_manager_(V2)')?['mail']`)* |
| **Text** | `ManagerJobTitle` | `outputs('Compose_ManagerJobTitle')` *(or `body('Get_manager_(V2)')?['jobTitle']`)* |
| **Text** | `ManagerDepartment` | `coalesce(body('Get_manager_(V2)')?['department'], 'General Corporate')` |
| **Text** | `LookupStatus` | `"Success"` |

3. Review the complete flow logic:
   ```text
   [Trigger: When Copilot Studio calls a flow]
       │ (Input: UserPrincipalName)
       ▼
   [Action: Get manager (V2)]
       │ (User: triggerBody()?['UserPrincipalName'])
       ▼
   [Compose Fallbacks: Name, Email, Job Title]
       ▼
   [Terminal: Return value(s) to Copilot Studio]
       (Outputs: ManagerName, ManagerEmail, ManagerJobTitle, ManagerDepartment, LookupStatus)
   ```
4. Click **Save** in the top-right corner.
5. Verify the flow saves with 0 errors and 0 warnings.
6. Return to the flow details page and ensure the status is set to **On**.

---

### Phase 3: Register Actions & Configure Generative Orchestration in Copilot Studio

In this phase, you will transition your Copilot Studio agent from rigid topic trigger matching to an autonomous ReAct reasoning engine.

#### 3.1 Enable Generative Orchestration Mode

1. Open the Copilot Studio portal: [`https://copilotstudio.microsoft.com/`](https://copilotstudio.microsoft.com/).
2. Select your environment from the top-right menu.
3. Open your course agent: `Contoso Enterprise Operations Agent` (or create a new agent named `Contoso Enterprise Agent L2`).
4. In the top navigation bar, click **Settings** (gear icon) -> select **Generative AI**.
5. Locate the section: **How should your agent decide how to respond?**
6. Change the selection from:
   * ❌ *Classic (use topics with trigger phrases)*
   * to:
   * ✅ **Generative (dynamic tool selection)**
7. Under **Content moderation**, select **Medium**.
8. Click **Save** at the top.

> [!IMPORTANT]
> When Generative Orchestration is active, the agent uses an LLM reasoning loop to evaluate every user input against the **Descriptions** of all registered Actions, Tools, and Topics. Precise, unambiguous descriptions are critical for tool selection.

#### 3.2 Author Agent Instructions (System Prompt)

1. In Copilot Studio, click **Overview** from the left navigation.
2. Under the **Instructions** (System Prompt) multi-line text area, enter:

```text
You are the Contoso Enterprise Autonomous Operations Agent.
Your role is to assist corporate staff with organizational directory inquiries and technical infrastructure telemetry.

Guidelines:
1. When a user asks about organizational structure, reporting lines, who manages an employee, or coworker supervisors, invoke the "Lookup Employee Manager" tool.
   - If the user provides a first and last name, attempt to resolve or ask for their corporate email/UPN if ambiguous.
2. When a user asks about datacenter status, server health, CPU load, or active nodes, invoke the "Check Datacenter Cluster Status" tool.
   - If the cluster ID is missing from their query, explicitly ask the user for the cluster ID (e.g., CLUSTER-US-EAST-01).
3. If a user asks a combined multi-step question, invoke the tools sequentially and synthesize the final answer into a clear, unified executive summary.
4. Maintain a professional, concise, and helpful tone at all times.
```

3. Click **Save**.

#### 3.3 Register Plugin Action 1: Power Automate Directory Flow

Now you will register the `Graph_Get_Manager_Flow` as an action tool in Copilot Studio's plugin catalog.

1. In the left navigation menu, click **Actions** (in some interface versions labeled as **Tools** or **Plugins**).
2. Click **+ Add an action**.
3. In the action selection modal:
   * Click the **Flow** tab.
   * Search for and select: `Graph_Get_Manager_Flow`.
   * Click **Next**.
4. Configure the **Action Details**:
   * **Display name:** `Lookup Employee Manager`
   * **Description:** (This is the critical semantic contract for the LLM)
     ```text
     Retrieves organizational hierarchy, direct manager contact information, email, and job title for any corporate employee using their corporate User Principal Name (UPN) or email. Use whenever the user asks who someone reports to, who their manager is, or needs supervisor details.
     ```
5. Configure **Inputs** (`UserPrincipalName`):
   * Click on `UserPrincipalName`.
   * **How will the agent fill this input?:** Select **Dynamically fill with the best value**.
   * **Description for the model:**
     ```text
     The corporate email address or User Principal Name (UPN) of the employee (e.g., alexw@contoso.com, adelev@contoso.com). Extract this from the user's message or context.
     ```
6. Configure **Outputs**:
   * Verify all 5 outputs are listed: `ManagerName`, `ManagerEmail`, `ManagerJobTitle`, `ManagerDepartment`, `LookupStatus`.
   * Ensure **Respond to the user** is set to: **Let the agent dynamically generate a response using these outputs**.
7. Click **Finish** / **Save**.

#### 3.4 Register Plugin Action 2: OpenAPI Custom Connector (`GetServerClusterStatus`)

Now register the Custom Connector operation that you imported in Phase 1.

1. Inside **Actions**, click **+ Add an action**.
2. In the action selection modal:
   * Click the **Connector** tab (or **Custom** tab).
   * Select `Contoso_Enterprise_Utility_Connector`.
   * Under available operations, select `GetServerClusterStatus`.
   * Click **Next**.
3. Configure the **Action Details**:
   * **Display name:** `Check Datacenter Cluster Status`
   * **Description:**
     ```text
     Queries real-time telemetry, operational status (Healthy/Degraded/Critical), CPU utilization percentage, and active node counts for enterprise datacenter clusters. Use when users ask about server health, datacenter uptime, or cluster CPU load.
     ```
4. Configure **Inputs** (`clusterId`):
   * Click on `clusterId`.
   * **How will the agent fill this input?:** Select **Dynamically fill with the best value**.
   * **Description for the model:**
     ```text
     The unique identifier of the server cluster (e.g., CLUSTER-US-EAST-01, CLUSTER-EU-WEST-02). If the user does not specify a cluster ID, ask them to provide one.
     ```
5. Configure **Outputs**:
   * Verify outputs: `status`, `cpuLoadPct`, `activeNodes`, `datacenterLocation`, `lastCheckedUtc`.
   * Ensure the agent is permitted to dynamically summarize the response.
6. Click **Finish** / **Save**.

---

### Phase 4: Hands-On Testing & ReAct Reasoning Verification

In this phase, you will use the built-in Copilot Studio **Test Canvas** and **Activity Map / Trace** to watch the ReAct reasoning loop in real time.

#### 4.1 Access the Test Canvas with Tracing Enabled

1. In Copilot Studio, locate the **Test your agent** panel on the right side of the screen.
2. At the top of the test panel, click the three dots `...` or settings icon and ensure **Track between topics / Activity map** is toggled **ON**.
3. Look for the **Generative AI** trace pill/badge when responses are generated.

#### 4.2 Test Scenario 1: Autonomous Single-Action Invocation (Graph Directory Flow)

* **Objective:** Verify the agent calls `Graph_Get_Manager_Flow` without any pre-configured trigger phrases.
* **Input Prompt:**
  ```text
  Can you check who Adele Vance reports to? Her email is adelev@contoso.com.
  ```
* **Execution Observation:**
  1. Open the **Generative AI Trace** panel under the agent's response.
  2. Notice the LLM reasoning sequence:
     * *Intent matched:* Retrieve employee manager.
     * *Tool selected:* `Lookup Employee Manager`.
     * *Parameters extracted:* `UserPrincipalName = "adelev@contoso.com"`.
     * *Action execution:* Flow invoked successfully.
  3. **Expected Output:**
     > "Adele Vance reports to Miriam Graham, who serves as the Director of IT (Email: miriamg@contoso.com)."

#### 4.3 Test Scenario 2: Multi-Turn Parameter Disambiguation (Slot Filling)

* **Objective:** Verify that the agent detects missing required parameters and autonomously prompts the user to supply them.
* **Step 1 Input:**
  ```text
  Can you check datacenter cluster health?
  ```
* **Expected Agent Clarification:**
  > "Certainly! Please provide the Cluster ID you would like me to check (for example, CLUSTER-US-EAST-01)."
* **Step 2 Input:**
  ```text
  Check cluster CLUSTER-US-EAST-01
  ```
* **Execution Observation:**
  1. The agent captures `CLUSTER-US-EAST-01` into the `clusterId` slot.
  2. The agent executes `GetServerClusterStatus`.
  3. **Expected Output:**
     > "Datacenter cluster CLUSTER-US-EAST-01 is currently Healthy with an average CPU load of 28.4% across 12 active online nodes in US East."

#### 4.4 Test Scenario 3: Complex Multi-Step ReAct Tool Chaining

* **Objective:** Verify the orchestrator can execute multiple tools in a single user turn and merge the results into a cohesive synthesis.
* **Input Prompt:**
  ```text
  I need an update on two things: who is Alex Wilber's manager (alexw@contoso.com), and what is the current CPU load on datacenter cluster CLUSTER-EU-WEST-02?
  ```
* **Execution Trace:**
  1. **Reasoning Loop 1:** The orchestrator determines it needs `Graph_Get_Manager_Flow` for `alexw@contoso.com`.
  2. **Action 1:** Invokes `Graph_Get_Manager_Flow`.
  3. **Reasoning Loop 2:** The orchestrator processes manager data and determines it still needs cluster telemetry for `CLUSTER-EU-WEST-02`.
  4. **Action 2:** Invokes `GetServerClusterStatus` with `clusterId = CLUSTER-EU-WEST-02`.
  5. **Final Synthesis:**
     > "Here is your operational update:
     > 1. **Alex Wilber's Manager:** Alex reports to Megan Bowen (VP of Operations, meganb@contoso.com).
     > 2. **Datacenter Telemetry:** Cluster CLUSTER-EU-WEST-02 is operating normally with a CPU load of approximately 34.2% across 8 active nodes."

---

### Phase 5: Production Hardening, Security & Troubleshooting

#### 5.1 Troubleshooting Reference Matrix

| Symptom / Error | Root Cause | Exact Resolution |
| :--- | :--- | :--- |
| **Custom connector import fails: "Host is missing" or "Path missing"** | The OpenAPI JSON lacks a `servers` block or valid URLs. | Ensure your OpenAPI 3.0 file has a top-level `"servers": [{ "url": "https://api.contoso-telemetry.com" }]` array. |
| **Custom connector import fails: Missing `operationId`** | The operation lacks a unique function ID. | In the OpenAPI path definition under `get`, ensure `"operationId": "GetServerClusterStatus"` is present before importing. |
| **Agent ignores tool and provides a generic conversational response** | Action description is too vague or ambiguous for the LLM. | Edit the Action in Copilot Studio. Expand the **Description** to explicitly specify the keywords, scenarios, and data fields handled by the action. |
| **Agent prompts user for input even though user provided it** | Input parameter description is unclear, or slot filling is set to static. | Open Action Settings -> Inputs -> ensure **How will the agent fill this input?** is set to **Dynamically fill with the best value**, and provide clear parameter descriptions. |
| **Flow fails with HTTP 404 in "Get manager (V2)"** | User email does not exist in tenant Entra ID, or user has no manager. | Implement the **Scope** and `empty()` / `coalesce()` fallback logic outlined in Step 2.4. |
| **"Authentication required" error in Test Canvas** | Missing connection consent in the maker session. | In the Test canvas, click **Connect** / **Sign in** when prompted to authorize the Office 365 Users connection. |

#### 5.2 End-User Authentication & Security Boundaries

When deploying this agent to Microsoft Teams or web channels:
1. **Agent Authentication:** In Copilot Studio -> **Settings** -> **Security** -> **Authentication**, select:
   * **Authenticate manually (for Teams and custom web)**: Enforces Azure Entra ID Single Sign-On (SSO).
2. **Delegated Connection Sharing:**
   * For the `Office 365 Users` flow action: By default, the flow runs under the **Run-only user's connection** or **Author connection**. For enterprise security, configure the flow run-only settings to use the authenticated user's delegated identity so users can only view organizational data they are authorized to access.
3. **OpenAPI Gateway Protection:**
   * In production, protect the external custom connector using an **API Key (Header)** or **OAuth 2.0 Client Credentials** registered in Azure API Management (APIM).

---

### Phase 6: ALM & Solution Check-In

1. Return to [`https://make.powerapps.com/`](https://make.powerapps.com/).
2. Open solution `Copilot_Studio_HandsOn_L2`.
3. Verify that all components for Topic 9 are present:
   * **Custom Connector:** `Contoso_Enterprise_Utility_Connector`
   * **Cloud Flow:** `Graph_Get_Manager_Flow`
   * **Copilot Studio Agent / Subcomponents:** Updated with Actions and Generative Orchestration enabled.
4. Click **Publish all customizations**.
5. Your enterprise AI agent with plugins and external API capabilities is now complete and ready for solution export.
