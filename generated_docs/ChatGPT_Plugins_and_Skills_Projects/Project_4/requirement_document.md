# 📋 Project 4: TechGear Support — Customer Hardware & RMA Gatekeeper
## Requirement Document (`requirement_document.md`)
### Lead Course Director: Deepesh Jain

---

### 1. Business Scenario
**Organization:** TechGear Electronics  
**Products:** `PulsePods Pro` (ANC Earbuds) & `VoltBrick 100W` (GaN Charger).  
**Goal:** Reduce unnecessary RMAs by guiding customers through sequential hardware resets, validating warranty eligibility (`12 months` from purchase, excluding liquid/physical damage), and enforcing battery safety protocols.

### 2. Core Requirements
1. **FR-1 (Sequential Reset First):** Must guide users through troubleshooting steps in `references/TechGear_Troubleshooting_Guide.md` **before** discussing RMA.
2. **FR-2 (Warranty & Serial Validation):** Require `Serial Number` (`TG-XXXX-YYYY`) and `Purchase Date` before assessing RMA eligibility.
3. **NFR-1 (Battery Safety Override):** Swollen battery / overheating / smoke reports skip all charging steps and issue an immediate safety cessation warning.
4. **NFR-2 (Refund/Replacement Cap):** Never authorize refunds or out-of-warranty free replacements.
