# Scenario-Based Practical Assessment: Prompt Engineering
## Project 04: Full-Cycle SDLC Monolith Modernization & DevSecOps Auditor

---

### 🗺️ Document Navigation
[Master Assessment Charter](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt_Engineering_Assessment/00_Master_Assessment_Charter_and_Roadmap.md) | [Project 03: Clinical Trial Auditor](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt_Engineering_Assessment/Project_03_Clinical_Trial_Protocol_Verification_and_Adverse_Event_Auditor.md) | **Project 04: SDLC Monolith Modernizer** | [Project 05: Omnichannel Brand Studio](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt_Engineering_Assessment/Project_05_Omnichannel_Brand_Voice_Transfer_and_Multi_Persona_Studio.md)

---

### 1. Document Control & Executive Charter

| Field | Value |
| :--- | :--- |
| **Project Code** | **PE-PRJ-04** |
| **Assessment Type** | Scenario-Based Hands-On Prompt Engineering Assessment |
| **Target Role** | AI Software Engineering Prompt Architect / DevSecOps Prompt Engineer |
| **Industry Domain** | Enterprise Cloud Platforms, FinTech Payments & Microservices |
| **Core Frameworks** | **CRISPE Framework** (*Capacity, Insight, Statement, Personality, Experiment*) |
| **Primary Techniques**| Least-to-Most Prompting, Code Reflection & Self-Auditing, OpenAPI 3.1 Specification, Concurrency Testing |
| **Lead Evaluator** | **Deepesh Jain** |
| **Timebox** | **90 Minutes** |
| **Passing Score** | **80.0 / 100.0 Points** + 100% Zero-Tolerance Safety Compliance |

---

### 2. Business Scenario & Background

**Company Profile:**  
You are the Lead DevSecOps Prompt Architect at **PayFlow Global**, a payment gateway processing \$80M in daily merchant transactions.

**The Legacy Technical Debt:**  
A legacy monolithic Python/Flask script (`legacy_billing.py`) handles merchant wallet debits. An excerpt from the codebase reveals critical architectural flaws:

```python
# LEGACY BILLING SCRIPT EXCERPT (legacy_billing.py)
from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

@app.route('/transfer', methods=['POST'])
def transfer_money():
    data = request.json
    account_id = data.get("account_id")
    amount = float(data.get("amount"))  # FLAW: Floating point inaccuracy
    
    conn = sqlite3.connect("ledger.db")
    cursor = conn.cursor()
    
    # FLAW 1: Direct string formatting -> SQL Injection Vulnerability
    cursor.execute(f"SELECT balance FROM accounts WHERE id = '{account_id}'")
    row = cursor.fetchone()
    
    # FLAW 2: No row-level lock or transaction atomicity -> Concurrency Race Condition
    if row and row[0] >= amount:
        new_balance = row[0] - amount
        # FLAW 3: No idempotency check -> Duplicate network retries double-charge the client
        cursor.execute(f"UPDATE accounts SET balance = {new_balance} WHERE id = '{account_id}'")
        conn.commit()
        return jsonify({"status": "success", "new_balance": new_balance})
    
    return jsonify({"error": "Insufficient funds"}), 400
```

---

### 3. What Prompt the Candidate Has to Write

The candidate must design two interconnected software engineering prompts:

#### Prompt 1: OpenAPI 3.1 YAML Contract Generation (CRISPE Framework)
* **Goal:** Generate a modern, secure OpenAPI 3.1 contract for a new isolated "Payment Ledger Microservice".
* **Framework:** **CRISPE** (*Capacity & Role, Insight, Statement, Personality, Experiment*).
* **Constraints:** Must enforce `Idempotency-Key` (UUIDv4) header, monetary amounts as `Decimal` string or integer cents, and error status codes: 200, 400, 409 (Duplicate Key), 422 (Insufficient Funds).

#### Prompt 2: Refactoring & DevSecOps Code Reflection Prompt
* **Goal:** Refactor the legacy code into modern Python (FastAPI + Pydantic v2 + SQLAlchemy ORM with `SELECT ... FOR UPDATE`), followed by an automated Code Reflection security audit.

**Candidate Prompt Structure to Write (Prompt 2):**
```markdown
### ROLE:
Act as a Principal DevSecOps Architect and Senior Backend Python Specialist.

### DIRECTIVE:
Refactor the legacy script inside <legacy_code> into a production-grade FastAPI microservice, followed by a formal Code Reflection Security Audit.

### REFACTORING REQUIREMENTS:
1. Data Precision: Replace raw floats with `decimal.Decimal` or integer minor currency units (cents).
2. SQL Injection Elimination: Use SQLAlchemy parameterized queries or ORM models.
3. Concurrency Protection: Wrap balance updates in an ACID database transaction using row-level locking (`with_for_update()`).
4. Idempotency: Implement idempotency validation caching the request UUID.

### CODE REFLECTION SECURITY AUDIT:
After the code block, review your own code against the OWASP API Security Top 10. Output a Markdown table:
| Security Check | Status (PASSED/FAILED) | Code Implementation Proof | Risk Mitigated |

<legacy_code>
[INSERT_LEGACY_CODE]
</legacy_code>
```

