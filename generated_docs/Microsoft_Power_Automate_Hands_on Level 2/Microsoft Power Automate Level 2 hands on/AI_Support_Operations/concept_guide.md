> [!NOTE]
> **Working Solution & Workflow Reference**:
> This topic is fully implemented and tested in the Power Platform solution package **`Aish_1_0_0_2`**.
> * Solution Archive: [Aish_1_0_0_2.zip](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Aish_1_0_0_2.zip)
> * Workflow JSON: [Solution/Workflows/AISupportQueuePipeline*.json](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Solution/Workflows)
> * Publisher Prefix: `crd6a_`

# Concept Guide: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 1: Real-Time AI Support & Knowledge Operations Platform

This guide covers the core architectural theory, integration mechanics, and design patterns utilized in building an enterprise-grade **AI Support & Knowledge Operations Platform**.

---

### 1. Core Architecture Theory

Cognitive Customer Support Pipelines utilize artificial intelligence to analyze incoming streams and retrieve responses dynamically:

1.  **Ingestion & Sanitization:** Receives emails dynamically via Outlook triggers and strips HTML markup using *Html to text*.
2.  **Cognitive Auditor:** Extracts sentiment states and categorizes email text into operational domains using AI Builder.
3.  **Registration:** Creates structured ticket records in Microsoft Dataverse with status `New`.
4.  **Knowledge Retrieval:** Searches Dataverse knowledge base articles using exact OData schema filters on the predicted category.
5.  **State Management & In-Memory Drafting:** Stores auto-composed response templates in a workflow string variable (`varDraftResponse`) to safely manage execution state across branching conditions.
6.  **Human Review Loop:** Dispatches formatted draft responses to operations leads for approval prior to customer dispatch.
7.  **Fault-Tolerant Exception Handling:** Captures runtime failures with a dedicated Try/Catch scope that only executes upon failure, skip, or timeout.

Automating these steps reduces response times, ensures customer concerns are classified, and helps support leads review draft responses without writing them manually.

---

### 2. Visual Architecture Diagram

The flowchart below demonstrates the email ingestion, AI Builder evaluations, OData queries, state management, and approval pathways:

```mermaid
graph TD
    A["Support Email Received"] --> B("ReceiveSupportEmail (Outlook trigger)")
    B --> B1["SanitizeEmailBody (Html to text)"]
    B1 --> C["AnalyzeEmailSentiment (AI Builder)"]
    B1 --> D["CategorizeEmailContent (AI Builder)"]
    C --> E["GenerateTicketID (Compose: guid substring)"]
    D --> E
    E --> V["Initialize Variable (varDraftResponse)"]
    V --> F["CreateSupportTicket (Dataverse: Insert row, status=New)"]
    F --> G["FetchKnowledgeDocument (Dataverse: List rows with OData schema filter)"]
    G --> H{"CheckKnowledgeFound: rows > 0?"}
    
    %% KB Article Found Path
    H -->|Yes| I["GetKnowledgeContent (Compose: first value)"]
    I --> J["DraftReplyEmail (Compose: merge document text)"]
    J --> J1["Set varDraftResponse (Set variable: DraftReplyEmail)"]
    J1 --> K["UpdateTicketDraftSuccess (Dataverse: Update row using Record GUID, status=Drafted)"]
    K --> L["RegisterAIOpsAuditSuccess (Dataverse: AuditStatus=Processed)"]
    L --> Z["SendDraftForApproval (Outlook email alert to Lead)"]
    
    %% Fallback Path
    H -->|No| M["DraftFallbackEmail (Compose: fallback text)"]
    M --> M1["Set varDraftResponse (Set variable: DraftFallbackEmail)"]
    M1 --> N["UpdateTicketDraftFallback (Dataverse: Update row using Record GUID, status=Drafted)"]
    N --> O["RegisterAIOpsAuditFallback (Dataverse: AuditStatus=FallbackUsed)"]
    O --> Z
    
    %% Exception Handling (Run After: Failed, Skipped, TimedOut)
    Z -.->|Failure/Skip/Timeout| P["Catch_Exception_Scope"]
    P --> Q["LogPipelineException (Append to OneDrive file)"]
```

---

### 3. Connector & API Mechanics

*   **When a new email arrives Trigger (Outlook):** Checks target folders (e.g. Inbox) and filters on specific subject headings (e.g. `Support`), ensuring the pipeline only processes valid customer emails.
*   **AI Builder Cognitive Actions:**
    *   **Analyze Sentiment:** Evaluates text string structures and returns outcomes: `positive`, `neutral`, or `negative`, along with confidence scores.
    *   **Classify Text:** Scans email text arrays and matches them to pre-defined categories (e.g. `Billing`, `Technical`, `Account`), returning an array of predicted results (`responsev2/predictionOutput/results`).
*   **Knowledge Repository Querying (OData Filters):**
    *   Queries the documentation table using OData filters: `crd6a_category eq '<AI_Category_Output>'` to fetch matching articles.
    *   **Critical Rule:** OData filter queries require the **lowercase schema/logical name** of the column (`crd6a_category`), never the user-friendly Display Name (`Category`).

---

### 4. Design Patterns & Best Practices

*   **State Variable Pattern for Cross-Branch Referencing:**
    *   When an action (such as `DraftReplyEmail` or `DraftFallbackEmail`) lives inside an `If/Else` condition branch, one of the actions is always skipped.
    *   Attempting to use `coalesce(outputs('DraftReplyEmail'), outputs('DraftFallbackEmail'))` downstream will trigger a runtime error (`action has not been executed`).
    *   *Best Practice:* Initialize a string variable `varDraftResponse` before the condition. Set the variable inside each branch, and reference `variables('varDraftResponse')` in downstream notifications.
