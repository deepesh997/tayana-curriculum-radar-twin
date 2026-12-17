# Adaptive Cards & Rich Responses – Overview

## Lesson Overview

In this lesson, you will master **Adaptive Cards** and **Rich Interactive Responses** in Microsoft Copilot Studio. While text-based conversational turns are effective for simple question-and-answer interactions, complex enterprise workflows demand rich visual user interfaces: multi-field data entry forms, interactive approval buttons, tabular data grids, image carousels, and visual error/success state banners.

You will explore the open **Adaptive Cards specification** (v1.5+), learn how to bind live conversational variables dynamically using Power Fx formulas, construct interactive **Data Input Forms** (`Input.Text`, `Input.ChoiceSet`, `Input.Date`, `Input.Toggle`), enforce **Client-Side Form Validation**, implement interactive **Approval Cards** with live comments, structure complex data using `FactSet`, `ColumnSet`, and `Container` layouts, and design resilient visual feedback loops for **Error and Success States**.

## Learning Objectives

By the end of this lesson, you will be able to:

- **Author and debug** dynamic Adaptive Card JSON templates natively within the Copilot Studio node canvas.
- **Bind** live Topic, Global, and System variables into Adaptive Card elements using Power Fx interpolation.
- **Build** interactive multi-field forms that capture user input and pass submitted values directly into topic variables.
- **Enforce** client-side card validation rules—including mandatory fields (`isRequired`), regex constraints, and error messages.
- **Design** high-impact **Confirmation UI patterns** for destructive and financial actions.
- **Implement** actionable **Approval Cards** directly within Microsoft Teams and web chat.
- **Structure** complex relational data using `ColumnSet`, `FactSet`, and `Image` layouts with visual status badges (Success, Warning, Error).

## Prerequisites

Learners should complete **Topic 1: Introduction to Microsoft Copilot Studio**, **Topic 3: Topics, Triggers & Conversation Design**, and **Topic 5: Variables, Entities & Power Fx**.

---

## 1. Introduction & Enterprise Context

Imagine asking an employee to input a travel reimbursement request by answering 8 consecutive chatbot questions: *"What is your name?"*, *"What was the flight cost?"*, *"What was the hotel cost?"*, *"What was the departure date?"*, and so on. This creates severe conversational fatigue and high abandonment rates.

Adaptive Cards solve this by rendering a single, beautiful visual form right inside Microsoft Teams, Web Chat, or Power Pages. The employee fills out the fields, attaches comments, and clicks **Submit**. The entire record is validated client-side and returned to the agent in a single turn.

---

## 2. Core Concept & Architectural Deep-Dive

### Adaptive Card Data Flow & Form Submission Lifecycle

```
┌─────────────────────────────────────────────────────────────────────────────────────────┐
│                               ADAPTIVE CARD SUBMISSION FLOW                             │
├─────────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                         │
│  ┌───────────────────────────────────────────────────────────────────────────────────┐  │
│  │ 1. COPILOT STUDIO CANVAS (Card Authoring & Variable Binding)                      │  │
│  │    • Adaptive Card JSON template defined in Message or Question node.             │  │
│  │    • Power Fx binds variables: `{Topic.OrderNumber}`, `{User.DisplayName}`.       │  │
│  └─────────────────────────────────────────┬─────────────────────────────────────────┘  │
│                                            │ Rendered JSON Payload                      │
│                                            ▼                                            │
│  ┌───────────────────────────────────────────────────────────────────────────────────┐  │
│  │ 2. HOST CHANNEL CLIENT (Microsoft Teams / Webchat / Power Pages)                  │  │
│  │    • Client engine parses JSON into native visual UI widgets.                     │  │
│  │    • User enters data: `Input.Text`, `Input.ChoiceSet`, `Input.Date`.             │  │
│  │    • Client enforces `isRequired: true` and regex validation locally.             │  │
│  │    • User clicks `Action.Submit`.                                                 │  │
│  └─────────────────────────────────────────┬─────────────────────────────────────────┘  │
│                                            │ Submit Action Payload                      │
│                                            ▼                                            │
│  ┌───────────────────────────────────────────────────────────────────────────────────┐  │
│  │ 3. COPILOT STUDIO RESPONSE HANDLER                                                │  │
│  │    • Submitted values mapped directly to Topic variables (`Topic.SubmittedForm`). │  │
│  │    • Continues downstream execution to Power Automate / Dataverse CRUD.           │  │
│  └───────────────────────────────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────────────────────────────┘
```

