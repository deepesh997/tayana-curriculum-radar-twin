> [!NOTE]
> **Working Solution & Workflow Reference**:
> This topic is fully implemented and tested in the Power Platform solution package **`Aish_1_0_0_2`**.
> * Solution Archive: [Aish_1_0_0_2.zip](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Aish_1_0_0_2.zip)
> * Workflow JSON: [Solution/Workflows/ECommerceOrderProcessor*.json](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Solution/Workflows)
> * Publisher Prefix: `crd6a_`

# Test Plan: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 3: E-Commerce Order & Fulfillment Platform

This document outlines the testing scenarios and verification steps required to validate the compliance and reliability of the E-Commerce Order & Fulfillment cloud flow.

---

### 1. Preconditions Checklist

Before executing the test cases, verify that the following configurations are complete:
1.  **Database state:** Table `crd6a_productinventory` is populated with product `PROD-102` (Stock Quantity = `12`).
2.  **OneDrive Setup:** Relative folder path `/PowerAutomateWork/Orders/SyncLogs/` is created.
3.  **Dataverse Setup:** Entity `crd6a_orderaudit` exists with columns `crd6a_orderid`, `crd6a_customeremail`, `crd6a_total`, and choice fields.
4.  **Outlook Access:** An active Outlook inbox is configured to verify notification receipt.
5.  **Solution Context:** Flow is built inside the Solution and saved with zero Flow Checker compilation warnings.

---

### 2. Detailed Test Cases Table

| Test ID | Test Scenario | Preconditions | Test Input / Actions | Test Data | Expected Results | Actual Results (Placeholder) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **TC-001** | Happy Path: Order Ingest & Fulfillment Success | Product `PROD-102` has stock = 12; API returns payment success (200). | Trigger POST Webhook with valid order. | `{"OrderID": "ORD-1111", "ProductID": "PROD-102", "Quantity": 5, "CustomerEmail": "buyer@test.com", "TotalPrice": 747.50}` | 1. Flow runs successfully.<br>2. Dataverse `Tbl_Fulfillments` has a new row.<br>3. Stock drops from 12 to 7.<br>4. Dataverse registers status `Success`.<br>5. Outlook confirmation delivered. | |
| **TC-002** | Negative Path: Inventory Shortage | Product `PROD-102` has stock = 7 (from TC-001). Request 10. | Trigger POST Webhook with request > stock. | `{"OrderID": "ORD-2222", "ProductID": "PROD-102", "Quantity": 10, "CustomerEmail": "buyer@test.com", "TotalPrice": 1495.00}` | 1. Flow branches to OutOfStock.<br>2. Dataverse inventories remain unchanged.<br>3. Dataverse registers status `OutOfStock`.<br>4. Shortage email sent. | |
| **TC-003** | Negative Path: Payment Validation Failure | API endpoint simulates billing fail (status 404). | Trigger POST Webhook with payment-failed order. | `{"OrderID": "ORD-9999", "ProductID": "PROD-101", "Quantity": 1, "CustomerEmail": "buyer@test.com", "TotalPrice": 299.99}` | 1. Flow branches to PaymentFailed.<br>2. Dataverse inventories remain unchanged.<br>3. Dataverse registers status `PaymentFailed`.<br>4. Failure notification sent. | |
| **TC-004** | Boundary Path: Pipeline Try-Catch Error Log | Simulate Microsoft Dataverse connection downtime. | Trigger POST Webhook and force Dataverse timeout. | `{"OrderID": "ORD-3333", "ProductID": "PROD-102", "Quantity": 1, "CustomerEmail": "buyer@test.com", "TotalPrice": 149.50}` | 1. Flow hits error scope.<br>2. Catch scope writes exception logs to OneDrive.<br>3. Dataverse status set to `SystemError`. | |
| **TC-005** | Boundary Path: Negative Quantity Payload | Inbound Webhook receives invalid payload parameter. | Trigger POST Webhook with negative stock request. | `{"OrderID": "ORD-4444", "ProductID": "PROD-102", "Quantity": -2, "CustomerEmail": "buyer@test.com", "TotalPrice": -299.00}` | 1. Flow validation checks fail.<br>2. Dataverse remains unchanged.<br>3. Flow exits gracefully. | |

---

### 3. Required Test Scenarios

#### 3.1 Verification & Audit Dataverse Table Schema Configurations
Open Power Apps Maker Portal > Tables > `ProductInventory` (`crd6a_productinventory`) and `Fulfillments`:

| Column Display Name | Schema / Logical Name | Data Type | Expected Value (TC-001) |
| :--- | :--- | :--- | :--- |
| **ProductID** | `crd6a_productid` | Single Line of Text | `PROD-101` |
| **StockQuantity** | `crd6a_stockquantity` | Whole Number | Deducted by ordered Quantity |
| **FulfillmentStatus** | `crd6a_fulfillmentstatus` | Choice | `Success` (in OrderAudits table) |

#### 3.2 Verification of OneDrive Audit Logs
1.  Navigate to your OneDrive -> `/PowerAutomateWork/Orders/SyncLogs/`.
2.  Open file `order_failures.txt`.
3.  Verify that a timestamped log entry exists matching the failed Order ID from `TC-004`.

#### 3.3 Flow Checker Audit
1.  Open the cloud flow in the Power Automate designer.
2.  Click **Flow Checker** in the top navigation panel.
3.  Verify that the compiler returns:
    ```json
    {
        "Errors": 0,
        "Warnings": 0
    }
    ```
