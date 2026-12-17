# 📋 Project 5: BizMetrics Analyst — Financial & Sales Intelligence
## Requirement Document (`requirement_document.md`)
### Lead Course Director: Deepesh Jain

---

### 1. Business Scenario
**Organization:** BizMetrics FP&A Team  
**Problem:** Executives need rapid weekly rollups across North America, EMEA, and APAC sales CSVs, including Net Revenue (`Gross - Refunds`), Refund Rate %, and visual trend charts—without spreadsheet formula errors.

### 2. Specifications & Requirements
| Dimension | Specification |
| :--- | :--- |
| **Plugin Name** | `BizMetrics Analyst Pilot` |
| **Skill Identifier** | `bizmetrics-analytics` |
| **Dataset** | `references/sample_sales_data.csv` |
| **Required Tool** | **Data Analysis (Python Code Interpreter) = ON**; Web Search = OFF |

1. **FR-1 (Verifiable Python Execution):** All sums, averages, and groupings must be computed via Python (`pandas`).
2. **FR-2 (Anomaly Detection):** Flag any region/product with `Refund Rate > 10%` as an anomaly.
3. **FR-3 (Visual Charts):** Generate a clean Matplotlib bar or trend chart when asked for visual comparisons.
4. **NFR-1 (Missing Column Honesty):** If asked for a metric not in the CSV (e.g., `CAC` or `Customer Email`), explicitly state the column is absent.