---

## 3. Key Components & UI Layout Elements

### 1. Displaying Structured Data & Card Layouts

```
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                              ADAPTIVE CARD UI LAYOUTS                                  │
├─────────────────────────┬────────────────────────────┬─────────────────────────────────┤
│ Element Type            │ Visual Presentation        │ Enterprise Use Case             │
├─────────────────────────┼────────────────────────────┼─────────────────────────────────┤
│ `TextBlock`             │ Formatted text (Bold,      │ Headers, body text, bullet lists│
│                         │ Color, Size, Subtitle)     │ with markdown support.          │
├─────────────────────────┼────────────────────────────┼─────────────────────────────────┤
│ `FactSet`               │ Two-column Title/Value     │ Ticket metadata, Order summaries│
│                         │ key-value pairs            │ (e.g., Status: In Progress).    │
├─────────────────────────┼────────────────────────────┼─────────────────────────────────┤
│ `ColumnSet` / `Column`  │ Multi-column responsive    │ Side-by-side product cards,     │
│                         │ grid layouts               │ user avatars next to details.   │
├─────────────────────────┼────────────────────────────┼─────────────────────────────────┤
│ `Container`             │ Grouped visual card box    │ Status alert boxes with colored │
│                         │ (Style: default/accent/good│ backgrounds (Success, Warning). │
└─────────────────────────┴────────────────────────────┴─────────────────────────────────┘
```

---

### 2. Interactive Form Inputs & Client-Side Validation

```json
{
  "type": "AdaptiveCard",
  "version": "1.5",
  "body": [
    {
      "type": "TextBlock",
      "text": "Submit Support Request",
      "weight": "Bolder",
      "size": "Large"
    },
    {
      "type": "Input.Text",
      "id": "inputTicketTitle",
      "label": "Issue Summary",
      "placeholder": "e.g., Cannot connect to VPN",
      "isRequired": true,
      "errorMessage": "Issue summary is mandatory."
    },
    {
      "type": "Input.ChoiceSet",
      "id": "inputUrgency",
      "label": "Urgency Level",
      "style": "compact",
      "isRequired": true,
      "choices": [
        { "title": "Low - Minor inconvenience", "value": "Low" },
        { "title": "Medium - Normal priority", "value": "Medium" },
        { "title": "High - Work blocked", "value": "High" }
      ]
    },
    {
      "type": "Input.Date",
      "id": "inputRequiredBy",
      "label": "Required Resolution Date",
      "isRequired": false
    },
    {
      "type": "Input.Text",
      "id": "inputAssetTag",
      "label": "Asset Tag ID",
      "placeholder": "AST-12345",
      "regex": "^AST-[0-9]{5}$",
      "errorMessage": "Format must be AST-XXXXX (e.g., AST-84920)"
    }
  ],
  "actions": [
    {
      "type": "Action.Submit",
      "title": "Submit Ticket",
      "style": "positive"
    }
  ]
}
```

---

### 3. Interactive Approval UI Pattern

```json
{
  "type": "AdaptiveCard",
  "version": "1.5",
  "body": [
    {
      "type": "Container",
      "style": "accent",
      "items": [
        {
          "type": "TextBlock",
          "text": "Pending Manager Approval",
          "weight": "Bolder",
          "color": "Accent",
          "size": "Medium"
        }
      ]
    },
    {
      "type": "FactSet",
      "facts": [
        { "title": "Employee:", "value": "Sarah Jenkins" },
        { "title": "Item Requested:", "value": "MacBook Pro 16\" (M3 Max)" },
        { "title": "Total Budget:", "value": "$3,499.00" },
        { "title": "Cost Center:", "value": "CC-7740 (Engineering)" }
      ]
    },
    {
      "type": "Input.Text",
      "id": "managerComments",
      "placeholder": "Add optional review notes...",
      "isMultiline": true
    }
  ],
  "actions": [
    {
      "type": "Action.Submit",
      "title": "✅ Approve Request",
      "style": "positive",
      "data": { "decision": "Approved" }
    },
    {
      "type": "Action.Submit",
      "title": "❌ Reject Request",
      "style": "destructive",
      "data": { "decision": "Rejected" }
    }
  ]
}
```

---

### 4. Visual Error & Success States

Use `style` containers and visual badges to give users immediate feedback:

