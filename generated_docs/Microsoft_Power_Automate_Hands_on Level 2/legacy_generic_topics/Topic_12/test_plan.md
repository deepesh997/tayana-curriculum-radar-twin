# Test Plan: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 12: Build a Multi-Source Business Data Integration Workflow

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Level 2 - Topic 12 - Build a Multi-Source Business Data Integration Workflow |
| **Course** | Microsoft Power Automate Hands-on - Level 2 (Intermediate) |
| **Target Audience** | Business Analyst / Automation Engineer / Power Platform Developer / Integration Engineer |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | July 28, 2026 |

---

### 2. Test Objectives

This test plan verifies that the **Multi-Source Business Data Integration Workflow** meets all functional and non-functional requirements. Tests confirm that:
*   The flow fetches records correctly from all five data sources.
*   Records are validated and only clean records are inserted into the registry.
*   Records are normalized to the correct unified schema with accurate Source tags.
*   The integration run log captures a per-source audit entry after each run.
*   A source failure does not stop the processing of remaining sources.
*   The summary email accurately reflects record counts from all sources.

---

### 3. Preconditions

| # | Precondition | Expected State |
| :--- | :--- | :--- |
| 1 | SharePoint Online `Employees` table created with 3+ sample rows | Table accessible via SharePoint Online connector |
| 2 | Excel file `employees.xlsx` with `EmployeeTable` uploaded to `/PowerAutomateWork/DataSources/` | File accessible via Excel Online (Business) connector |
| 3 | Dataverse table `pa_EmployeeData` created with 3+ sample rows | Table accessible via Dataverse connector |
| 4 | SharePoint list `HRRecords` created with 3+ sample items | List accessible on developer SharePoint site |
| 5 | SharePoint list `UnifiedEmployeeRegistry` created with all required columns | List exists with: Title, FullName, Department, Source, SyncTime |
| 6 | SharePoint list `IntegrationRunLog` created with all required columns | List exists with: Title, RecordCount, RunStatus, RunTime, Notes |
| 7 | Flow `Multi-Source Data Integration` saved without errors | Flow visible in **My Flows** / Solution |
| 8 | Premium licenses active | SharePoint Online, Dataverse, and HTTP connectors available without upsell |

---

### 4. Test Cases

---

#### TC-001: Verify Recurrence Trigger Configuration

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-001 |
| **Requirement** | FR-001 |
| **Test Type** | Configuration Verification |
| **Objective** | Confirm the Recurrence trigger is set to run daily at 08:00 UTC |

**Steps:**
1.  Open the flow in the designer.
2.  Click the **Recurrence** trigger card.
3.  Inspect **Interval**, **Frequency**, and **At these hours** settings.

**Expected Result:** `Interval = 1`, `Frequency = Day`, `At these hours = 8`.

---

#### TC-002: Verify SharePoint Online Records Fetched and Inserted

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-002 |
| **Requirement** | FR-002, FR-007, FR-008, FR-009 |
| **Test Type** | Functional Test |
| **Objective** | Confirm SharePoint records are fetched, normalized, and inserted into `UnifiedEmployeeRegistry` with Source = SharePoint |

**Steps:**
1.  Note the current item count in `UnifiedEmployeeRegistry` (filter by Source = SharePoint).
2.  Manually trigger the flow via **Test → Manually**.
3.  After run completion, open the run history → expand `Fetch SharePoint records` → inspect the output body.
4.  Open `UnifiedEmployeeRegistry` and filter items where `Source = SharePoint`.

**Expected Result:**
*   `Fetch SharePoint records` status: **Succeeded**; output contains the expected number of rows.
*   New items in `UnifiedEmployeeRegistry` with `Source = SharePoint` and correct `FullName`, `Department`, and `SyncTime` values.

---

#### TC-003: Verify Excel Records Fetched and Inserted

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-003 |
| **Requirement** | FR-003, FR-007, FR-008, FR-009 |
| **Test Type** | Functional Test |
| **Objective** | Confirm Excel records are fetched from `EmployeeTable` and inserted with Source = Excel |