*   **Dataverse Row ID Mapping (GUID vs Business ID):**
    *   The `Row ID` field in Dataverse *Update a row* or *Get row* actions requires the **entity primary key GUID** (e.g. `body/crd6a_supportticketid`), **never** a custom string identifier (like `TCK-12345678`).
*   **Proper Catch Scope Configuration:**
    *   To prevent exception loggers from running on successful flows, the Catch Scope's **Configure run after** settings must have **"is successful" UNCHECKED**, and ONLY **"has failed"**, **"is skipped"**, and **"has timed out"** checked.

---

### 5. Pitfalls & Performance Gaps

*   **String Length Overflow in Dataverse Columns:**
    *   Default Single Line of Text columns have a 100-character limit. Passing email bodies directly will trigger API error `The property 'item/...emailbody' must be a string of maximum length 100`.
    *   *Mitigation:* Create `EmailBody` and `DocContent` as **Multiple Lines of Text (Plain text)** with a max length of 4000+.
*   **HTML String Parsing Gotchas:**
    *   Outlook email bodies are raw HTML blocks containing tags and CSS stylesheets that consume AI Builder token budgets.
    *   *Mitigation:* Use the **Html to text** converter action or `bodyPreview` token prior to sending text to AI Builder.
*   **AI Capacity & License Quotas:**
    *   AI Builder actions consume environment API capacity credits. Ensure active trial credits are provisioned in the Power Apps admin center.



---

### 🧮 Complete Power Automate WDL Formula Expressions Reference Guide

Every action, condition, and Dataverse mapping in **Topic 1: Real-Time AI Support & Knowledge Operations Platform** utilizes Power Automate Workflow Definition Language (WDL) expressions. Use this reference table to configure the **Expression Editor (`fx`)** in Power Automate:

| Action & Card Name | Target Parameter / Column | Exact Formula Expression (WDL) | Technical Purpose & Function Breakdown |
| :--- | :--- | :--- | :--- |
| **GenerateTicketID (Compose)** | `Inputs` | `concat('TCK-', substring(guid(), 0, 8))` | Generates a unique 8-character hex ticket code prefixed with 'TCK-' using guid() and substring(). |
| **CreateSupportTicket (Dataverse)** | `crd6a_category` | `first(body('CategorizeEmailContent')?['responsev2']?['predictionOutput']?['results'])?['classification']` | Extracts the highest-confidence category label (e.g. Billing) from AI Builder classification results. |
| **CreateSupportTicket (Dataverse)** | `crd6a_sentiment` | `body('AnalyzeEmailSentiment')?['responsev2']?['predictionOutput']?['sentiment']` | Extracts the detected sentiment string ('positive', 'neutral', 'negative') from AI Builder. |
| **FetchKnowledgeDocument (Dataverse)** | `Filter rows ($filter)` | `crd6a_category eq '@{first(body('CategorizeEmailContent')?['responsev2']?['predictionOutput']?['results'])?['classification']}'` | OData filter query searching Dataverse knowledge articles matching the predicted category. |
| **CheckKnowledgeFound (Condition)** | `Condition Expression` | `greater(length(outputs('FetchKnowledgeDocument')?['body/value']), 0)` | Evaluates if at least one matching knowledge document was returned by checking array length. |
| **GetKnowledgeContent (Compose)** | `Inputs` | `first(outputs('FetchKnowledgeDocument')?['body/value'])?['crd6a_doccontent']` | Extracts the article resolution text body from the first returned Dataverse row. |
| **DraftReplyEmail (Compose)** | `Inputs` | `concat('Dear Customer, Thank you for contacting support regarding: ', triggerOutputs()?['body/subject'], '. Based on your query, here is the suggested resolution:

', outputs('GetKnowledgeContent'), '

Best regards,
AI Support Operations Team.')` | Concatenates subject line, customer salutation, retrieved knowledge content, and signature. |
| **Catch_Exception_Scope > LogPipelineException** | `File Content` | `concat('AI Support Pipeline Crash - TicketID: ', outputs('GenerateTicketID'), ' - Timestamp: ', utcNow(), decodeUriComponent('%0A'))` | Creates a single diagnostic error log entry with timestamp and newline in OneDrive. |

#### 💡 How to Enter Expressions in Power Automate Maker Portal
1. Click on the action input field or parameter where the expression is required.
2. In the dynamic content popup menu that appears on the right side, switch from **Dynamic content** to the **Expression** tab (`fx`).
3. Type or paste the exact formula string shown in the table above **WITHOUT** typing an `@` sign at the beginning (Power Automate automatically handles the `@` prefix).
4. Click **OK** or **Add** to insert the pink expression token into the input parameter.
5. For text fields combining plain text and expressions (e.g. email bodies or subject lines), type your text directly in the box and insert dynamic tokens inline using the syntax `@Ellipsis`.

#### ⚠️ Critical Expression Gotchas & Rules
* **OData Filter String Literals:** In Dataverse `$filter` expressions, string comparisons **must be enclosed in single quotes** (e.g. `crd6a_category eq '@Ellipsis'`). Numeric comparisons (such as status codes or integer counts) must **never** be quoted (e.g. `crd6a_ticketstatus eq 878550000`).
* **Lowercased Schema Names:** Always use the lowercase schema name (e.g. `crd6a_category`), never user-facing display names (`Category`).
* **Safe Navigation Operator (`?`):** Always include `?` before indexing JSON keys (e.g. `body('ParseJSON')?['Field']`) to prevent flow crashes when an optional property is null.
* **Timestamp Comparisons:** For date calculations, convert date strings to integer ticks using `ticks(timestamp_string)`. One tick equals 100 nanoseconds (10,000,000 ticks = 1 second; 36,000,000,000 ticks = 1 hour).
