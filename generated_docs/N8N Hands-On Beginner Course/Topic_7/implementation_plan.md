# Implementation Plan: N8N Hands-On Beginner Course
## Topic 7: Schedule Trigger (Step-by-Step Guide)

This step-by-step guide walks you through automatically triggering an n8n workflow using time-based schedules (such as simple intervals) and advanced custom cron syntax. You will configure multiple schedules in a single trigger node and connect them to a downstream logging node.

---

### Step 1: Create a New Workflow
1. Open your browser and log into your n8n instance.
2. In the left sidebar navigation, click on **Workflows**.
3. Click the **Add workflow** button in the top-right corner.
4. Rename your workflow in the top-left corner to: `Topic 7 Schedule Trigger Workflow`.
5. Click the orange **Save** button in the top-right corner.

---

### Step 2: Add the Schedule Trigger Node
1. Click the **Add first step** button in the center of the canvas grid.
2. Type `Schedule Trigger` in the search bar and select the **Schedule Trigger** node.
3. Keep or rename the node to `Schedule Trigger`.

---

### Step 3: Configure Schedule Rule 1 (Simple Daily Interval)
*First, we will set up a simple schedule to run daily at 9:00 AM.*
1. Double-click the **Schedule Trigger** node to open its configuration panel.
2. In the **Schedules** parameter section, click **Add Schedule**.
3. Set the parameters for this schedule rule:
   *   **Trigger Interval:** Select `Days` (or `Every Day` depending on your version).
   *   **Days Interval:** Set to `1` (which triggers every day).
   *   **Time:** Set to `09:00` (representing 9:00 AM).
4. Do not close the configuration panel yet.

---

### Step 4: Configure Schedule Rule 2 (Custom Weekday Cron Schedule)
*Now, we will add a second schedule rule using custom cron syntax to trigger the workflow every weekday (Monday through Friday) at 8:30 AM.*
1. While still inside the Schedule Trigger configuration, click **Add Schedule** to create a second rule.
2. Set the parameters for this new schedule rule:
   *   **Trigger Interval:** Select `Custom (Cron Expression)` or `Custom`.
   *   **Cron Expression:** Enter the standard 5-field cron syntax:
     ```
     30 8 * * 1-5
     ```
3. **Cron Syntax Explanation:**
   *   `30`: Minute (runs at the 30th minute of the hour).
   *   `8`: Hour (runs at the 8th hour of the day, i.e., 8:00 AM).
   *   `*`: Day of month (runs every day of the month).
   *   `*`: Month (runs every month of the year).
   *   `1-5`: Day of week (runs Monday through Friday; where 1 is Monday and 5 is Friday).
4. Close the configuration panel.

---

### Step 5: Add and Configure the Log Execution Node
*We will connect the Schedule Trigger to an Edit Fields (Set) node to format and capture the execution timestamp dynamically.*
1. Click the output connector (`+` icon) on the right edge of the **Schedule Trigger** node.
2. Search for and select the **Edit Fields (Set)** node.
3. Rename the node to `Log Execution`.
4. Double-click the node to open the configuration panel.
5. In the **Fields to Set** section, click **Add Field** and select **String**.
6. Set the following parameters:
   *   **Name:** `executionTime`
   *   **Value:** Click the expression gear icon or type the following expression:
     ```javascript
     {{ $now.toFormat('yyyy-MM-dd HH:mm:ss') }}
     ```
     *(This references the current date/time using the Luxon-based global `$now` variable and formats it into a readable timestamp).*
7. Close the configuration panel.

---

### Step 6: Test and Verify the Workflow Manually
1. Click the large orange **Test workflow** button at the bottom-center of the canvas.
2. All nodes in your workflow should turn green, indicating a successful manual test run.
3. Double-click the `Log Execution` node and inspect the **JSON** output.
4. The output must contain a single JSON object containing the `executionTime` field:
   ```json
   [
     {
       "executionTime": "2026-06-24 12:30:00"
     }
   ]
   ```
5. Click **Save** in the top-right corner to save your changes.

---

### Step 7: Activate the Workflow (Optional but Recommended)
*To let the Schedule Trigger run automatically in the background on its defined intervals, you must activate it.*
1. Locate the **Active** toggle switch in the top-right corner of the editor.
2. Toggle the switch to **Active / On**.
3. Now, n8n's background scheduler will monitor the schedules and run the workflow automatically daily at 9:00 AM and weekdays at 8:30 AM.
