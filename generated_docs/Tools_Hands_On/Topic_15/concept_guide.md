# Concept Guide: Tools Hands-On Course
## Topic 15: Scrupp Integration (LinkedIn Lead & Email Extraction)

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_15/requirement_document.md) | **Concept Guide** | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_15/implementation_plan.md) | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_15/test_plan.md)

---

This concept guide details Scrupp's async crawler engine, business email discovery algorithms, and database synchronization pipelines.

---

### 1. Sourcing & Enrichment Architecture
The Scrupp API acts as a gateway to automated browser agents that crawl search results, retrieve target profile details, and verify emails before returning the structured data.

```mermaid
graph TD
    subgraph Client Application
        n8n[n8n Workflow / Client]
    end
    subgraph Scrupp Cloud Gateway
        API[API Gateway]
        Queue[Export Job Queue]
        Crawlers[Headless Crawler Workers]
        Enrich[Email Discovery Engine]
        DB[Task Output Database]
    end
    subgraph Target Networks
        LI[LinkedIn Sales Navigator]
        SMTP[Corporate Mail Servers]
    end

    n8n -->|1. POST /exports| API
    API -->|2. Queue Job| Queue
    Queue -->|3. Scrape search listings| Crawlers
    Crawlers -->|4. Navigate search results| LI
    Crawlers -->|5. Return Profile Metadata| Queue
    Queue -->|6. Verify emails| Enrich
    Enrich -->|7. SMTP Ping checks| SMTP
    Queue -->|8. Save final JSON/CSV| DB
    Queue -->|9. Webhook: export.completed| n8n
    n8n -->|10. GET /exports/{id}| API
    API -->|11. Return Candidates list| n8n
```

---

### 2. Core Concepts & Definitions

#### 2.1 Sales Navigator Search Scraping
LinkedIn Sales Navigator uses advanced parameters (seniority, industry, geo-location, keywords) to narrow down candidate matches.
*   These filters are represented by a long query string in the browser address bar.
*   Scrupp's API accepts this URL directly, saving you from needing to write custom browser selectors or handle page pagination.

#### 2.2 Corporate Email Sourcing Logic
Once candidate names and companies are extracted, Scrupp identifies their work emails:
*   **Domain Lookup:** Finds the company's official domain name.
*   **Pattern Mapping:** Analyzes common structures (e.g., `f.last@company.com`, `first@company.com`).
*   **SMTP Handshake Verification:** Sends a test ping to the target mail server without delivering an email, verifying if the mailbox exists.

#### 2.3 Email Verification States
*   **`verified`:** The target email server confirmed the mailbox exists. Safe to send.
*   **`catch_all`:** The server accepts all messages before routing them internally, meaning validity cannot be guaranteed.
*   **`invalid`:** The mailbox does not exist or has been deleted.

---

### 3. API Payload Structuring
Standard formats for API requests and response parameters:

#### 3.1 Create Export Job Request (POST)
*   Endpoint: `POST https://api.scrupp.com/v1/exports`
*   Body:
    ```json
    {
      "search_url": "https://www.linkedin.com/sales/search/people?query=(filters%3Acount%3D10)",
      "enrich_emails": true
    }
    ```

#### 3.2 Output Record JSON Array Item
```json
{
  "first_name": "Sarah",
  "last_name": "Jenkins",
  "job_title": "HR Manager",
  "company_name": "Acme Corp",
  "email": "sarah.jenkins@acme.com",
  "email_status": "verified",
  "profile_url": "https://www.linkedin.com/in/sarah-jenkins"
}
```

---

### 4. Constraints & Best Practices
*   **Asynchronous Processing:** Sourcing runs can take several minutes. Workflows should rely on webhook notifications rather than polling the GET endpoint frequently.
*   **Credit Budgets:** Email lookup tasks cost additional credits. Configure your n8n workflow to filter out low-priority prospects before triggering queries to stay within budget limits.
