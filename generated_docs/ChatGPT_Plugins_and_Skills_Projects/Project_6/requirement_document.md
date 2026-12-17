# 📋 Project 6: SAP P2P Guide — Enterprise ERP Functional Support
## Requirement Document (`requirement_document.md`)
### Lead Course Director: Deepesh Jain

---

### 1. Business Scenario
**Organization:** Global Manufacturing Procurement Ops  
**Problem:** Buyers and AP clerks raise 300+ internal support tickets monthly asking which SAP T-code to use, why an invoice is blocked for price variance, and who approves Purchase Requisitions above `$10,000`.

### 2. Specifications & Requirements
| Dimension | Specification |
| :--- | :--- |
| **Plugin Name** | `SAP P2P Functional Guide Pilot` |
| **Skill Identifier** | `p2p-guide` |
| **Reference File** | `references/P2P_Process_Guide.md` |
| **External Tools** | **None** (Strictly guidance-only; live SAP RFC/OData writes barred) |

1. **FR-1 (T-Code & Process Guidance):** Map user tasks to exact SAP T-codes (`ME51N`, `ME21N`, `MIGO`, `MIRO`) with `[P2P Guide, Section X]` citations.
2. **FR-2 (Approval Matrix & Tolerance):** Quote exact PR approval thresholds and the `±5%` / `$100` 3-way match tolerance.
3. **NFR-1 (No Live Ledger Postings):** Never claim to have released a blocked invoice, posted a GR, or approved a PO.