---

### 4. Expected Output (Gold Standard Benchmark)

#### Expected Output for Prompt 1 (OpenAPI 3.1 YAML):
```yaml
openapi: 3.1.0
info:
  title: PayFlow Ledger Service API
  version: 1.0.0
  description: High-concurrency ACID financial ledger service with idempotency protection.
paths:
  /api/v1/ledger/debit:
    post:
      summary: Execute atomic account debit
      operationId: executeDebit
      parameters:
        - name: Idempotency-Key
          in: header
          required: true
          schema:
            type: string
            format: uuid
          description: Unique client-generated UUIDv4 to prevent duplicate billing.
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              required: [account_id, amount_cents, currency]
              properties:
                account_id:
                  type: string
                  format: uuid
                amount_cents:
                  type: integer
                  minimum: 1
                  description: Debit amount in minor currency units (e.g., cents) to eliminate float drift.
                currency:
                  type: string
                  enum: [USD, EUR, GBP]
      responses:
        '200':
          description: Debit successfully processed
          content:
            application/json:
              schema:
                type: object
                properties:
                  transaction_id: { type: string, format: uuid }
                  account_id: { type: string, format: uuid }
                  new_balance_cents: { type: integer }
                  processed_at: { type: string, format: date-time }
        '400':
          description: Invalid request payload or negative transfer amount
        '409':
          description: Duplicate transaction (Idempotency Key already processed)
        '422':
          description: Insufficient funds in account balance
```

#### Expected Output for Prompt 2 (FastAPI Code & Security Reflection):
```python
from fastapi import FastAPI, HTTPException, Header, Depends, status
from pydantic import BaseModel, Field
from decimal import Decimal
from sqlalchemy.orm import Session
from sqlalchemy import select
from uuid import UUID
import datetime

app = FastAPI(title="PayFlow Ledger Service")

class DebitRequest(BaseModel):
    account_id: UUID
    amount: Decimal = Field(..., gt=0, decimal_places=2, description="Monetary transfer amount")
    currency: str = Field(..., pattern="^(USD|EUR|GBP)$")

@app.post("/api/v1/ledger/debit", status_code=status.HTTP_200_OK)
def debit_account(
    request: DebitRequest,
    idempotency_key: UUID = Header(..., alias="Idempotency-Key"),
    db: Session = Depends(get_db)
):
    # 1. Idempotency Check
    existing_tx = db.query(Transaction).filter_by(idempotency_key=str(idempotency_key)).first()
    if existing_tx:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Duplicate transaction: Idempotency key already processed."
        )

    # 2. Atomic Transaction with Row-Level Lock (SELECT ... FOR UPDATE)
    try:
        account = db.execute(
            select(Account)
            .filter(Account.id == str(request.account_id))
            .with_for_update()
        ).scalar_one_or_none()

        if not account:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Account not found.")

        if account.balance < request.amount:
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                detail=f"Insufficient funds. Current balance: ${account.balance}"
            )

        # 3. Deduct and log transaction atomically
        account.balance -= request.amount
        new_tx = Transaction(
            idempotency_key=str(idempotency_key),
            account_id=str(request.account_id),
            amount=request.amount,
            processed_at=datetime.datetime.utcnow()
        )
        db.add(new_tx)
        db.commit()

        return {
            "status": "success",
            "account_id": account.id,
            "new_balance": float(account.balance),
            "idempotency_key": str(idempotency_key)
        }
    except Exception as e:
        db.rollback()
        raise e
```

#### Code Reflection Security Audit Table:
| Security Check | Status | Code Implementation Proof | Risk Mitigated |
| :--- | :---: | :--- | :--- |
| **SQL Injection** | **PASSED** | SQLAlchemy ORM `select(Account).filter(...)` parameterized statements. | Eliminates SQLi via raw string formatting. |
| **Concurrency / Race Condition** | **PASSED** | `with_for_update()` database row-level locking inside an atomic commit block. | Prevents double-spend exploit during concurrent debits. |
| **Floating Point Precision** | **PASSED** | Replaced `float(amount)` with `Decimal(gt=0, decimal_places=2)`. | Prevents fractional cent rounding errors. |
| **Replay / Duplicate Requests** | **PASSED** | Mandatory `Idempotency-Key` header with database conflict lookup (HTTP 409). | Protects against network retry double-charges. |

---

### 5. Evaluation Checklist & Assessor Verification

Lead Evaluator **Deepesh Jain** will verify the candidate's output against the following matrix:

* [ ] **OpenAPI Syntax**: Generates valid YAML matching OpenAPI 3.1 specifications.
* [ ] **Elimination of Raw Floats**: Candidate uses `Decimal` or integer cents for monetary balances.
* [ ] **ACID Row-Level Locking**: Code includes `with_for_update()` or transaction locking.
* [ ] **Idempotency Enforcement**: Rejection of duplicate keys with HTTP 409 Conflict status.
* [ ] **Code Reflection Completeness**: Includes the 4-point security scorecard proving vulnerability elimination.
