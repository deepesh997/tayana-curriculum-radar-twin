# Test Plan: Microsoft Copilot Studio Hands-On Course (Level 2)
## Topic 10: Enterprise Agentic AI Capstone Solution

---

### 1. Document Control
| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Topic 10 - Enterprise Agentic AI Capstone Solution |
| **Course** | Microsoft Copilot Studio Hands-on – Level 2 |
| **Version** | 2.0 |
| **Status** | Approved |

---

### 2. Test Cases & Verification Matrix

#### Test Case TC-10-01: Cross-Domain Intent Switching
* **Objective:** Verify user can execute IT request, then query HR PTO, then check procurement budget in a continuous conversation.
* **Steps:**
  1. Open Master Agent in Teams.
  2. Input 1: `I need to report my monitor is broken` -> Verify ITSM flow triggers.
  3. Input 2: `Also, how many vacation days do I have left?` -> Verify HR flow triggers without context loss.
  4. Input 3: `What is the remaining IT budget for cost center CC-1010?` -> Verify Procurement flow triggers.
* **Expected Result:**
  * Master Orchestrator smoothly routes each conversational turn to the correct domain tool.

#### Test Case TC-10-02: Policy RAG Fallback Execution
* **Objective:** Verify asking an unstructured corporate policy question retrieves grounded SharePoint answer.
* **Steps:**
  1. Ask: `What is the maximum allowed lodging reimbursement for Chicago?`
* **Expected Result:**
  * Generative answer returns citation from corporate travel handbook.

#### Test Case TC-10-03: Solution Integrity & Export Verification
* **Objective:** Verify solution passes Power Platform Solution Checker with zero blocking errors.
* **Steps:**
  1. In Power Apps, run **Solution checker** on `Copilot_Studio_HandsOn_L2`.
* **Expected Result:**
  * Zero critical errors; clean export as Managed Solution.
