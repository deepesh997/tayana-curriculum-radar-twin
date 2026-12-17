# Variables, Entities & Power Fx – Overview

## Lesson Overview

In this lesson, you will master **Variables**, **Entities**, and **Power Fx Expressions** in Microsoft Copilot Studio. Dynamic enterprise conversational agents require stateful memory to track user inputs across multiple chat turns, validate complex data types, parse nested API payloads, and execute real-time business calculations.

You will explore variable scopes (**Topic**, **Global**, and **System**), pre-built and custom entities (Closed List and Regex), and in-depth Power Fx programming patterns. You will learn how to manipulate tabular collections, parse untyped JSON objects using `ParseJSON`, transform strings and date formats, validate input constraints using `IsMatch`, and defensively handle null or empty values using `Coalesce` and `IsBlank`.

## Learning Objectives

By the end of this lesson, you will be able to:

- **Differentiate and apply** variable scopes—Topic-level, Global session-level, and System-level variables.
- **Configure** pre-built System Entities and author custom Closed List (with synonyms) and Regular Expression (Regex) Entities.
- **Write** practical Power Fx expressions for string interpolation, conditional logic, and mathematical aggregations.
- **Construct, manipulate, and iterate** over tabular Collections using `ForAll`, `Filter`, and `SortByColumns`.
- **Parse and query** complex nested JSON payloads using `ParseJSON`, `UntypedObject`, and typed record casting.
- **Implement** rigorous input validation rules using `IsMatch`, regex patterns, and range checks.
- **Handle** null, missing, and blank values gracefully using `Coalesce` and `IsBlank` fallback patterns.

## Prerequisites

Learners should complete **Topic 1: Introduction to Microsoft Copilot Studio**, **Topic 2: Environment Setup & Getting Started with Copilot Studio**, and **Topic 3: Topics, Triggers & Conversation Design**.

---

## 1. Introduction & Enterprise Context

Conversations are inherently stateful. When an employee asks: *"I want to check the status of my laptop order #LT-94021 and update the delivery address to Building 4"*, an intelligent agent must extract multiple data points (the order ID entity and the address entity), store them in structured variables, validate the format against ERP rules, and update backend systems.

Power Fx—the low-code formula language of Microsoft Power Platform—serves as the computational engine inside Copilot Studio. Combining Power Fx with variables and entities enables makers to perform complex data transformations and validation directly within conversational nodes without requiring external web services.

---

## 2. Core Concept & Architectural Deep-Dive

### Variable Scopes & Memory Architecture

```
┌─────────────────────────────────────────────────────────────────────────────────────────┐
│                               COPILOT STUDIO MEMORY TIERS                               │
├─────────────────────────┬────────────────────────────┬──────────────────────────────────┤
│ Variable Scope          │ Lifetime & Visibility      │ Typical Examples                 │
├─────────────────────────┼────────────────────────────┼──────────────────────────────────┤
│ System Variables        │ Read-only session metadata │ `User.DisplayName`, `User.Email`,│
│ (System.*)              │ provided by host channel.  │ `Activity.ChannelId`, `User.Id`  │
├─────────────────────────┼────────────────────────────┼──────────────────────────────────┤
│ Global Variables        │ Persistent across ALL      │ `Global.AuthToken`,              │
│ (Global.*)              │ topics throughout session. │ `Global.SelectedCustomerAccount` │
├─────────────────────────┼────────────────────────────┼──────────────────────────────────┤
│ Topic Variables         │ Local to the active topic; │ `Topic.OrderNumber`,             │
│ (Topic.*)               │ disposed when topic ends.  │ `Topic.ConfirmationStatus`       │
└─────────────────────────┴────────────────────────────┴──────────────────────────────────┘
```

---

### Entity Extraction & Slot-Filling Engine

```
[User Utterance: "Cancel my flight AA-492 departing on 11/12/2026"]
                              │
                              ▼
            ┌───────────────────────────────────┐
            │   NLU Entity Extraction Pipeline  │
            ├───────────────────────────────────┤
            │ • FlightNumber (Regex): "AA-492"  │
            │ • DepartureDate (Date): 11/12/2026│
            └─────────────────┬─────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│ Dynamic Slot-Filling in Question Nodes                          │
│                                                                 │
│ Question 1: "What is your flight number?" ──► [AUTO-FILLED]     │
│ Question 2: "What is your departure date?" ──► [AUTO-FILLED]    │
│ Question 3: "Reason for cancellation?"    ──► [PROMPT USER]     │
└─────────────────────────────────────────────────────────────────┘
```

---

## 3. Key Components & Power Fx Practical Patterns

