> [!NOTE]
> **Working Solution & Workflow Reference**:
> This topic is fully implemented and tested in the Power Platform solution package **`Aish_1_0_0_2`**.
> * Solution Archive: [Aish_1_0_0_2.zip](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Aish_1_0_0_2.zip)
> * Workflow JSON: [Solution/Workflows/PriceIntelligencePipeline*.json](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Solution/Workflows)
> * Publisher Prefix: `crd6a_`

# Test Plan: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 9: Real-Time Price & Competitor Intelligence Platform

This document outlines the testing scenarios and verification steps required to validate the compliance and reliability of the Price & Competitor Intelligence cloud flow.

---

### 1. Preconditions Checklist

Before executing validation runs, verify that the following configurations are complete:
1.  **Database Configuration:** Table `crd6a_productcatalog` is provisioned and seeded with the test catalog.
2.  **OneDrive Setup:** Relative folder path `/PowerAutomateWork/Pricing/SyncLogs/` is created.
3.  **Dataverse Setup:** Entity `crd6a_priceintelligencealert` exists with columns `crd6a_productsku`, `crd6a_deviationpercent`, `crd6a_alertstatus`, and alert date.
4.  **Outlook Access:** An active Outlook inbox is configured to receive alert emails.
5.  **Solution Context:** Flow compiles successfully with zero warnings inside Flow Checker.

---

### 2. Detailed Test Cases Table

| Test ID | Test Scenario | Preconditions | Test Input / Actions | Test Data | Expected Results | Actual Results (Placeholder) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **TC-001** | Happy Path: Competitor Price is Equal or Higher | Product SKU 3 (OurPrice = 19.99). Competitor API returns body = "25.00". | Run scheduled flow manually; check Dataverse. | Dataverse SKU: `3`<br>Our price: `19.99`<br>Competitor Price: `25.00` | 1. Flow processes successfully.<br>2. Dataverse `crd6a_competitorpricehistory` record has PriceDifference = `0.00`.<br>3. Dataverse logs outcome `Normal`. | |
| **TC-002** | Negative Path: Competitor Under-Cut Alerts | Product SKU 2 (OurPrice = 149.50). Competitor API returns body = "120.00". | Run scheduled flow manually; check warning alerts. | Dataverse SKU: `2`<br>Our price: `149.50`<br>Competitor Price: `120.00` | 1. Price difference computed = `29.50`. Deviation: `19.73%`.<br>2. Dataverse history updates with `PriceDifference = 29.50`.<br>3. Dataverse registers a warning audit row status `ActionRequired`.<br>4. Outlook alert email delivered. | |
| **TC-003** | Boundary Path: Target API Timeout / Gateway Offline | Simulate API downtime (point HTTP card to broken URL). | Run scheduled flow manually; check error scopes. | Dataverse catalog seeded. | 1. HTTP metric charge returns 404/Timeout.<br>2. Flow switches to Catch scope.<br>3. Exception logged to `pricing_failures.txt`. | |
| **TC-004** | Boundary Path: Dataverse repository Offline | Simulates database gateway disconnection. | Run scheduled flow manually; verify timeout. | Dataverse Gateway disconnected. | 1. Initial Dataverse OData filter query fails.<br>2. Flow logs pipeline crash.<br>3. Execution halts gracefully. | |

---

### 3. Required Test Scenarios

#### 3.1 Verification & Audit Dataverse Table Schema Configurations
Open Power Apps Maker Portal > Tables > `CompetitorPriceHistory` (`crd6a_competitorpricehistory`) and verify pricing audits:

| Column Display Name | Schema / Logical Name | Data Type | Expected Value (TC-001 Under-Cut) |
| :--- | :--- | :--- | :--- |
| **AuditID** | `crd6a_auditid` | Single Line of Text | `AUD-xxxxxxxx` |
| **ProductSKU** | `crd6a_productsku` | Single Line of Text | `SKU-001` |
| **CompetitorName** | `crd6a_competitorname` | Single Line of Text | Parsed competitor name |
| **CompetitorPrice** | `crd6a_competitorprice` | Currency / Decimal | `120.00` |
| **PriceDifference** | `crd6a_pricedifference` | Currency / Decimal | `179.99` |


#### 3.2 Verification of Dataverse Alert Rows
1.  Open the Power Apps Maker Portal.
2.  Navigate to table `PriceIntelligenceAlerts`.
3.  Verify that a compliance row exists with:
    *   **ProductSKU:** `2`
    *   **DeviationPercent:** `19.73`
    *   **AlertStatus:** `ActionRequired`

#### 3.3 Verification of OneDrive Exception Logs
1.  Navigate to OneDrive -> `/PowerAutomateWork/Pricing/SyncLogs/`.
2.  Open file `pricing_failures.txt`.
3.  Verify that a timestamped crash log entry exists matching `TC-003`.

#### 3.4 Compiler Flow Checker Verification
1.  Open the flow designer.
2.  Verify that Flow Checker returns:
    ```json
    {
        "Errors": 0,
        "Warnings": 0
    }
    ```
