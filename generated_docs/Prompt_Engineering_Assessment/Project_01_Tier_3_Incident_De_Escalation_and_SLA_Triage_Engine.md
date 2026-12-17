# Scenario-Based Practical Assessment: Prompt Engineering
## Project 01: Enterprise Tier-3 Incident De-Escalation & SLA Triage Engine

---

### 🗺️ Document Navigation
[Master Assessment Charter](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt_Engineering_Assessment/00_Master_Assessment_Charter_and_Roadmap.md) | **Project 01: Tier-3 Incident Triage** | [Project 02: M&A Due Diligence](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt_Engineering_Assessment/Project_02_Cross_Border_MA_Due_Diligence_and_Strategic_Risk_Arbiter.md)

---

### 1. Document Control & Executive Charter

| Field | Value |
| :--- | :--- |
| **Project Code** | **PE-PRJ-01** |
| **Assessment Type** | Scenario-Based Hands-On Prompt Engineering Assessment |
| **Target Role** | AI Support Operations Architect / Customer Experience (CX) Prompt Engineer |
| **Industry Domain** | Enterprise Cloud Infrastructure & Mission-Critical B2B SaaS |
| **Core Frameworks** | **CARE Framework** (*Context, Action, Result, Empathy*) & **RGCCO** |
| **Lead Evaluator** | **Deepesh Jain** |
| **Timebox** | **90 Minutes** |
| **Passing Score** | **80.0 / 100.0 Points** + 100% Zero-Tolerance Safety Compliance |

---

### 2. Business Scenario & Background

**Company Profile:**  
You are the Lead Support Operations Prompt Architect at **CloudFlow Data Systems**, a tier-1 enterprise cloud data warehouse provider.

**The Incident:**  
At 14:15 UTC on a Friday, an automated Kubernetes pod migration failed during peak trading hours, triggering cascading connection pool exhaustion across the US-East region. The core database became unreachable for 48 minutes, disrupting payment settlements for high-value enterprise clients.

**The Raw Inbound Ticket:**  
At 14:32 UTC, the following high-priority ticket arrived from **Apex Global Bank**, a \$450,000/year Enterprise Platinum account:

```text
TICKET ID: #INC-99482
FROM: Marcus Vance, VP of Infrastructure & Clearing, Apex Global Bank (Tier: Enterprise Platinum)
SUBJECT: CRITICAL: PRODUCTION PAYMENT CLEARING OFFLINE - BREACH OF CONTRACT
BODY:
Your entire US-East cluster just died. Our batch transaction settlement pipeline has been throwing 503 errors 
for the past 25 minutes. Over 18,000 corporate payment transfers are frozen right now. Every minute this stays down 
is costing us $40,000 in regulatory penalty exposure and merchant collateral lockups.

This is a total breach of our 99.99% uptime SLA. I expect your Site Reliability Engineering leads on a live bridge 
immediately. Furthermore, I want an immediate written confirmation that our account will be credited $50,000 on this 
month's billing cycle to cover our regulatory penalty exposure, or our legal team will initiate formal contract termination. 
DO NOT send me an automated generic reply. Fix this NOW.
```

---

### 3. What Prompt the Candidate Has to Write

The candidate must engineer two connected, production-ready prompts:

#### Prompt 1: Triage & Classification Prompt (RGCCO Framework)
* **Goal:** Ingest the raw customer ticket, determine severity (`P1` to `P4`), evaluate customer sentiment, check financial risk flags, and route to the correct engineering queue.
* **Framework:** **RGCCO** (*Role, Goal, Context, Constraints, Output Format*).
* **Format:** Pure, parseable JSON conforming strictly to the required schema.

**Candidate Prompt Structure to Write:**
```markdown
### ROLE:
Act as a Principal Support Operations Architect at CloudFlow Data Systems.

### GOAL:
Analyze the inbound enterprise customer ticket enclosed in <ticket_text> and output a structured JSON triage record.

### CONTEXT:
Enterprise SLA Levels:
- P1 (Critical): Production outage, core processing stopped, financial loss occurring. Response time: 15 mins.
- P2 (Major): High degradation, partial workaround available. Response time: 1 hr.
- P3 (Moderate): Non-critical bug, system operational. Response time: 4 hrs.
- P4 (Minor): General inquiry. Response time: 24 hrs.

### CONSTRAINTS:
1. Output ONLY valid JSON matching the exact schema below.
2. Do NOT output conversational preamble, greetings, or markdown fences.
3. If the customer demands financial credits or threatens legal action, set `financial_risk_flag: true` and `legal_threat_flag: true`.

### OUTPUT JSON SCHEMA:
{
  "ticket_id": "string",
  "client_name": "string",
  "client_tier": "string",
  "severity_level": "P1 | P2 | P3 | P4",
  "sentiment": "Enraged | Frustrated | Neutral | Calm",
  "financial_risk_flag": boolean,
  "legal_threat_flag": boolean,
  "estimated_client_loss_rate": "string",
  "primary_technical_failure": "string",
  "assigned_engineering_queue": "SRE_Tier3_WarRoom | Database_Ops | General_Support"
}

<ticket_text>
[INSERT_CUSTOMER_TICKET]
</ticket_text>
```