- **Success State:** `style: "good"` (Green banner) with checkmark icon and reference ID.
- **Warning State:** `style: "warning"` (Yellow banner) highlighting pending actions or expired items.
- **Error State:** `style: "attention"` (Red banner) with actionable retry buttons.

---

## 4. How It Works in Practice: Dynamic Adaptive Cards & Power Fx Binding

In Copilot Studio, you can switch the Adaptive Card editor from static JSON to **Formula mode (Power Fx)** to bind variables dynamically:

```powerfx
{
  type: "AdaptiveCard",
  version: "1.5",
  body: [
    {
      type: "TextBlock",
      text: $"Order Confirmation #{Topic.OrderID}",
      weight: "Bolder",
      size: "Large"
    },
    {
      type: "FactSet",
      facts: [
        { title: "Customer Name:", value: Text(User.DisplayName) },
        { title: "Total Amount:", value: Text(Topic.OrderTotal, "$#,##0.00") },
        { title: "Status:", value: Text(Topic.OrderStatus) },
        { title: "Estimated Delivery:", value: Text(Topic.DeliveryDate, "mmmm dd, yyyy") }
      ]
    }
  ]
}
```

---

## 5. Practical Example: Handling Submitted Form Data

When a user clicks `Action.Submit` in a Question node hosting an Adaptive Card, Copilot Studio stores all input fields into an untyped record `Topic.SubmittedCardData`.

#### Extracting Data in Power Fx:
```powerfx
// Extracting typed variables from submitted Adaptive Card
Set(Topic.TicketTitle, Text(Topic.SubmittedCardData.inputTicketTitle))
Set(Topic.Urgency, Text(Topic.SubmittedCardData.inputUrgency))
Set(Topic.AssetTag, Text(Topic.SubmittedCardData.inputAssetTag))
```

---

## 6. Common Pitfalls & How to Avoid Them

- **Using Unsupported Adaptive Card Schema Versions:** Using Schema 1.6 features on channels that only support 1.4/1.5 causes cards to fail silently. *Remedy:* Standardize on Adaptive Card Schema `1.5` for universal Microsoft Teams and Webchat compatibility.
- **Missing IDs on Form Inputs:** Omitting `id` fields in `Input.Text` or `Input.ChoiceSet` prevents submitted values from being captured. *Remedy:* Always assign a unique CamelCase `id` to every input widget.
- **Placing Multiple `Action.Submit` Nodes Without Distinguishing Data:** Having two submit buttons without identifying data payloads makes it impossible to know which button was clicked. *Remedy:* Include `"data": { "actionName": "Approve" }` in the action payload.
- **Hardcoding JSON Without Escaping Power Fx Quotes:** Syntax errors when switching between JSON and Power Fx formulas. *Remedy:* Use the built-in Power Fx record syntax or double quotes (`""`).

---

## 7. Best Practices

- **Test Cards in the Official Designer:** Prototype complex layouts in the [Adaptive Cards Designer](https://adaptivecards.io/designer/) before pasting into Copilot Studio.
- **Keep Forms Compact:** Limit mobile card forms to 3–5 inputs max; split longer forms across multiple cards.
- **Always Include Clear Validation Messages:** Use `errorMessage` and `isRequired: true` on mandatory fields to prevent empty submissions.
- **Provide Visual Confirmation States:** Follow every submit action with an updated success card to reassure the user.

---

## 8. Summary & Key Takeaways

- **Adaptive Cards** provide cross-platform, interactive visual UI components (Forms, Tables, Approvals, Alerts).
- **Power Fx Templating** binds dynamic conversational state directly into card visual elements.
- **Interactive Forms** streamline data collection, reducing multi-turn fatigue to a single turn.
- **Client-Side Validation** (`isRequired`, regex) eliminates unnecessary network roundtrips.

---

## Review Questions & Exercises

1. **Card Architecture:** How does an Adaptive Card handle input validation locally on the client before transmitting data back to Copilot Studio?
2. **Dynamic Binding:** Write the Power Fx snippet to bind an employee's name (`User.DisplayName`) and department (`Topic.Department`) into an Adaptive Card `FactSet`.
3. **Approval Pattern:** How do you differentiate between an "Approve" button click and a "Reject" button click in a single Adaptive Card?
4. **Hands-On Card Exercise:** In Copilot Studio, build an Adaptive Card form for an *IT Hardware Request* containing an Equipment Dropdown, Justification Textbox, Urgency Radio Buttons, and client-side validation.
