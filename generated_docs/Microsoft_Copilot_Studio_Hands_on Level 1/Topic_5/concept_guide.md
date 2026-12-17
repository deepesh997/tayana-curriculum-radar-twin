# Lesson 5: Leave Request & HR Assistant with Adaptive Cards
## Concept Guide • Topic 5: Leave Request & HR Assistant with Adaptive Cards

---

### Overview

Text-only chatbots often feel sterile and can lead to input mistakes when collecting complex data like dates, quantities, and multi-field forms. **Adaptive Cards** provide an open-standard, JSON-based UI framework that brings rich, interactive visual cards natively into **Microsoft Copilot Studio** and **Microsoft Teams**.

In this module, learners will build an advanced **Leave Request & HR Assistant** that captures employee leave dates using system entities, validates inputs using **Power Fx**, displays an interactive **Adaptive Card** summarizing the request, and triggers a real-time manager approval workflow in Microsoft Teams using Power Automate.

#### Learning Objectives
By the end of this guide, trainees will be able to:
1. **Explain** the Adaptive Card JSON schema structure (Card elements, Containers, Actions).
2. **Author** dynamic Adaptive Cards directly inside Copilot Studio message nodes.
3. **Interpolate** conversation variables into Adaptive Card JSON using Power Fx formulas.
4. **Capture and validate** calendar dates using the `Date and time` system entity.
5. **Connect** the copilot to a Power Automate **Approvals** workflow (`Start and wait for an approval`).
6. **Deliver** actionable interactive notifications to managers in Microsoft Teams.

---

### 1. Adaptive Card Architecture in Copilot Studio

Adaptive Cards are platform-agnostic JSON snippets that adapt to the styling and themes of the host client (e.g. Microsoft Teams, Web, Outlook):

```mermaid
graph TD
    JSON["Adaptive Card JSON Payload"] --> HostClient["Client Rendering Engine (e.g. Teams / Web)"]
    HostClient --> UI["Rendered Native Visual Card"]
    
    subgraph CardStructure["Card Anatomical Elements"]
        Header["TextBlock: '🌴 Annual Leave Request'"]
        FactSet["FactSet: Employee Name, Dates, Total Days"]
        Image["Image / Badge: Status Icon"]
        ActionSet["Action.Submit: 'Confirm & Submit to Manager'"]
    end
    
    JSON --- CardStructure
```

---

### 2. Binding Variables with Power Fx

In Copilot Studio's unified canvas, Adaptive Cards support dynamic variable interpolation via **Power Fx**:
* Plain JSON: `"text": "Hello User"`
* Dynamic Power Fx Binding: `"text": "Hello " & Topic.varEmployeeName`
* Date Calculation: You can compute date differences or format dates cleanly before injecting them into the card:
  ```powerfx
  DateDiff(Topic.varStartDate, Topic.varEndDate, TimeUnit.Days) + 1
  ```

---

### 3. Human-in-the-Loop Approval Workflow

Employee leave requests require human managerial authorization. Copilot Studio pairs with the **Power Automate Approvals** connector to establish a seamless Human-in-the-Loop (HITL) loop:

```mermaid
sequenceDiagram
    autonumber
    actor Employee as Employee
    participant Copilot as Copilot Studio
    participant Flow as Power Automate
    actor Manager as Manager (in Teams)

    Employee->>Copilot: "I want to request leave from Oct 12 to Oct 16"
    Copilot->>Copilot: Validates dates (End Date >= Start Date)
    Copilot->>Employee: Displays Adaptive Card summary for confirmation
    Employee->>Copilot: Clicks "Submit Request"
    Copilot->>Flow: Calls flow: EmployeeEmail, Dates, Reason
    Flow->>Manager: Sends actionable approval card in Microsoft Teams
    Note over Manager: Manager clicks "Approve" & enters comment
    Manager-->>Flow: Approval outcome: "Approved"
    Flow-->>Copilot: Returns: { ApprovalStatus: "Approved", ManagerComments: "Enjoy!" }
    Copilot->>Employee: "🎉 Great news! Your manager approved your leave."
```

---

### 4. Handling Input Validation with Power Fx

A common pitfall in conversational design is accepting illogical date inputs (e.g. End Date occurring *before* Start Date, or dates in the past).
* In Copilot Studio, condition nodes can evaluate Power Fx boolean expressions:
  ```powerfx
  Topic.varEndDate >= Topic.varStartDate
  ```
* If false, the conversation branches to an error message: *"Your end date cannot be earlier than your start date. Please re-enter your dates."*

---

### 5. Portfolio Showcase Value

Adding this project to your professional portfolio demonstrates:
* Advanced UI design using Microsoft Adaptive Cards for rich, interactive user experiences.
* Integration with enterprise Human-in-the-Loop approval systems in Microsoft Teams.
* Data validation and mathematical date calculations using Power Fx formulas.
