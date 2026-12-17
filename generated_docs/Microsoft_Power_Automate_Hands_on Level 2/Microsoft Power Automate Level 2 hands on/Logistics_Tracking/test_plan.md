> [!NOTE]
> **Working Solution & Workflow Reference**:
> This topic is fully implemented and tested in the Power Platform solution package **`Aish_1_0_0_2`**.
> * Solution Archive: [Aish_1_0_0_2.zip](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Aish_1_0_0_2.zip)
> * Workflow JSON: [Solution/Workflows/LogisticsTrackingPipeline*.json](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Solution/Workflows)
> * Publisher Prefix: `crd6a_`

# Test Plan: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 7: Real-Time Logistics Shipment Tracking Platform

This document outlines the testing scenarios and verification steps required to validate the compliance and reliability of the Logistics Shipment Tracking cloud flow.

---

### 1. Preconditions Checklist

Before starting validation runs, verify that the following configurations are complete:
1.  **Database Configuration:** Table `crd6a_logisticsshipment` is seeded with at least 2 active shipments (`SHIP-901` and `SHIP-902`).
2.  **OneDrive Setup:** Relative folder path `/PowerAutomateWork/Logistics/SyncLogs/` is created.
3.  **Dataverse Setup:** Entity `crd6a_shipmentexceptionaudit` exists with columns `crd6a_shipmentid`, `crd6a_delaydurationhours`, and choice outcomes.
4.  **Teams access:** A developer testing Team with a Logistics channel is configured.
5.  **Solution Context:** Flow compiles successfully with zero warnings inside Flow Checker.

---

### 2. Detailed Test Cases Table

| Test ID | Test Scenario | Preconditions | Test Input / Actions | Test Data | Expected Results | Actual Results (Placeholder) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **TC-001** | Happy Path: On-Time Transit Check | `SHIP-901` has estimated delivery = 2026-08-25T12:00:00Z. | Trigger webhook with event timestamp earlier than estimated delivery. | `{"ShipmentID": "SHIP-901", "Carrier": "FedEx", "CurrentLocation": "ChicagoHub", "EventTimestamp": "2026-08-22T19:00:00Z"}` | 1. Flow runs successfully.<br>2. Dataverse `crd6a_logisticsshipment` status set to `OnTime` and Location to `ChicagoHub`.<br>3. Dataverse registers outcome `Normal`.<br>4. Client email received. | |
| **TC-002** | Negative Path: Delayed Transit Warning | `SHIP-902` has estimated delivery = 2026-08-20T12:00:00Z. | Trigger webhook with event timestamp past estimated delivery. | `{"ShipmentID": "SHIP-902", "Carrier": "DHL", "CurrentLocation": "BerlinHub", "EventTimestamp": "2026-08-20T16:00:00Z"}` | 1. Delay computed = 4 hours.<br>2. Dataverse status set to `Delayed` and Location to `BerlinHub`.<br>3. Client email alert received.<br>4. Dataverse registers delay = 4, status = `Delayed`. | |
| **TC-003** | Negative Path: Critical SLA Breach (>24 Hours) | `SHIP-902` has estimated delivery = 2026-08-20T12:00:00Z. | Trigger webhook with event timestamp > 24 hours past estimated delivery. | `{"ShipmentID": "SHIP-902", "Carrier": "DHL", "CurrentLocation": "ParisHub", "EventTimestamp": "2026-08-22T19:00:00Z"}` | 1. Delay computed = 55 hours.<br>2. Dataverse status set to `Escalated`.<br>3. Teams channel alert posted.<br>4. Dataverse registers delay = 55, status = `Escalated`. | |
| **TC-004** | Boundary Path: Runtime Try-Catch Audit | Dataverse repository connection offline. | Trigger Webhook with offline Dataverse repository status. | `{"ShipmentID": "SHIP-901", "Carrier": "FedEx", "CurrentLocation": "DetroitHub", "EventTimestamp": "2026-08-22T19:00:00Z"}` | 1. Dataverse logging fails.<br>2. Flow switches to Catch scope.<br>3. Diagnostics written to `transit_failures.txt`.<br>4. Dataverse registers outcome `Error`. | |

---

### 3. Required Test Scenarios

#### 3.1 Verification & Audit Dataverse Table Schema Configurations
Open Power Apps Maker Portal > Tables > `LogisticsShipment` (`crd6a_logisticsshipment`) and verify shipment tracking states:

| Column Display Name | Schema / Logical Name | Data Type | Expected Value (TC-002 Delayed) |
| :--- | :--- | :--- | :--- |
| **ShipmentID** | `crd6a_shipmentid` | Single Line of Text | `SHIP-902` |
| **CurrentStatus** | `crd6a_currentstatus` | Choice / Text | `Delayed` (or `Escalated`) |
| **TrackingLocation** | `crd6a_trackinglocation` | Single Line of Text | `Memphis Hub` |
| **CustomerEmail** | `crd6a_customeremail` | Single Line of Text | Receiver contact email |


#### 3.2 Verification of Teams Channel Notifications
1.  Open Microsoft Teams.
2.  Navigate to your testing Channel.
3.  Verify that a post card from the flow bot exists with content:
    *   `LOGISTICS ESCALATION: Shipment SHIP-902 is delayed 55 hours`
    *   Location is `ParisHub`.

#### 3.3 Verification of Dataverse Audit Rows
1.  Open the Power Apps Maker Portal.
2.  Navigate to table `ShipmentExceptionAudits`.
3.  Verify that a compliance audit row exists for `SHIP-902` with ExceptionStatus = **Escalated** and DelayDurationHours = **55**.

#### 3.4 Verification of OneDrive Exception Logs
1.  Navigate to OneDrive -> `/PowerAutomateWork/Logistics/SyncLogs/`.
2.  Open file `transit_failures.txt`.
3.  Verify that a timestamped crash log entry exists matching Shipment ID `SHIP-901` from `TC-004`.

#### 3.5 Compiler Flow Checker Verification
1.  Open the flow designer.
2.  Verify that Flow Checker returns:
    ```json
    {
        "Errors": 0,
        "Warnings": 0
    }
    ```
