> [!NOTE]
> **Working Solution & Workflow Reference**:
> This topic is fully implemented and tested in the Power Platform solution package **`Aish_1_0_0_2`**.
> * Solution Archive: [Aish_1_0_0_2.zip](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Aish_1_0_0_2.zip)
> * Workflow JSON: [Solution/Workflows/AISupportQueuePipeline*.json](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Solution/Workflows)
> * Publisher Prefix: `crd6a_`

# Implementation Plan: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 1: Real-Time AI Support & Knowledge Operations Platform

This guide walks you through building an automated AI Support & Knowledge Operations Platform. You will execute database schema configurations, configure Dataverse audit columns, create an event-driven flow triggered by incoming support emails, execute AI Builder sentiment analysis and text classifications, create Dataverse tickets, query Dataverse knowledge guides using OData filters, draft auto-responses in-memory, update Dataverse rows, write compliance audits, route draft approval emails, and configure a reliable Try/Catch exception logging pipeline.

---

### Step 1: Pre-Create the Directories in OneDrive for Business

1. Open your browser and navigate to the M365 Portal: `https://portal.office.com/` and sign in.
2. Navigate to **OneDrive** via the App Launcher.
3. Go to: **My files > PowerAutomateWork**.
4. Inside `PowerAutomateWork`, create a new folder structure: `Support` -> `SyncLogs`.
5. Confirm the target relative directory path is `/PowerAutomateWork/Support/SyncLogs`.

---

### Step 2: Provision Dataverse Support Ticket & Knowledge Base Tables

Create the Dataverse tables to store incoming customer tickets and solution help articles.

> **Important Dataverse Schema Best Practices:**
> - In Dataverse, every custom column receives a publisher prefix (e.g. `crd6a_` or `crd6a_` based on your environment).
> - In OData filter queries and expressions, you **must use the lowercase schema/logical name** (e.g. `crd6a_category`), **never** the display name (`Category`).
> - Primary Name columns and custom string columns default to a max length of 100 characters. For email bodies and article content, you **must** select **Multiple Lines of Text (Plain text, Max length: 4000+)** to avoid string overflow errors.

1. Navigate to the Power Apps Maker Portal: `https://make.powerapps.com/`.
2. In the left sidebar, click **Tables** -> click **+ New table** -> select **New table**.
3. **Table 1: Support Ticket Table (`crd6a_supportticket`):**
   * **Display name:** `SupportTicket`
   * **Schema name:** `crd6a_supportticket`
   * Click **Save**.
   * Add custom columns:

| Column Display Name | Schema / Logical Name | Data Type | Notes / Constraints |
| :--- | :--- | :--- | :--- |
| **TicketID** | `crd6a_ticketid` | Single Line of Text | Custom code, e.g. `TCK-12345678` |
| **CustomerEmail** | `crd6a_customeremail` | Single Line of Text | Customer contact email |
| **EmailSubject** | `crd6a_emailsubject` | Single Line of Text | Email subject line |
| **EmailBody** | `crd6a_emailbody` | **Multiple Lines of Text** | Plain text (Max length: 4000+). Do NOT use Single Line of Text (100 char limit). |
| **Category** | `crd6a_category` | Single Line of Text | AI classified category (`Billing`, `Technical`, `Account`) |
| **Sentiment** | `crd6a_sentiment` | Single Line of Text | AI sentiment score (`positive`, `negative`, `neutral`) |
| **DraftReply** | `crd6a_draftreply` | **Multiple Lines of Text** | In-memory draft response |
| **TicketStatus** | `crd6a_ticketstatus` | **Choice** | Choices: `New` (value: e.g. 878550000), `Drafted` (878550001), `Resolved` (878550002) |
| **CreatedDate** | `crd6a_createddate` | Date and Time | Ingestion timestamp |

   * Click **Save Table**.

4. **Table 2: Knowledge Base Article Table (`crd6a_knowledgebasearticle`):**
   * Click **+ New table** -> select **New table**.
   * **Display name:** `KnowledgeBaseArticle`
   * **Schema name:** `crd6a_knowledgebasearticle`
   * Click **Save**.
   * Add custom columns:

| Column Display Name | Schema / Logical Name | Data Type | Notes / Constraints |
| :--- | :--- | :--- | :--- |
| **DocID** | `crd6a_docid` | Single Line of Text | Article reference code |
| **Category** | `crd6a_category` | Single Line of Text | Category match key (`Billing`, `Technical`, `Account`) |
| **Keywords** | `crd6a_keywords` | Single Line of Text | Search keywords |
| **DocContent** | `crd6a_doccontent` | **Multiple Lines of Text** | Resolution text guide (Max length: 4000+) |

   * Click **Save Table**.

5. **Seed Dataverse Knowledge Articles:**
   * In the table view for `KnowledgeBaseArticle`, click **Edit in Excel** or click **+ New row** to insert seed articles:

| DocID | Category (`crd6a_category`) | Keywords | DocContent (`crd6a_doccontent`) |
| :--- | :--- | :--- | :--- |
| `KB-001` | `Billing` | refund, invoice, charge | For billing disputes, review the monthly invoice in the billing portal and submit a dispute ticket. |
| `KB-002` | `Technical` | login, password, error | To resolve login failures, clear browser cache, reset credentials via self-service, or verify SSO status. |
| `KB-003` | `Account` | profile, email, settings | To update account profile information, navigate to User Settings > Profile Management. |

---

### Step 3: Provision the Dataverse Audit Entity

Set up the Dataverse compliance audit ledger.

1. Navigate to the Power Apps Maker Portal: `https://make.powerapps.com/`.
2. Click **Tables** in the left sidebar -> click **+ New table** -> select **New table**.
3. Configure parameters:
   * **Display name:** `AISupportAudit`
   * **Schema name:** `crd6a_aisupportaudit` (or `crd6a_aisupportaudit`)
4. Save Table and add custom columns:
   * **TicketID Column:** Name: `TicketID` -> Type: **Single line of text** -> click **Save**.
   * **SentimentScore Column:** Name: `SentimentScore` -> Type: **Single line of text** -> click **Save**.
   * **ClassificationCategory Column:** Name: `ClassificationCategory` -> Type: **Single line of text** -> click **Save**.
   * **AuditStatus Column:** Name: `AuditStatus` -> Type: **Choice**.
     * Create choices: `Processed`, `FallbackUsed`, `Error`.
     * Default: `Processed`. Save column.
5. Click **Save Table** in the bottom-right corner.

---

### Step 4: Initialize Flow, Trigger, and Content Sanitization

1. Navigate to the Power Automate Portal: `https://make.powerautomate.com/`.
2. Click **Solutions** in the sidebar -> open your Solution.
3. Click **+ New** -> select **Automation** -> **Cloud flow** -> choose **Automated**.
4. Configure parameters:
   * **Flow name:** `AISupportQueuePipeline`
   * **Trigger:** Search and select **When a new email arrives (V3) - Office 365 Outlook**.
5. Click **Create**.
6. Rename the trigger card to: `ReceiveSupportEmail`.
7. **Trigger Configurations:**
   * **Folder:** Select **Inbox**.
   * **Subject Filter:** Type `Support` (or `[Support]`).
8. Add Action: **Html to text** (Content Conversion) [Recommended]:
   * Rename to: `SanitizeEmailBody`.
   * **Content:** Select dynamic content `Body` from `ReceiveSupportEmail` (or use `bodyPreview` from trigger to avoid raw HTML tags).

---

### Step 5: Configure AI Builder, State Variable, & Ticket Ingestion

Ensure you have active sandbox trial licenses for AI Builder models before adding these cards.

1. Click **+ New step** -> search for and select **Analyze sentiment - AI Builder**.
   * Rename card to: `AnalyzeEmailSentiment`.
   * **Language:** Select **English** (`en`).
   * **Text:** Select `The plain text content` from `SanitizeEmailBody` (or `Body Preview` from `ReceiveSupportEmail`).

2. Click **+ New step** -> search for and select **Classify text into categories - AI Builder**.
   * Rename card to: `CategorizeEmailContent`.
   * **Model:** Select the pre-built category model or custom model.
   * **Language:** Select **English** (`en`).
   * **Text:** Select `The plain text content` from `SanitizeEmailBody` (or `Body Preview` from `ReceiveSupportEmail`).

3. Click **+ New step** -> search for and select **Compose - Data Operations**.
   * Rename card to: `GenerateTicketID`.
   * **Inputs (Expression):**
     ```text
     concat('TCK-', substring(guid(), 0, 8))
     ```

