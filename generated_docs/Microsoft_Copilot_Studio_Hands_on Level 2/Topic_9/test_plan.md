# Test Plan: Microsoft Copilot Studio Hands-On Course (Level 2)
## Topic 9: Enterprise AI Agent with Plugins & External APIs

---

### 1. Document Control
| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Topic 9 - Enterprise AI Agent with Plugins & External APIs |
| **Course** | Microsoft Copilot Studio Hands-on – Level 2 |
| **Version** | 2.0 |
| **Status** | Approved |

---

### 2. Test Cases & Verification Matrix

#### Test Case TC-09-01: Autonomous Tool Invocation via Generative Orchestration
* **Objective:** Verify user inquiry dynamically triggers `Graph_Get_Manager_Flow` without keyword trigger match.
* **Steps:**
  1. Open Copilot test canvas.
  2. Enter conversational prompt: `Can you tell me who Sarah Jenkins reports to in Engineering?`
* **Expected Result:**
  * Orchestrator inspects tool catalog and autonomously calls `Graph_Get_Manager_Flow`.
  * Bot extracts `sjenkins@contoso.com` and outputs manager name: `Jane Doe (VP of Engineering)`.

#### Test Case TC-09-02: Multi-Turn Parameter Disambiguation
* **Objective:** Verify agent prompts for missing parameter when tool requires `clusterId`.
* **Steps:**
  1. Enter: `Check datacenter cluster health`.
* **Expected Result:**
  * Bot recognizes tool requires `clusterId` and prompts: *"Which cluster ID would you like to check (e.g. CLUSTER-US-EAST)?"*.
