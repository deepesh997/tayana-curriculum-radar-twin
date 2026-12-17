# 📘 Project 5: BizMetrics Analyst — Financial & Sales Intelligence
## Concept Guide (`concept_guide.md`)
### Lead Course Director: Deepesh Jain

---

### 1. Why Native Data Analysis (Code Interpreter) Is Mandatory for Math
Large Language Models predict next tokens—they are **not** calculators. When asked to sum 200 rows of revenue or compute refund rates directly from text, an LLM will frequently hallucinate plausible-looking wrong numbers.  
In ChatGPT Plugins & Skills, enabling **Data Analysis** forces the assistant to write and execute real **Python (`pandas` / `matplotlib`)** code inside a sandboxed container, guaranteeing 100% verifiable arithmetic and publication-ready charts.

### 2. Governance & Confidentiality Rules
* **Verify Before Reporting:** Every total, percentage, and anomaly must come from executed Python output, never mental estimation.
* **Zero Fabricated Forecasts:** Distinguish observed historical metrics from speculative projections.

---

### Architectural Flow Diagram
```mermaid
flowchart LR
    CSV["sample_sales_data.csv"] --> Py["Python Code Interpreter<br>(pandas + matplotlib)"]
    Py --> Calc["Exact Sums: Net = Gross - Refunds"]
    Py --> Anom["Flag Refund Rate > 10%"]
    Py --> Chart["Labeled PNG Bar/Trend Chart"]
```

### Common Production Failure Modes & How This Project Solves Them
| Failure Mode | Why Standard Prompts Fail | How `BizMetrics Analyst Pilot` Prevents It |
| :--- | :--- | :--- |
| **Inconsistent Output / Drift** | Ad-hoc prompts produce different structures every run. | Packages deterministic rules & templates inside `bizmetrics-analytics`. |
| **Hallucination on Gaps** | Base LLMs guess missing rules from general training data. | Grounds strictly in `sample_sales_data.csv` and refuses unlisted claims. |
| **Security / Injection** | Untrusted user text or files hijack model behavior. | Enforces passive-data-only boundaries & explicit refusal rules. |

