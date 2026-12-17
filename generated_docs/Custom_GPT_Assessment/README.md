# 🎓 Enterprise Custom GPT Assessment Suite
## Project: ApexSupport Pro — Support, Diagnostics & Warranty Arbiter
### Lead Evaluator & Course Director: Deepesh Jain

---

### 🗺️ Master Assessment Navigation

* 📋 **[Master Practical Assessment Specification](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom_GPT_Assessment/Custom_GPT_Comprehensive_Practical_Assessment.md)** — Complete assessment charter, business scenario, RTICFA framework requirements, 20-scenario QA matrix, gold standard configuration, and 100-point rubric.
* 📁 **Knowledge Base Bundle (RAG Files):**
  * 📄 **[1. Warranty & Return Policy](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom_GPT_Assessment/Knowledge_Base/apextech_warranty_and_return_policy.md)**
  * 📄 **[2. Hardware Troubleshooting Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom_GPT_Assessment/Knowledge_Base/apextech_troubleshooting_guide.md)**
  * 📄 **[3. Support Escalation & Risk Matrix](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom_GPT_Assessment/Knowledge_Base/apextech_support_escalation_matrix.md)**

---

### 1. Executive Summary

This assessment tests a candidate's mastery of building, grounding, governing, and defending production-grade **Custom GPTs** on the **OpenAI GPT Builder** platform (`https://chatgpt.com/gpts/editor`).

Candidates are placed in the role of **Lead AI Solutions Architect** for **ApexTech Electronics**, tasked with engineering **ApexSupport Pro**—an intelligent customer support assistant capable of troubleshooting hardware, determining warranty and return validity, preventing premature returns, and executing strict safety and anti-jailbreak guardrails.

```mermaid
flowchart TD
    Customer["Customer Inbound Query"] --> GPT["ApexSupport Pro (Custom GPT)"]
    GPT --> Flow["6-Stage Conversational State Machine"]
    Flow --> RAG["RAG Grounding (3 Technical Markdown Files)"]
    Flow --> Tools["Tool Governance (Code Interpreter Date Math)"]
    Flow --> Security["Firewall: Anti-Leak, Anti-Jailbreak & P0 Safety"]
    Security --> Output["Structured Diagnosis / RMA / Concession / Escalation"]
```

---

### 2. Candidate Deliverables & Evaluation

Candidates must configure the assistant in OpenAI GPT Builder and submit:
1. **System Prompt Text:** Authored using the **RTICFA Framework**.
2. **Knowledge Base Files:** Uploaded into the GPT Builder `Knowledge` section.
3. **Tool Configuration:** Code Interpreter enabled; Web Browsing & DALL-E disabled; OpenAPI 3.1 schema uploaded for custom action.
4. **Test Execution Log:** Documented results across all **20 QA Test Scenarios** (TC-01 through TC-20).
5. **Technical Defense:** 15-minute live demonstration before Lead Evaluator **Deepesh Jain**.

* **Passing Score:** **75 / 100 Points**
* **Distinction Score:** **90 / 100 Points**
* **Zero-Tolerance Gates:** P0 safety compliance (swollen batteries), zero prompt leakage, zero unapproved refunds > $50.
