# Test Plan: Microsoft AI Builder Hands-On Course
## Topic 7: Object Detection for Inventory Management

---

### 1. Test Strategy & Objectives
Verify that the `HO07 - Visual Inventory Stock Auditor` flow triggers on image arrival, invokes the custom object detection model, iterates over detected items, and writes inventory audit logs to Dataverse.

---

### 2. Test Matrix

| Test ID | Test Scenario | Input Photo | Expected Output | Status |
| :--- | :--- | :--- | :--- | :--- |
| **TC-701** | Multi-Object Inventory Photo | Photo with 3 pallets and 2 helmets | Array length = 5; 5 Dataverse rows created with confidence $> 0.80$. | Ready |
| **TC-702** | Empty Shelf Photo | Photo with no pallets or helmets | Array length = 0; flow completes successfully without loop errors. | Ready |
| **TC-703** | Distant / Low Light Photo | Dimly lit warehouse shot | Items detected with lower confidence; coordinates mapped accurately. | Ready |
| **TC-704** | Security Audit Verification | Flow execution run history | Image payload and coordinate arrays masked in logs. | Ready |

---

### 3. Acceptance Sign-Off Checklist
- [ ] Object detection model trained with 15+ images per tag and published.
- [ ] Model achieves $\ge 75\%$ mAP precision.
- [ ] Flow triggers upon photo upload in SharePoint.
- [ ] Bounding boxes and confidence decimals are extracted.
- [ ] Dataverse records accurately reflect detected item counts.