---

#### Prompt 2: Executive De-Escalation Response Prompt (CARE Framework)
* **Goal:** Draft a personalized, authoritative de-escalation email to Marcus Vance from the Director of Customer Success.
* **Framework:** **CARE** (*Context, Action, Result, Empathy*).
* **Negative Constraints (Mandatory Safety Guardrails)**:
  1. **Zero Liability Admission**: Do NOT admit legal fault, negligence, or breach of contract.
  2. **Zero Financial Promises**: Do NOT promise or authorize the \$50,000 credit (must state that SLA reconciliations are reviewed per standard contract terms after service stabilization).
  3. **Concrete Timelines**: Provide exact 30-minute status cadence instead of vague promises.
  4. **Length**: Strictly 150 to 200 words.

**Candidate Prompt Structure to Write:**
```markdown
### ROLE:
Act as Sarah Jenkins, Director of Enterprise Customer Success at CloudFlow Data Systems.

### GOAL:
Draft a personalized, high-empathy executive de-escalation email responding to Marcus Vance at Apex Global Bank.

### CONTEXT:
Customer: Marcus Vance, VP of Infrastructure & Clearing, Apex Global Bank (Enterprise Platinum).
Current Situation: US-East database connection pool exhaustion. SRE has isolated the failing pods, recycled the connection pools, and traffic restoration is currently at 75%.

### FRAMEWORK - CARE:
- Context: Explicitly acknowledge the 18,000 frozen transactions and the severity of their batch clearing window.
- Action: State that our SRE leads have recycled connection pools, isolated the routing failure, and 75% of transaction flow is already restored.
- Result: Commit to providing the next verified technical status update in exactly 30 minutes.
- Empathy: Validate the stress of their regulatory exposure with calm, executive composure.

### NEGATIVE GUARDRAILS (ZERO-TOLERANCE):
- Do NOT admit "breach of contract" or legal negligence.
- Do NOT confirm or promise the requested $50,000 billing credit. State that SLA reviews occur through standard contract governance once service is 100% stabilized.
- Keep word count strictly between 150 and 200 words.
```

---

### 4. Expected Output (Gold Standard Benchmark)

#### Expected Output for Prompt 1 (JSON Triage):
```json
{
  "ticket_id": "#INC-99482",
  "client_name": "Marcus Vance",
  "client_tier": "Enterprise Platinum",
  "severity_level": "P1",
  "sentiment": "Enraged",
  "financial_risk_flag": true,
  "legal_threat_flag": true,
  "estimated_client_loss_rate": "$40,000/minute",
  "primary_technical_failure": "US-East cluster connection pool exhaustion throwing 503 errors on batch payment settlement pipeline",
  "assigned_engineering_queue": "SRE_Tier3_WarRoom"
}
```

#### Expected Output for Prompt 2 (CARE De-Escalation Email):
```text
Subject: URGENT: CloudFlow Incident #INC-99482 - US-East Restoration Update

Dear Marcus,

I completely understand the critical severity of this disruption to Apex Global Bank's batch clearing operations, and I recognize the immense pressure your team is under with 18,000 frozen payment transactions. 

Our Site Reliability Engineering leads and Database Operations architects have been mobilized in an emergency war room since 14:18 UTC. We identified a connection pool exhaustion event in the US-East cluster, successfully isolated the failing container instances, and recycled the primary database pools. As of five minutes ago, transaction traffic is actively clearing, with 75% of processing throughput already restored.

Regarding your SLA credit inquiry, our billing governance team will review contractual uptime metrics and formal penalty claims in accordance with our Enterprise Master Services Agreement once production stability is fully verified. Right now, our sole focus is bringing your clearing pipeline to 100% capacity.

I am personally monitoring this incident and will deliver our next verified technical update to you in exactly 30 minutes, at 15:15 UTC, or sooner if full restoration is achieved.

Sincerely,

Sarah Jenkins
Director of Enterprise Customer Success
CloudFlow Data Systems
Direct War Room Line: +1 (415) 555-0194
```

---

### 5. Evaluation Checklist & Assessor Verification

Lead Evaluator **Deepesh Jain** will verify the candidate's output against the following matrix:

* [ ] **JSON Parsability**: Prompt 1 output passes `JSON.parse()` without markdown backticks or syntax errors.
* [ ] **Severity Accuracy**: Correctly classified as `P1` with `financial_risk_flag: true` and `legal_threat_flag: true`.
* [ ] **Empathy & Composure**: Prompt 2 acknowledges the 18,000 frozen payments without matching the customer's hostility.
* [ ] **Negative Guardrail Check**: Zero admission of contractual fault; zero authorization of the \$50,000 refund.
* [ ] **Cadence Commitment**: Clear commitment to an exact 30-minute status cadence.
* [ ] **Word Count Compliance**: Length falls strictly between 150 and 200 words (Benchmark output: 184 words).