### 1. Pre-Built vs. Custom Entities

- **Pre-Built System Entities:** Built-in semantic recognizers for standard data types: `Email`, `Date & Time`, `Person Name`, `Phone Number`, `Money`, `Number`, `URL`, `City`, `Continent`.
- **Custom Closed List Entities:** Enumerated values with synonyms (e.g., Entity `HardwareType`: Item `Laptop` with synonyms `["notebook", "thinkpad", "macbook"]`).
- **Custom Regular Expression (Regex) Entities:** Strict pattern validation (e.g., Employee ID regex `^EMP-[0-9]{5}$`).

---

### 2. Practical Power Fx Patterns in Copilot Studio

#### A. String Interpolation & Manipulation
```powerfx
// String interpolation using $"" syntax
Set(Topic.WelcomeMessage, $"Hello {User.DisplayName}, your support ticket #{Topic.TicketID} is currently {Topic.TicketStatus}.")

// Concatenation and case normalization
Set(Topic.CleanEmail, Lower(Trim(Topic.RawUserEmail)))
```

#### B. Null & Empty Value Defense (`Coalesce` & `IsBlank`)
```powerfx
// Fallback to a default name if User.DisplayName is blank
Set(Topic.GreetingName, Coalesce(User.DisplayName, "Valued Colleague"))

// Checking if a variable is unpopulated
If(
    IsBlank(Topic.CustomerPhone),
    Set(Topic.NeedsPhonePrompt, true),
    Set(Topic.NeedsPhonePrompt, false)
)
```

---

### 3. Collections, Arrays & Iteration

Collections store tabular data (lists of records) returned from APIs or Dataverse queries.

#### Working with Collections:
```powerfx
// 1. Filtering high-priority tickets from an array
Set(Topic.HighPriorityTickets, 
    Filter(Topic.AllTicketsTable, Priority = "Urgent" && Status <> "Resolved")
)

// 2. Sorting by date descending
Set(Topic.SortedTickets, 
    SortByColumns(Topic.HighPriorityTickets, "CreatedOn", SortOrder.Descending)
)

// 3. Extracting the top recent ticket
Set(Topic.LatestTicket, First(Topic.SortedTickets))

// 4. Counting records
Set(Topic.TotalOpenCount, CountRows(Topic.HighPriorityTickets))
```

---

### 4. Handling Complex Objects & JSON Parsing (`ParseJSON`)

When an external REST API or Power Automate flow returns a raw JSON string:

```json
{
  "orderId": "ORD-9921",
  "customer": {
    "name": "Jane Doe",
    "tier": "Platinum"
  },
  "items": [
    {"sku": "SKU-101", "name": "Wireless Mouse", "price": 29.99},
    {"sku": "SKU-205", "name": "Mechanical Keyboard", "price": 119.00}
  ]
}
```

#### Power Fx Parsing Pattern:
```powerfx
// Step 1: Parse the JSON string into an UntypedObject
Set(Topic.ParsedOrder, ParseJSON(Topic.RawJsonResponseString))

// Step 2: Extract typed scalar fields using casting functions (Text, Value, Boolean)
Set(Topic.OrderID, Text(Topic.ParsedOrder.orderId))
Set(Topic.CustomerName, Text(Topic.ParsedOrder.customer.name))
Set(Topic.CustomerTier, Text(Topic.ParsedOrder.customer.tier))

// Step 3: Extract nested array and calculate total price
Set(Topic.FirstItemName, Text(First(Table(Topic.ParsedOrder.items)).Value.name))
```

---

### 5. Input Validation & Regular Expressions (`IsMatch`)

To validate user input before invoking downstream backend services:

```powerfx
// Validate US Phone Number: (123) 456-7890 or 123-456-7890
Set(Topic.IsValidPhone, 
    IsMatch(Topic.UserPhoneInput, "^(\([0-9]{3}\)|[0-9]{3})[-. ]?[0-9]{3}[-. ]?[0-9]{4}$")
)

// Validate Corporate Asset Tag: "AST-" followed by 6 digits
Set(Topic.IsValidAssetTag,
    IsMatch(Topic.AssetTagInput, "^AST-[0-9]{6}$", MatchOptions.IgnoreCase)
)
```

---

### 6. Data Transformation & Formatting

```powerfx
// Date formatting for Adaptive Cards
Set(Topic.FormattedDate, DateTimeValue(Topic.RawDateString))
Set(Topic.DisplayDate, Text(Topic.FormattedDate, "dddd, mmmm dd, yyyy"))

// Currency formatting
Set(Topic.FormattedTotal, Text(Topic.SubTotal * 1.08, "$#,##0.00"))
```