4. Click **+ New step** -> search for and select **Initialize variable - Variables**.
   * Rename card to: `InitDraftResponseVar`.
   * **Name:** `varDraftResponse`
   * **Type:** `String`
   * **Value:** Leave blank.
   *(This variable stores the drafted text safely across if/else branches, completely eliminating runtime crashes).*

5. Click **+ New step** -> search for and select **Add a new row - Microsoft Dataverse**.
   * Rename card to: `CreateSupportTicket`.
   * **Table name:** Select your `SupportTickets` table (`crd6a_supportticket`).
   * Map parameters:
     * **TicketID:** **Outputs** of `GenerateTicketID`.
     * **CustomerEmail:** `From` dynamic token from `ReceiveSupportEmail`.
     * **EmailSubject:** `Subject` dynamic token from `ReceiveSupportEmail`.
     * **EmailBody:** `The plain text content` from `SanitizeEmailBody` (or `Body Preview` from trigger).
     * **Category:** Expression:
       ```text
       first(outputs('CategorizeEmailContent')?['body/responsev2/predictionOutput/results'])?['type']
       ```
       *(or select `Type` dynamic content token from `CategorizeEmailContent`)*.
     * **Sentiment:** Expression:
       ```text
       outputs('AnalyzeEmailSentiment')?['body/responsev2/predictionOutput/result/sentiment']
       ```
       *(or select `Overall sentiment` dynamic content token)*.
     * **TicketStatus:** Select **New** from the dropdown (or enter Choice integer `878550000`).

---

### Step 6: Query Dataverse Knowledge Base & Branch Auto-Replies

Retrieve the help document that matches the email category computed by AI Builder.

1. Click **+ New step** -> search for and select **List rows - Microsoft Dataverse**.
   * Rename card to: `FetchKnowledgeDocument`.
   * **Table name:** Select `KnowledgeBaseArticles` (`crd6a_knowledgebasearticle`).
   * Expand **Advanced options**.
   * **Filter rows (OData Filter Query):**
     > **Critical Rule:** You **must** use the column's lowercase logical name (e.g. `crd6a_category` or `crd6a_category`), NOT the display name `Category`.
     ```text
     crd6a_category eq '@{first(outputs('CategorizeEmailContent')?['body/responsev2/predictionOutput/results'])?['type']}'
     ```
     *(Replace `crd6a_` with your actual environment publisher prefix)*.

2. Click **+ New step** -> search for and select **Condition - Control**.
   * Rename card to: `CheckKnowledgeFound`.
   * **Condition:**
     * **Left Value (Expression):** Check if any knowledge row was found:
       ```text
       length(body('FetchKnowledgeDocument')?['value'])
       ```
     * **Operator:** Select **is greater than**.
     * **Right Value:** Type `0`.

---

#### Branch 6.1: [If Yes (Knowledge Document Found Path)]
Inside **If yes**:

