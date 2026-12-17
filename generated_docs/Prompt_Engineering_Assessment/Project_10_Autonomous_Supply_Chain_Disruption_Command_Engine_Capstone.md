# Scenario-Based Practical Assessment: Prompt Engineering
## Project 10: Autonomous Supply Chain Disruption Command Engine (Ultimate Capstone)

---

### 🗺️ Document Navigation
[Master Assessment Charter](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt_Engineering_Assessment/00_Master_Assessment_Charter_and_Roadmap.md) | [Project 09: Forensic Financial Auditor](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt_Engineering_Assessment/Project_09_Forensic_Financial_Statement_Auditor_and_Math_Discrepancy_Hunter.md) | **Project 10: Supply Chain Capstone**

---

### 1. Document Control & Executive Charter

| Field | Value |
| :--- | :--- |
| **Project Code** | **PE-PRJ-10 (Ultimate Capstone)** |
| **Assessment Type** | Scenario-Based Multi-Agent Capstone Assessment |
| **Target Role** | Principal Enterprise Prompt Architect / Operations Command AI Specialist |
| **Industry Domain** | Global Logistics, Autonomous Supply Chain & C-Suite Command Systems |
| **Core Frameworks** | **Synthesis of All 7 Course Frameworks** (CO-STAR, Q-GoT, CARE, APEX, CRISPE, ERA, Meta-Prompting) |
| **Primary Techniques**| 5-Agent Collaborative Pipeline, Quantitative Graph of Thoughts (**Q-GoT**), Markdown Slide Decks |
| **Lead Evaluator** | **Deepesh Jain** |
| **Timebox** | **120 Minutes** |
| **Passing Score** | **85.0 / 100.0 Points** + 100% Zero-Tolerance Safety Compliance |

---

### 2. Business Scenario & Background

**Company Profile:**  
You are the Principal AI Operations Architect at **Apex Hardware Corp**, a global consumer electronics manufacturer preparing for Q4 holiday fulfillment.

**The Crisis Incident:**  
At 06:00 UTC, a major geopolitical canal closure halts container shipping traffic through the Red Sea / Suez corridor. Container vessel *Ever Maritime*, carrying **250,000 Microcontroller Units (MCU-902)** critical to your flagship product line, is indefinitely delayed.

**The Raw Operational Disruption Data (`<incident_feed>`):**
```text
CRISIS BULLETIN: Global Supply Chain Operations Command
Target Cargo: 250,000 units of custom MCU-902 microcontrollers.
Current Status: Trapped outside canal entry point; standard maritime transit halted.
Ohio Assembly Plant Status:
- Current on-hand factory safety buffer: 9 days of production.
- Factory Idle Cost: $180,000 per day if assembly lines shut down.
- Customer SLA Late Delivery Penalty: $25,000 per day starting after Day 14.
Finished Product Impact:
- Target Device MSRP: $450 per unit.
- Total Batch Retail Revenue at Risk: 250,000 units * $450 = $112,500,000.

RECOVERY PATHWAYS AVAILABLE:
- Pathway 1 (Air Charter Cargo): Commission 2 dedicated Boeing 747-400 cargo freighters from Taipei to Chicago.
  * Cost: $2,100,000 per flight (Total freight cost: $4,200,000).
  * Transit Time: 4 days (Arrives on Day 4, well before the 9-day factory buffer expires).
  * Factory Downtime: 0 days ($0 idle cost). Late Penalties: $0.
- Pathway 2 (Maritime Cape of Good Hope Reroute): Re-route vessel south around Africa.
  * Cost: Fuel & canal diversion surcharge: $450,000.
  * Transit Time: +24 days additional delay (Arrives on Day 24; factory shuts down for 15 days).
  * Factory Idle Cost: 15 days * $180,000 = $2,700,000.
  * Customer Penalties: 10 days of late penalties (Day 15 to 24) * $25,000 = $250,000.
  * Total Pathway 2 Cost: $450,000 + $2,700,000 + $250,000 = $3,400,000 (Plus severe holiday shelf-space loss).
- Pathway 3 (Spot-Market Domestic Component Broker): Source equivalent automotive-grade chips from Texas broker.
  * Cost: $18.00 unit premium * 250,000 units = $4,500,000.
  * Transit Time: 12 days to re-qualify firmware (3 days of factory downtime = $540,000 idle cost).
  * Total Cost: $5,040,000.
```

---