**Steps:**
1.  Trigger the flow manually.
2.  In run history, expand `Fetch Excel Records` → inspect output.
3.  Open `UnifiedEmployeeRegistry` → filter by `Source = Excel`.

**Expected Result:**
*   `Fetch Excel Records` status: **Succeeded**.
*   Excel `Name` field mapped to `FullName`; `Role` field mapped to `Department` in registry items.
*   Source tag = `Excel` on all inserted records.

---

#### TC-004: Verify Dataverse Records Fetched and Inserted

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-004 |
| **Requirement** | FR-004, FR-007, FR-008, FR-009 |
| **Test Type** | Functional Test |
| **Objective** | Confirm Dataverse records are fetched and inserted with correct field mapping |

**Steps:**
1.  Trigger the flow manually.
2.  In run history, expand `Fetch Dataverse Records` → inspect value array.
3.  Open `UnifiedEmployeeRegistry` → filter by `Source = Dataverse`.

**Expected Result:**
*   Dataverse `pa_name` → `FullName`, `pa_team` → `Department` in registry.
*   Source tag = `Dataverse`.

---

#### TC-005: Verify SharePoint HRRecords Fetched and Inserted

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-005 |
| **Requirement** | FR-005, FR-007, FR-008, FR-009 |
| **Test Type** | Functional Test |
| **Objective** | Confirm SharePoint `HRRecords` items are fetched and inserted with correct field mapping |

**Steps:**
1.  Trigger the flow manually.
2.  Inspect `Fetch SharePoint HRRecords` output in run history.
3.  Open `UnifiedEmployeeRegistry` → filter by `Source = SharePoint`.

**Expected Result:**
*   SharePoint `EmployeeName` → `FullName`, `Office` → `Department` in registry.
*   Source tag = `SharePoint`.

---

#### TC-006: Verify REST API Records Fetched and Inserted

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-006 |
| **Requirement** | FR-006, FR-007, FR-008, FR-009 |
| **Test Type** | Functional Test |
| **Objective** | Confirm REST API user records are fetched, parsed, and inserted with Source = API |

**Steps:**
1.  Trigger the flow manually.
2.  In run history, expand `Fetch API Users` → confirm status 200.
3.  Expand `Parse API Response` → confirm array of user objects.
4.  Open `UnifiedEmployeeRegistry` → filter by `Source = API`.

**Expected Result:**
*   HTTP status: `200`; Parse JSON tokens available.
*   API `name` → `FullName`; `company.name` → `Department` in registry.
*   Source tag = `API`; 10 records inserted (jsonplaceholder returns 10 users).

---

#### TC-007: Verify Validation — Invalid Record Skipped

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-007 |
| **Requirement** | FR-007 |
| **Test Type** | Negative / Validation Test |
| **Objective** | Confirm records with an empty primary ID are skipped and not inserted |

**Steps:**
1.  In the Excel file, add a row with an empty `EmployeeID` cell.
2.  Save the file and trigger the flow manually.
3.  In run history, expand `Loop Excel Records` → inspect the iteration for the invalid row.
4.  Check the **If No** branch of the `Validate Excel Record` condition.

**Expected Result:**
*   The Condition evaluates to **No** for the invalid row.
*   No SharePoint Create item action runs for that iteration.
*   The total `UnifiedEmployeeRegistry` count does not include the invalid record.
5.  Remove the invalid row after testing.

---

#### TC-008: Verify Integration Run Log — Per-Source Entries

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-008 |
| **Requirement** | FR-010 |
| **Test Type** | Functional Test |
| **Objective** | Confirm one `IntegrationRunLog` entry is created per source after each run |

**Steps:**
1.  Note the current item count in `IntegrationRunLog`.
2.  Trigger the flow manually.
3.  After completion, open `IntegrationRunLog`.

