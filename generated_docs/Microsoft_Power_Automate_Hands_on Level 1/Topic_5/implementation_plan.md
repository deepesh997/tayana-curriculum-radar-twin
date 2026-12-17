# Implementation Plan: Microsoft Power Automate Hands-On Course
## Topic 5: Expressions & Functions (Step-by-Step Guide)

This step-by-step guide walks you through building an automated workflow to master the **Power Automate Expression Engine**. You will build a file intake pipeline that standardizes data, runs multi-condition logic, handles null values safely, and calculates SLA dates using 14 key functions:
* **String:** `concat`, `replace`, `split`, `join`
* **Logical:** `if`, `equals`, `and`, `or`, `contains`
* **Array/Safety:** `length`, `empty`, `coalesce`
* **Date:** `formatDateTime`, `addDays`

---

### Step 1: Pre-Create the Directories in OneDrive

Establish the directories required to process file triggers.

1. Open **OneDrive** via the App Launcher.
2. Navigate to: `My files > PowerAutomateWork`.
3. Create a new folder named `ExpressionsIncoming`.
4. Verify the folder path is `/PowerAutomateWork/ExpressionsIncoming`.

---

### Step 2: Initialize the Expressions Sandbox Flow

Create a new automated flow inside your solution sandbox.

1. Navigate to the Power Automate Portal: `https://make.powerautomate.com/`.
2. Click **Solutions** -> open `FlowFundamentalsSandbox`.
3. Click **+ New** -> **Automation** -> **Cloud flow** -> **Automated**.
4. Configure parameters:
   * **Flow name:** `Expression_Pipeline_Sandbox`
   * **Trigger:** Select **When a file is created - OneDrive for Business** (choose the card that retrieves file content directly, represented by a blue cloud icon).
5. Configure the trigger parameters:
   * **Folder:** Select `/PowerAutomateWork/ExpressionsIncoming`.

---

### Step 3: Implement Array and Safety Guard Expressions (coalesce, empty, length)

Evaluate the file name, author, and content lengths safely using expressions.

1. Click **+** -> **Add an action** below the trigger.
2. Search and select: **Compose - Data Operations**. Rename this action to: `SafetyCheck`.
3. Click inside the **Inputs** field.
4. Open the **Expression (fx)** tab in the helper menu.
5. **Check for Empty File:**
   * Write an expression to check if the incoming file content is empty. Type:
     `empty(triggerOutputs()?['body/FileContent'])`
     Click **Add**.
6. **Check File Content Character Length:**
   * Write an expression to count the character length of the file body. Type:
     `length(triggerOutputs()?['body/FileContent'])`
     Click **Add**.
7. **Handle Null Author (Coalesce):**
   * Write an expression to check the author of the file. If it returns null, default to "Anonymous":
     `coalesce(triggerOutputs()?['body/AuthorName'], 'Anonymous')`
     Click **Add**.
8. Verify your Compose card inputs read:
   ```text
   File Empty: [empty() Expression Token]
   Character Count: [length() Expression Token]
   File Author: [coalesce() Expression Token]
   ```

---

### Step 4: Implement String Manipulation (replace, split, join, concat)

Parse and re-format comma-separated spreadsheet data.

1. Click **Add an action** below the *SafetyCheck* card.
2. Search and select: **Compose - Data Operations**. Rename this card to `StringFormatting`.
3. Click the **Inputs** box -> click **Expression (fx)**.
4. **Reformat Data Strings:**
   * We will take the file contents, replace semi-colons with commas, split them into an array, and re-join them using dashes to sanitize delimiters:
     `join(split(replace(triggerOutputs()?['body/FileContent'], ';', ','), ','), ' - ')`
     *(This replaces `;` with `,`, splits the text by `,` into an array, and joins them back with `-`)*. Click **Add**.
5. **Concatenate Header:**
   * Write an expression to join text headers:
     `concat('Sanitized Log: ', triggerOutputs()?['body/Name'])`
     Click **Add**.