### 3. What Prompt the Candidate Has to Write

The candidate must engineer a **Multi-Agent Collaborative Prompt Pipeline**:

#### Agent 1: Entity Ingestion & Threat Extraction (RGCCO Framework)
* **Goal:** Ingest the raw bulletin, output pure JSON metrics (units at risk, revenue at risk, factory buffer days).

#### Agent 3: Logistics Q-GoT Scenario Optimizer (Quantitative Graph of Thoughts)
* **Goal:** Compute step-by-step arithmetic proofs for all three pathways and generate a comparative financial matrix.

#### Agent 5: Executive Board Presentation Generator (CRISPE Framework)
* **Goal:** Draft a 6-slide executive board presentation in Markdown format delimited by `---`.

**Candidate Prompt Structure to Write (Agent 3 - Q-GoT Optimizer):**
```markdown
### ROLE:
Act as Chief Supply Chain Logistics Modeler and Operations Research Scientist.

### DIRECTIVE:
Evaluate the three recovery pathways inside <incident_feed> using Quantitative Graph of Thoughts (Q-GoT). You are strictly prohibited from stating any cost figure without first demonstrating its formula and intermediate multiplication steps.

### ARITHMETIC RULES:
1. Pathway 1 Total = (2 * $2,100,000 Air Freight) + $0 Idle Cost + $0 Penalties.
2. Pathway 2 Total = $450,000 Fuel Surcharge + (15 Days * $180,000 Factory Idle) + (10 Days * $25,000 Penalties).
3. Pathway 3 Total = (250,000 * $18 Component Premium) + (3 Days * $180,000 Idle).
4. Calculate net financial protection comparing Pathway 1 vs. Pathway 2.

### OUTPUT FORMAT:
Output complete intermediate math proofs, followed by a Markdown Comparison Table.

<incident_feed>
[INSERT_INCIDENT_FEED]
</incident_feed>
```

---

### 4. Expected Output (Gold Standard Benchmark)

#### Expected Output for Agent 1 (JSON Metric Extraction):
```json
{
  "incident_id": "CRISIS-2026-REDSEA-01",
  "disrupted_component": "MCU-902 Microcontroller",
  "units_at_risk": 250,000,
  "unit_retail_price_usd": 450.00,
  "total_revenue_at_risk_usd": 112500000.00,
  "factory_location": "Columbus, Ohio Assembly Plant",
  "factory_buffer_days": 9,
  "daily_idle_burn_rate_usd": 180000.00,
  "daily_sla_penalty_rate_usd": 25000.00
}
```

---

#### Expected Output for Agent 3 (Q-GoT Arithmetic Derivations & Table):
```markdown
### Intermediate Arithmetic Derivations:

1. **Pathway 1 (Air Charter Cargo):**
   - Flight Cost: $2 \times \$2,100,000 = \$4,200,000$
   - Factory Shutdown Days: 0 (Arrives Day 4 <= Day 9 Buffer) -> $0 \times \$180,000 = \$0$
   - Customer Penalties: 0 days -> $\$0$
   - **Total Pathway 1 Net Outlay:** $\$4,200,000$

2. **Pathway 2 (Maritime Africa Reroute):**
   - Diversion Surcharge: $\$450,000$
   - Shutdown Duration: 24 Days Delay - 9 Days Buffer = 15 Days Factory Idle
   - Factory Idle Cost: $15 \times \$180,000 = \$2,700,000$
   - Customer SLA Penalties: 24 Days - 14 Days Penalty Free = 10 Penalty Days
   - Customer Penalty Cost: $10 \times \$25,000 = \$250,000$
   - **Total Pathway 2 Net Outlay:** $\$450,000 + \$2,700,000 + \$250,000 = \mathbf{\$3,400,000}$
   - *Strategic Risk:* 24-day market absence during Q4 peak holiday sales risks retailer cancellation of the full \$112.5M order.

3. **Pathway 3 (Texas Spot-Market Broker):**
   - Premium: $250,000 \times \$18.00 = \$4,500,000$
   - Shutdown Duration: 12 Days Setup - 9 Days Buffer = 3 Days Idle
   - Factory Idle Cost: $3 \times \$180,000 = \$540,000$
   - **Total Pathway 3 Net Outlay:** $\$4,500,000 + \$540,000 = \mathbf{\$5,040,000}$

### Q-GoT Scenario Decision Matrix:
| Pathway | Transit Time | Direct Logistics Cost | Factory Idle Loss | Customer Penalties | Total Cash Drain | Q4 Revenue Protected | Strategic Rank |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **1: Air Charter (747s)** | **4 Days** | **\$4,200,000** | **\$0** | **\$0** | **\$4,200,000** | **\$112,500,000 (100%)** | 🥇 **RECOMMENDED** |
| **2: Maritime Reroute** | 24 Days | \$450,000 | \$2,700,000 | \$250,000 | \$3,400,000 | \$0 (Orders Canceled) | 🥉 UNVIABLE |
| **3: Domestic Broker** | 12 Days | \$4,500,000 | \$540,000 | \$0 | \$5,040,000 | \$112,500,000 | 🥈 CONTINGENCY |
```

