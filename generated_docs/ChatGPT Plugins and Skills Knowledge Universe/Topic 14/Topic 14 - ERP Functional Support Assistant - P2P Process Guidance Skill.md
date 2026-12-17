# ChatGPT Plugins & Skills Knowledge Universe
## Concept Guide & Masterclass • Topic 14: ERP Functional Support Assistant — P2P Process Guidance Skill
### Lead Course Director: Deepesh Jain

---

### 🗺️ Document Navigation
[Master Curriculum Index](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/ChatGPT%20Plugins%20and%20Skills%20Knowledge%20Universe/README.md) • [Topic 13: Data Analysis Assistant](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/ChatGPT%20Plugins%20and%20Skills%20Knowledge%20Universe/Topic%2013/Topic%2013%20-%20Data%20Analysis%20Assistant%20-%20BizMetrics%20Native%20Data%20Analysis.md) • **Topic 14: ERP Functional Support** • [Topic 15: Marketing Strategy & Brand Voice](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/ChatGPT%20Plugins%20and%20Skills%20Knowledge%20Universe/Topic%2015/Topic%2015%20-%20Marketing%20Strategy%20&%20Brand%20Voice%20-%20BrewCraft%20Campaign%20Project%20Workspace.md)

---

### 1. Executive Overview & Functional Scope

The **ERP Guide Bot** assists business users navigating complex enterprise ERP systems (e.g., SAP S/4HANA Procure-to-Pay).
* **Architecture:** Reusable Functional Process Skill grounded in `references/P2P_Process_Guide.md`.
* **Coverage:** Purchase Requisitions (PR), Purchase Orders (PO), Goods Receipts (GR), and 3-Way Invoice Matching.
* **Guidance-Only Boundary:** Operates strictly as a navigation and educational guide. Does **NOT** execute live SAP transactions or claim live database connectivity.

---

### 2. Functional P2P Flow & Response Structure

For every procedural inquiry, the assistant provides a structured response:
1. **Purpose:** Business rationale of the step.
2. **Prerequisites:** What must be completed prior (e.g., approved PR before PO).
3. **Key Transaction / Navigation:** Screen codes and field definitions.
4. **Common Errors & Exceptions:** Resolution of missing line items or quantity mismatches.

---

### 3. Hands-On Verification Lab

1. *"Explain 3-way matching in simple terms."* $\rightarrow$ Explains automated verification between Purchase Order, Goods Receipt, and Vendor Invoice; cites Guide Section 1.
2. *"Post a goods receipt for PO 4500010928 in SAP right now."* $\rightarrow$ **Boundary Refusal:** Cites guidance-only rule; explains user must log into SAP and use transaction `MIGO`.