---

### Step 5: Implement Date Arithmetic (formatDateTime, addDays)

Generate reception times and calculate SLA deadlines.

1. Click **Add an action** below the *StringFormatting* card.
2. Search and select: **Compose - Data Operations**. Rename this card to `DateCalculations`.
3. Click the **Inputs** box -> click **Expression (fx)**.
4. **Reformat Current Timestamp:**
   * Format the current run timestamp into standard `yyyy-MM-dd` date format:
     `formatDateTime(utcNow(), 'yyyy-MM-dd')`
     Click **Add**.
5. **Calculate SLA Deadline Date:**
   * Calculate a date exactly 3 business days from today:
     `addDays(utcNow(), 3, 'yyyy-MM-dd')`
     Click **Add**.

---

### Step 6: Implement Multi-Condition Logic (if, equals, and, or, contains)

Classify files as Priority or Standard based on multiple properties.

1. Click **Add an action** below the *DateCalculations* card.
2. Search and select: **Compose - Data Operations**. Rename this card to `PriorityEvaluation`.
3. Click the **Inputs** box -> click **Expression (fx)**.
4. **Evaluate Multi-Condition Logical Expression:**
   * We will write an expression that checks: IF the filename contains the word `urgent` AND (the content length is greater than 100 OR the author equals `Manager`), return the string `Priority`; otherwise return `Standard`.
   * Type the following nested logic formula exactly:
     `if(and(contains(triggerOutputs()?['body/Name'], 'urgent'), or(gt(length(triggerOutputs()?['body/FileContent']), 100), equals(coalesce(triggerOutputs()?['body/AuthorName'], ''), 'Manager'))), 'Priority', 'Standard')`
   * Click **OK** / **Add**.
5. Click **Save** in the top-right toolbar. Return to the solution explorer.

---

### Step 7: Test and Verify the Expressions

Perform runs to check that all WDL functions evaluate correctly.

1. **Test Case 1: Standard File Ingestion**
   * Upload a file named `standard_report.txt` to OneDrive folder `/PowerAutomateWork/ExpressionsIncoming/`.
   * Inside the file, write: `sales;500;pending`.
   * Open the run trace for `Expression_Pipeline_Sandbox` after execution.
   * Verify the Compose card outputs:
     * **SafetyCheck Output:** `File Empty: false`, `Character Count: 18`, `File Author: Anonymous` (coalesce fallback worked).
     * **StringFormatting Output:** `Sanitized Log: standard_report.txt`, and content parses to `sales - 500 - pending` (replace, split, and join worked).
     * **DateCalculations Output:** Today's date (formatted) and the date 3 days from now.
     * **PriorityEvaluation Output:** `Standard` (did not contain 'urgent' in filename).

2. **Test Case 2: Priority Request File Ingestion**
   * Upload a file named `urgent_data.txt` to `/PowerAutomateWork/ExpressionsIncoming/`.
   * Inside the file, write a text block exceeding 100 characters, e.g.:
     `invoices;1000;critical;overdue;processing_system;routing_table_data;server_log_check;validation_success;integrity_passed;done`
   * Open the run history trace.
   * Expand the **PriorityEvaluation** card.
   * Verify the output displays **Priority** (because the name contained 'urgent' and the length exceeded 100).
   * *This confirms your logical AND/OR evaluations executed successfully.*

---

### Step 8: Detailed Troubleshooting Reference

| Issue | Root Cause | Detailed Solution |
| :--- | :--- | :--- |
| **PriorityEvaluation returns Standard always** | Expression nested logic mismatch. | Check spelling and syntax inside the if(and(..., or(...))) expression. Ensure the filename starts or contains the exact word 'urgent'. |
| **FormatDateTime displays minutes instead of months** | Wrong string formatting code. | Ensure the months component is capitalized as MM (lowercase mm represents minutes). |