---

## 4. How It Works in Practice: Step-by-Step Guide

### Step 1: Create a Custom Regex Entity
1. In Copilot Studio, click **Entities** $\rightarrow$ **+ New entity** $\rightarrow$ Select **Regex**.
2. **Name:** `EmployeeID`
3. **Pattern:** `^EMP-[0-9]{5}$`
4. Click **Save**.

### Step 2: Build a Data Extraction & Validation Topic
1. Create a new topic: `Lookup Employee Profile`.
2. Add a **Question** node:
   - Question: *"Please enter your 5-digit Employee ID (e.g., EMP-12345):"*
   - Identify: Select `EmployeeID` entity.
   - Save response as: `Topic.EmpID`
3. Add a **Set Variable Value** node:
   - Variable: `Topic.NormalizedEmpID`
   - Value: `Upper(Trim(Topic.EmpID))`
4. Add a **Condition** node:
   - Check if valid: `IsMatch(Topic.NormalizedEmpID, "^EMP-[0-9]{5}$")`
   - If True $\rightarrow$ Call backend flow.
   - If False $\rightarrow$ Display error message and retry.

---

## 5. Practical Example: Parsing API Array in a Table

```powerfx
// Creating a summarized table for display in an Adaptive Card FactSet
Set(Topic.FormattedFactSet, 
    ForAll(
        Topic.HighPriorityTickets,
        {
            title: Text(TicketNumber),
            value: $"Assigned to: {AssigneeName} | Due: {Text(DueDate, "yyyy-mm-dd")}"
        }
    )
)
```

---

## 6. Common Pitfalls & How to Avoid Them

- **Treating `ParseJSON` outputs as typed records directly:** `ParseJSON` returns an `UntypedObject`. Attempting arithmetic without `Value()` or string functions without `Text()` triggers runtime syntax errors. *Remedy:* Always wrap untyped fields in `Text()`, `Value()`, or `Boolean()`.
- **Overusing Global Variables:** Storing transient values in Global scope pollutes session memory and causes state leakage across topics. *Remedy:* Keep variables Topic-scoped unless cross-topic persistence is explicitly needed.
- **Null Reference Crashes on Missing JSON Keys:** Querying `Topic.ParsedOrder.optionalField` when the key is omitted in the API response. *Remedy:* Use `Coalesce(Text(Topic.ParsedOrder.optionalField), "N/A")`.
- **Forgetting Synonyms in Closed List Entities:** Only adding the canonical name without synonyms leads to slot-filling failures. *Remedy:* Provide at least 3–5 common synonyms per entity item.

---

## 7. Best Practices

- **Adopt Explicit Variable Naming:** Use CamelCase prefixed with scope (e.g., `Topic.CustomerEmailAddress`, `Global.CurrentAuthToken`).
- **Sanitize All String Inputs:** Apply `Trim()` and `Lower()` or `Upper()` before database queries or comparisons.
- **Defend Against Empty Collections:** Wrap array operations in `If(CountRows(Topic.MyCollection) > 0, ...)` before calling `First()` to avoid index-out-of-range errors.
- **Validate Before Calling Cloud Flows:** Perform regex checks in Power Fx to avoid unnecessary Power Automate flow trigger executions.

---

## 8. Summary & Key Takeaways

- **Variables** provide session storage across Topic, Global, and System memory tiers.
- **Entities** extract structured real-world data types from raw text and enable automated slot-filling.
- **Power Fx** delivers robust low-code capabilities for string formatting, math, logic, and collection filtering (`Filter`, `SortByColumns`, `ForAll`).
- **`ParseJSON`** unlocks complex nested API responses when combined with type-casting functions (`Text`, `Value`, `Boolean`).
- **Defensive Programming** with `Coalesce`, `IsBlank`, and `IsMatch` ensures agent reliability.

---

## Review Questions & Exercises

1. **Scope Analysis:** When should a variable be defined as `Global` rather than `Topic`? What are the risks of using too many Global variables?
2. **Power Fx Syntax Check:** Write a Power Fx expression that checks if a user's input email `Topic.UserEmail` is blank or invalid, returning `"support@contoso.com"` as the fallback address.
3. **JSON Extraction:** Given a JSON object `{"user": {"profile": {"age": 28}}}`, write the Power Fx formula to extract the age as a numeric data type.
4. **Hands-On Regex Entity Exercise:** In Copilot Studio, create a custom Regex entity for an Order Tracking Number with the pattern `^ORD-[0-9]{4}-[A-Z]{2}$` and test it with valid and invalid inputs.
