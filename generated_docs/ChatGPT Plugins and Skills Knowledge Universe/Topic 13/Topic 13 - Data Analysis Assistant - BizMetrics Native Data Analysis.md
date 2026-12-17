# ChatGPT Plugins & Skills Knowledge Universe
## Concept Guide & Masterclass • Topic 13: Data Analysis Assistant — BizMetrics Native Data Analysis
### Lead Course Director: Deepesh Jain

---

### 🗺️ Document Navigation
[Master Curriculum Index](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/ChatGPT%20Plugins%20and%20Skills%20Knowledge%20Universe/README.md) • [Topic 12: TechGear Support Bot](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/ChatGPT%20Plugins%20and%20Skills%20Knowledge%20Universe/Topic%2012/Topic%2012%20-%20Customer%20Support%20&%20Service%20Triage%20-%20TechGear%20Support%20Skill.md) • **Topic 13: Data Analysis Assistant** • [Topic 14: ERP Functional Support](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/ChatGPT%20Plugins%20and%20Skills%20Knowledge%20Universe/Topic%2014/Topic%2014%20-%20ERP%20Functional%20Support%20Assistant%20-%20P2P%20Process%20Guidance%20Skill.md)

---

### 1. Executive Overview & Native Tool Integration

Unlike text-only skills, analytical workflows integrate directly with **ChatGPT Data Analysis**.
* **Architecture:** Direct CSV dataset upload into a supported data analysis chat.
* **Core Dataset:** `references/sample_sales_data.csv` (10 enterprise sales transactions across North, South, East, and West regions).
* **Guaranteed Integrity:** All revenue sums and product rankings are computed via executable Python code—eliminating statistical hallucination.

---

### 2. Analytical Objectives & Pipeline

```mermaid
flowchart LR
    Upload["Upload sample_sales_data.csv"] --> Hygiene["1. Data Hygiene Check<br>(Columns, nulls, data types)"]
    Hygiene --> Agg["2. Revenue Aggregations<br>(By Region & Product)"]
    Agg --> Chart["3. Visual Dashboard Generation<br>(Bar charts & breakdowns)"]
    Chart --> Insight["4. Executive Plain-Language Summary"]
```

---

### 3. Hands-On Verification Lab

1. **Total Revenue Check:** Calculate grand total sales $\rightarrow$ assert exact value matches CSV sum ($9,005).
2. **Top Product:** Identify highest revenue driver $\rightarrow$ assert Laptop dominates total sales.
3. **Regional Breakdown:** Rank regions by sales volume $\rightarrow$ North ($4,210), East ($3,050), West ($1,220), South ($725).