1. Add action: **Compose - Data Operations**.
   * Rename to: `GetKnowledgeContent`.
   * **Inputs (Expression):**
     ```text
     first(outputs('FetchKnowledgeDocument')?['body/value'])?['crd6a_doccontent']
     ```
     *(Replace `crd6a_doccontent` with your table's document content column logical name)*.

2. Add action: **Compose - Data Operations**.
   * Rename to: `DraftReplyEmail`.
   * **Inputs (Expression):**
     ```text
     concat('Hi Customer, regarding your ticket, here is documentation: ', outputs('GetKnowledgeContent'), ' Our team is reviewing this ticket.')
     ```

3. Add action: **Set variable - Variables**.
   * Rename to: `SetDraftResponseSuccess`.
   * **Name:** Select `varDraftResponse`.
   * **Value:** **Outputs** of `DraftReplyEmail`.

4. Add action: **Update a row - Microsoft Dataverse**.
   * Rename to: `UpdateTicketDraftSuccess`.
   * **Table name:** Select `SupportTickets` (`crd6a_supportticket`).
   * **Row ID:**
     > **Critical Rule:** In Dataverse, **Row ID must be the record primary GUID**, NOT the custom business ID!
     Select dynamic content **SupportTicket** (unique identifier of the row created in `CreateSupportTicket`):
     ```text
     outputs('CreateSupportTicket')?['body/crd6a_supportticketid']
     ```
     *(Do NOT use `Outputs of GenerateTicketID` here or the API will reject it with a syntax error)*.
   * **DraftReply (`crd6a_draftreply`):** **Outputs** of `DraftReplyEmail` (or `variables('varDraftResponse')`).
   * **TicketStatus:** Select **Drafted** from dropdown (or choice integer `878550001`).

5. Add action: **Add a new row - Microsoft Dataverse**.
   * Rename to: `RegisterAIOpsAuditSuccess`.
   * **Table name:** Select `AISupportAudits` (`crd6a_aisupportaudit`).
   * **TicketID:** **Outputs** of `GenerateTicketID`.
   * **SentimentScore:** `outputs('AnalyzeEmailSentiment')?['body/responsev2/predictionOutput/result/sentiment']`.
   * **ClassificationCategory:** `first(outputs('CategorizeEmailContent')?['body/responsev2/predictionOutput/results'])?['type']`.
   * **AuditStatus:** Select **Processed** from the dropdown.

---

#### Branch 6.2: [If No (No Knowledge Guide Found - Fallback Path)]
Inside **If no**:

1. Add action: **Compose - Data Operations**.
   * Rename to: `DraftFallbackEmail`.
   * **Inputs:** Type:
     ```text
     Hi Customer, thank you for contacting support. We have registered your issue and our team will get back to you shortly.
     ```

2. Add action: **Set variable - Variables**.
   * Rename to: `SetDraftResponseFallback`.
   * **Name:** Select `varDraftResponse`.
   * **Value:** **Outputs** of `DraftFallbackEmail`.

3. Add action: **Update a row - Microsoft Dataverse**.
   * Rename to: `UpdateTicketDraftFallback`.
   * **Table name:** Select `SupportTickets` (`crd6a_supportticket`).
   * **Row ID:**
     > **Critical Rule:** Must be the record primary GUID from `CreateSupportTicket`:
     ```text
     outputs('CreateSupportTicket')?['body/crd6a_supportticketid']
     ```
   * **DraftReply (`crd6a_draftreply`):** **Outputs** of `DraftFallbackEmail` (or `variables('varDraftResponse')`).
   * **TicketStatus:** Select **Drafted** from dropdown (or choice integer `878550001`).

4. Add action: **Add a new row - Microsoft Dataverse**.
   * Rename to: `RegisterAIOpsAuditFallback`.
   * **Table name:** Select `AISupportAudits` (`crd6a_aisupportaudit`).
   * **TicketID:** **Outputs** of `GenerateTicketID`.
   * **SentimentScore:** `outputs('AnalyzeEmailSentiment')?['body/responsev2/predictionOutput/result/sentiment']`.
   * **ClassificationCategory:** `first(outputs('CategorizeEmailContent')?['body/responsev2/predictionOutput/results'])?['type']`.
   * **AuditStatus:** Select **FallbackUsed** from the dropdown.

---

### Step 7: Route Draft Email to Agent for Approval

1. **Below the outer `CheckKnowledgeFound` condition**, click **+ New step** -> select **Send an email (V2) - Office 365 Outlook**.
   * Rename card to: `SendDraftForApproval`.
2. **To:** Type your agent review mailbox or operations lead email.
3. **Subject:**
   ```text
   Draft Review Required - Ticket @{outputs('GenerateTicketID')}
   ```
4. **Body:**
   > **Note on Variable Use:** By referencing `@{variables('varDraftResponse')}`, the email is guaranteed to receive the drafted reply regardless of which branch executed, with zero risk of "action not executed" runtime errors.
   ```html
   <p>Hello Support Agent,<br><br>
   A new support email has been analyzed by AI. Here are the details:<br>
   - Ticket ID: @{outputs('GenerateTicketID')}<br>
   - Category: @{first(outputs('CategorizeEmailContent')?['body/responsev2/predictionOutput/results'])?['type']}<br>
   - Sentiment: @{outputs('AnalyzeEmailSentiment')?['body/responsev2/predictionOutput/result/sentiment']}<br><br>
   Draft Response constructed:<br>
   "@{variables('varDraftResponse')}"<br><br>
   Please review this draft in Microsoft Dataverse and send to customer if approved.</p>
   ```

---

### Step 8: Configure Try-Catch Exception Scope

1. **Below the `SendDraftForApproval` block**, click **+ New step** -> select **Scope - Control**.
   * Rename to: `Catch_Exception_Scope`.

2. **Configure Run After (Critical Configuration):**
   * Click the three dots (`...`) in the top-right corner of the `Catch_Exception_Scope` card.
   * Select **Configure run after**.
   * ❌ **UNCHECK "is successful"** *(If left checked, this scope will run and log false error alerts on every successful execution!)*
   * ✅ **CHECK "has failed"**
   * ✅ **CHECK "is skipped"**
   * ✅ **CHECK "has timed out"**
   * Click **Done**.

3. Inside `Catch_Exception_Scope`, add action: **Append to text file - OneDrive for Business** (or **Create file** if appending is unavailable).
   * Rename to: `LogPipelineException`.
   * **File Path:** `/PowerAutomateWork/Support/SyncLogs/support_failures.txt`.
   * **File Content:** Expression:
     ```text
     concat('AI Support Pipeline Crash - Ticket ID: ', outputs('GenerateTicketID'), ' - Time: ', utcNow(), decodeUriComponent('%0A'))
     ```

---

### Step 9: Test and Verify the Workflow

1. Click **Save** in the top-right corner.
2. Click **Test** -> select **Manually** -> click **Test**.
3. **Test Case 1 (KB Match):** Send an email to your support inbox with subject: `[Support] Billing dispute on invoice`.
   * Verify: Flow triggers. AI Builder classifies it as `Billing` with `Negative` sentiment.
   * Verify: Dataverse table `SupportTicket` creates a row with status `New`.
   * Verify: Dataverse OData queries Billing guide, drafts response using KB text, updates Dataverse status to `Drafted`, and creates row in `AISupportAudit` with status `Processed`.
   * Verify: Agent receives review email containing the KB-drafted reply.
   * Verify: `Catch_Exception_Scope` is **Skipped** (no crash log created).
4. **Test Case 2 (Fallback Path):** Send an email to your support inbox with subject: `[Support] Strange layout issue on app`.
   * Verify: Category has no matching KB article.
   * Verify: Flow takes the `If no` branch, updates Dataverse row with generic fallback text, and logs `FallbackUsed` in `AISupportAudit`.
   * Verify: Agent receives review email with fallback text.

---

### Step 10: Detailed Troubleshooting Reference

| Error Message / Symptom | Root Cause | Exact Resolution |
| :--- | :--- | :--- |
| **`requires property 'item/...emailbody' to be a string of maximum length '100' but is of length '255'`** | Dataverse column `EmailBody` was created as Single Line of Text (default 100 char limit). | In Power Apps Maker Portal > Tables > SupportTicket > Edit column `EmailBody`: Change Data Type to **Multiple Lines of Text (Plain text)**. Alternatively, pass `The plain text content` from `Html to text` or `bodyPreview`. |
| **`Could not find a property named 'Category' on type 'Microsoft.Dynamics.CRM.crd6a_knowledgebasearticle'`** | OData filter query used the display name `Category` instead of the lowercase logical/schema name. | In `FetchKnowledgeDocument`, update Filter Query to use the exact logical name with publisher prefix: `crd6a_category eq '...'` (e.g. `crd6a_category eq '...'`). |
| **`Action 'UpdateTicketDraftSuccess' failed: ')' or ',' expected at position 4 in '(TCK-4db966fa)'`** | `Row ID` in Dataverse *Update a row* was mapped to custom string `TicketID` (`TCK-...`) instead of the record GUID. | In `UpdateTicketDraftSuccess` (and Fallback), set `Row ID` to the Dataverse Primary Key GUID from `CreateSupportTicket`: select dynamic content `SupportTicket` (`body/crd6a_supportticketid`). |
| **`The template action 'DraftFallbackEmail' is not defined or has not been executed`** | Referencing outputs of skipped branch actions inside `coalesce(...)` causes WDL evaluation failures. | Use the string variable `varDraftResponse` initialized before the condition and set in each branch, then reference `variables('varDraftResponse')` in `SendDraftForApproval`. |
| **`Catch_Exception_Scope` runs on every run and logs crash files even when flow succeeds** | In `Catch_Exception_Scope` > Configure run after, "is successful" is still checked. | Open **Configure run after** on `Catch_Exception_Scope`: **Uncheck "is successful"**. Ensure ONLY "has failed", "is skipped", and "has timed out" are selected. |
| **AI Builder action fails: 403 Forbidden** | AI Builder trial license has expired or is disabled in Sandbox. | Open Power Apps Maker portal, select admin/capacity settings, and ensure AI Builder capacity is assigned to your active sandbox. |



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