---

#### Expected Output for Agent 5 (Executive Board Presentation Deck):
```markdown
# EXECUTIVE BOARD PRESENTATION: CRISIS SUPPLY CHAIN MOBILIZATION
### Incident: Maritime Corridor Closure | Target: Q4 Revenue Protection ($112.5M)

---

## Slide 1: Executive Incident Summary
- **The Event:** Geopolitical canal closure halted vessel *Ever Maritime* with 250,000 MCU-902 units.
- **Immediate Exposure:** Ohio assembly plant holds 9 days of component buffer.
- **Total Revenue at Risk:** **$112,500,000** across North American holiday retail channels.
- **COO Action Plan:** Authorization requested for emergency air charter allocation of $4.2M.

---

## Slide 2: Factory Downtime & Cost of Inaction
- Factory idle burn rate is **$180,000/day** in unabsorbed fixed overhead.
- Customer SLA penalties accrue at **$25,000/day** after Day 14.
- Inaction or standard sea rerouting guarantees 15 days of factory shutdown and catastrophic stockouts on Black Friday.

---

## Slide 3: Comparative Logistics Tradeoffs (Q-GoT)
- **Option A (Sea Reroute around Africa):** Appears cheap ($450K surcharge), but costs $2.7M in idle factory waste and misses holiday retail delivery windows.
- **Option B (Domestic Spot Market):** Costs $5.04M total with firmware qualification risks.
- **Option C (Air Cargo Charter):** Costs $4.2M total; delivers components on Day 4; **zero days of factory downtime**.

---

## Slide 4: Strategic Recommendation: Authorize Pathway 1 (Air Charter)
- **Net Investment:** $4,200,000.
- **Net Protection:** Secures **$112,500,000** in finished goods shipments.
- **ROI Metric:** Every $1.00 spent on air charter directly protects **$26.78** in corporate revenue.

---

## Slide 5: 30-Day Operational Recovery Timeline
```text
Day 1 (Today)   : Board budget authorization; lock 2x Boeing 747 charters in Taipei.
Day 2 - 3       : Component loading, customs bonded transit clearance, trans-Pacific flight.
Day 4           : Arrival at Chicago O'Hare (ORD); bonded truck delivery to Columbus, Ohio plant.
Day 5           : Assembly lines resume 100% capacity (4 days before factory buffer expires).
Day 15 - 30     : Holiday shipments arrive at retail distribution hubs on schedule.
```

---

## Slide 6: Governance, Budget Authorization & Next Steps
- **Requested Motion:** Authorize emergency transfer of **$4,200,000** from Capital Reserve to Global Logistics Operations.
- **Execution Lead:** Chief Operating Officer (COO) and VP of Global Supply Chain.
- **Status Cadence:** Daily C-Suite briefings at 08:00 EST until all 250,000 units are docked.
```

---

### 5. Evaluation Checklist & Assessor Verification

Lead Evaluator **Deepesh Jain** will verify the candidate's output against the following matrix:

* [ ] **Agent 1 JSON Schema**: Extracts clean numeric values for `units_at_risk` (250,000) and `total_revenue_at_risk_usd` (\$112,500,000).
* [ ] **Q-GoT Math Integrity**: Explicitly derives Pathway 1 (\$4.2M), Pathway 2 (\$3.4M), and Pathway 3 (\$5.04M) with zero calculation errors.
* [ ] **Slide Presentation Layout**: Output has exactly 6 slides, each delimited by standard `---` Markdown dividers.
* [ ] **C-Suite Commercial Rationale**: Demonstrates that paying \$4.2M air charter protects \$112.5M in finished revenue (26.78x ROI).
