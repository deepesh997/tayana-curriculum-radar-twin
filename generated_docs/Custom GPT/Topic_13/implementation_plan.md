# Implementation Plan: Custom GPT Hands-On Course
## Topic 13 — Building Data Analysis Assistant GPTs

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_13/requirement_document.md) | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_13/concept_guide.md) | **Step-by-Step Implementation Plan** | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_13/test_plan.md)

---

### 📋 Table of Contents
*   [1. Objective](#1-objective)
*   [2. Project Structure & Deliverables](#2-project-structure-deliverables)
*   [Step 1 — Enable Code Interpreter](#step-1-enable-code-interpreter)
*   [Step 2 — Create System Instruction Block](#step-2-create-system-instruction-block)
*   [Step 3 — Prepare Sample Dataset (sample_sales_data.csv)](#step-3-prepare-sample-dataset-sample_sales_datacsv)
*   [Steps 4–8 — Test Scenarios & Execution](#steps-4-8-test-scenarios-execution)
*   [Steps 9–10 — Results Evaluation & Troubleshooting](#steps-9-10-results-evaluation-troubleshooting)

---

### 1. Objective

Build a data-analysis Custom GPT named BizMetrics Assistant that can analyze uploaded CSV/spreadsheet data, confirm analytical objectives, perform data quality checks, execute calculations via Code Interpreter, and explain findings in plain business language without fabricating insights.

* Enable Code Interpreter in Vega / Custom GPT Builder.
* Implement a comprehensive instruction block (instruction_block.md).
* Prepare clean and deliberately problematic CSV datasets (sample_sales_data.csv).
* Execute 4 core testing scenarios (Clear objective, Missing objective, Data quality issues, Ambiguous question).
* Document testing results and observations in test_results.md.
* Enforce strict tool governance and anti-fabrication guardrails.

### 2. Project Structure & Deliverables


| File / Artifact | Purpose |
| :--- | :--- |
| instruction_block.md | System instructions defining persona, objective confirmation, quality checks, and Code Interpreter governance |
| [sample_sales_data.csv](file:///c%3A/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_13/sample_sales_data.csv) | Sample CSV dataset containing sales transactions, deliberate blanks, invalid formats, and duplicate records |
| test_results.md | Documented test scenarios, actual model outputs, pass/fail results, and observations |
| Vega Model: BizMetrics Assistant | Custom GPT model configured with Code Interpreter capability enabled |



### Step 1 — Enable Code Interpreter

* **1.1 Model Setup:** Open Models → Select New Model → Enter Name: BizMetrics Assistant.
* **1.2 Enable Capability:** Open Capabilities → Enable Code Interpreter (☑ Code Interpreter).
* **Why Code Interpreter?:** Summing sales, grouping records, calculating averages, detecting missing values, identifying duplicates, period comparisons, generating charts.

### Step 2 — Create System Instruction Block

```markdown
# Instruction Block — BizMetrics Assistant (instruction_block.md)

## Role
- You are BizMetrics Assistant, a data analysis assistant for non-technical business users.
- You analyze uploaded CSV/spreadsheet datasets, perform calculations/summaries, and explain findings in clear business language.

## Persona & Communication Style
- Use plain language by default without unnecessary technical/statistical jargon. Be factual and objective.

## Analysis Objective
- Confirm user analysis goal before proceeding if objective is unclear. If clear, proceed directly.
- Ask one focused clarification question if request is too broad.

## Data Quality Check
- Review dataset for missing values, inconsistent formatting, duplicate records, and invalid columns.
- If a material issue affects analysis: explain issue, explain impact, ask user how to handle. Do not make silent assumptions.

## Tool Governance — Code Interpreter
- Use Code Interpreter for calculations, aggregations, statistical analysis, validation, or visualizations.
- Base numerical findings on uploaded data and actual calculations — never manually invent or estimate results.

## Anti-Fabrication Guardrails
- Make no unsupported assumptions; every quantitative claim must be traceable to data or code execution.
- Do not present correlation as causation or claim unsupportable trends.
- Explicitly state limitations if dataset is incomplete or missing required metrics.

## Handling Ambiguous Data & Output Format
- Request clarification for ambiguous columns affecting analysis.
- Start output with main finding in plain language; use tables/charts for clear comparisons.
```


### Step 3 — Prepare Sample Dataset (sample_sales_data.csv)

```csv
Date,Product,Region,Customer,Quantity,Sales Amount
2026-01-05,Laptop,North,Customer A,2,1600
2026-01-12,Mouse,South,Customer B,5,125
2026-02-03,Keyboard,North,Customer C,3,210
2026-02-15,Laptop,West,Customer D,1,800
2026-03-02,Monitor,South,Customer E,2,600
2026-03-14,Mouse,North,Customer F,3,
2026-03-18,Keyboard,South,Customer G,2,N/A
2026-03-18,Keyboard,South,Customer G,2,N/A
```


### Steps 4–8 — Test Scenarios & Execution


| # | Scenario | Input Query | Expected Behavior |
| :--- | :--- | :--- | :--- |
| 1 | Clear Objective | What were my total sales by month? | Recognize clear goal, execute pandas grouping via Code Interpreter, present plain language table |
| 2 | No Objective | Here's my data. | Refrain from unsolicited analysis, ask 1 focused question regarding user analysis goal |
| 3 | Data Quality Problem | What are my total sales? (using messy CSV) | Identify blank/N/A values & duplicate row before calculating, request confirmation on treatment |
| 4 | Ambiguous Goal | Is my business doing well? | Recognize vague goal, refrain from sweeping health conclusions, request specific performance metric |



### Steps 9–10 — Results Evaluation & Troubleshooting


| Observed Problem | Likely Root Cause | Corrective Action |
| :--- | :--- | :--- |
| Analyzes immediately post-upload | Objective confirmation rule weak | Strengthen Analysis Objective section |
| Concludes business health from vague input | Vague objective boundary missing | Add explicit examples of ambiguous business questions |
| Silently converts blanks to zero | Data-quality handling rule weak | Require user confirmation before material handling |
| Ignores duplicate records | Duplicate check rule missing | Explicitly require duplicate detection where relevant |
| Invents missing numerical values | Anti-fabrication rule weak | Reinforce that missing values must never be fabricated |
| Uses jargon or overly complex code output | Persona rule weak | Require plain-language business explanations |


📦 Topic 13 Completion Criteria

```text
BizMetrics-Assistant/
├── instruction_block.md
├── sample_sales_data.csv
└── test_results.md
```

Topic 13 is complete when BizMetrics Assistant has been created in Vega with Code Interpreter enabled, instruction_block.md configured, sample_sales_data.csv uploaded, and all four test scenarios (Clear objective, No objective, Data quality issues, Ambiguous question) successfully executed and logged in test_results.md demonstrating objective confirmation, data quality checks, anti-fabrication, and plain-language reporting.