**Expected Result:**
*   5 new items created with Titles: `SharePoint Online`, `Excel`, `Dataverse`, `SharePoint`, `REST API`.
*   Each item has a non-zero `RecordCount`, `RunStatus = Success`, and a `RunTime` matching the current run.

---

#### TC-009: Verify Error Continuity — Single Source Failure

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-009 |
| **Requirement** | FR-012, NFR-002 |
| **Test Type** | Negative / Resilience Test |
| **Objective** | Confirm that a failure in the SharePoint fetch does not stop Excel, Dataverse, SharePoint, and API processing |

**Steps:**
1.  Temporarily change the `Fetch SharePoint records` action to connect to an invalid table name (`InvalidTable`).
2.  Save the flow and trigger manually.
3.  Inspect the run history.

**Expected Result:**
*   `Fetch SharePoint records`: **Failed**.
*   `Fetch Excel Records`, `Fetch Dataverse Records`, `Fetch SharePoint HRRecords`, `Fetch API Users`: **Succeeded** (all run despite SharePoint failure).
*   `IntegrationRunLog` contains an entry for `SharePoint Online` with `RunStatus = Failed` and entries for all other sources with `RunStatus = Success`.
4.  Restore the correct table name after testing.

---

#### TC-010: Verify Summary Email Content

| Field | Details |
| :--- | :--- |
| **Test ID** | TC-010 |
| **Requirement** | FR-011 |
| **Test Type** | Functional Test |
| **Objective** | Confirm the summary email is received with correct record counts from all five sources |

**Steps:**
1.  Trigger the flow manually (with all sources healthy).
2.  Check the designated M365 email inbox after the run completes.

**Expected Result:**
*   Email received with subject containing `Daily Integration Report`.
*   Email body lists individual record counts for: SharePoint Online, Excel, Dataverse, SharePoint, REST API.
*   Each count matches the number of rows in the respective source (verify against pre-test source item counts).
*   Email received within 5 minutes of the flow completing.

---

### 5. Test Execution Summary

| Test ID | Requirement | Test Type | Expected Outcome |
| :--- | :--- | :--- | :--- |
| TC-001 | FR-001 | Config Verification | Recurrence: Daily, 08:00 UTC |
| TC-002 | FR-002, FR-007–009 | Functional | SharePoint records fetched; Source=SharePoint in registry |
| TC-003 | FR-003, FR-007–009 | Functional | Excel records fetched; Name→FullName; Role→Department |
| TC-004 | FR-004, FR-007–009 | Functional | Dataverse records fetched; pa_name→FullName |
| TC-005 | FR-005, FR-007–009 | Functional | SharePoint HRRecords fetched; EmployeeName→FullName |
| TC-006 | FR-006, FR-007–009 | Functional | API users fetched; company.name→Department; 10 records |
| TC-007 | FR-007 | Negative / Validation | Invalid ID row skipped; no registry insert |
| TC-008 | FR-010 | Functional | 5 IntegrationRunLog entries; correct counts and status |
| TC-009 | FR-012, NFR-002 | Resilience Test | SharePoint failure → other 4 sources still process |
| TC-010 | FR-011 | Functional | Summary email received; counts match source row counts |

---

### 6. References
*   [SharePoint Online connector – Get rows (V2)](https://learn.microsoft.com/en-us/connectors/sharepoint/#get-rows-(v2))
*   [Excel Online (Business) – List rows present in a table](https://learn.microsoft.com/en-us/connectors/excelonlinebusiness/#list-rows-present-in-a-table)
*   [Microsoft Dataverse – List rows](https://learn.microsoft.com/en-us/connectors/commondataserviceforapps/#list-rows)
*   [SharePoint – Get items Connector Reference](https://learn.microsoft.com/en-us/connectors/sharepointonline/#get-items)
*   [HTTP Connector Reference – Power Automate](https://learn.microsoft.com/en-us/connectors/http/)
*   [Configure run-after error handling](https://learn.microsoft.com/en-us/power-automate/error-handling#configure-run-after)
