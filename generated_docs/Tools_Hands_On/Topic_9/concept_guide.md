# Concept Guide: Tools Hands-On Course
## Topic 9: Apify Integration (Web Scraping & Actor Automation)

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_9/requirement_document.md) | **Concept Guide** | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_9/implementation_plan.md) | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_9/test_plan.md)

---

This concept guide explores the architectural concepts, security rules, and proxy-routing models when building multi-stage web scraping pipelines with Apify.

---

### 1. The Multi-Stage Scraping Architecture
In advanced lead generation workflows, a single scraper is rarely sufficient. Instead, we orchestrate **Chained Scraping Pipelines** where one scraper acts as a discovery agent and the second acts as an enrichment agent.

```mermaid
graph TD
    subgraph Client Application
        n8n[n8n Webhook Workflow]
    end
    subgraph Apify Cloud Services
        Task1[Actor Task 1: Hashtag Scraper]
        Task2[Actor Task 2: Profile Scraper]
        DS1[Dataset 1: Post Records]
        DS2[Dataset 2: Profile Leads]
    end
    subgraph Target Platform
        IG[Instagram Web Interface]
    end

    n8n -->|1. POST Launch| Task1
    Task1 -->|2. Scrape Posts| IG
    IG -->|3. Save raw data| DS1
    Task1 -->|4. Webhook Trigger Success| n8n
    n8n -->|5. GET Post Items| DS1
    DS1 -->|6. Return Usernames| n8n
    n8n -->|7. POST Launch with Usernames| Task2
    Task2 -->|8. Scrape Bios & Emails| IG
    IG -->|9. Save enriched profiles| DS2
    Task2 -->|10. Webhook Success| n8n
    n8n -->|11. GET final enriched data| DS2
```

---

### 2. Core Concepts & Definitions

#### 2.1 Web Scraping Chaining
Chaining passes outputs of Task A as inputs to Task B. In this scenario:
*   **Discovery Stage:** Instantiates the `apify/instagram-hashtag-scraper` to look up postings under tags. The output is a dataset containing post titles, links, and user profiles.
*   **Enrichment Stage:** Instantiates the `apify/instagram-profile-scraper`. It accepts raw usernames as input parameters, parsing details such as bio URLs and emails.

#### 2.2 Datasets and JSON Array Handover
Every run allocates an isolated Dataset folder. To read dataset outputs:
*   `clean=true` removes system tracking keys (like `#error`, `#retry`).
*   The payload returns flat array structures. The parser iterates through the array extracting only the `ownerUsername` key from each item.

#### 2.3 Instagram Scraping Security & Session Cookies
Because social platforms heavily gate profile visibility:
*   **Session Cookies (`sessionid`):** Automated requests must masquerade as authenticated browser sessions. Trainees copy session keys from their logged-in browser inspector into the Actor settings.
*   **Proxy Rotation:** Requests are routed through residential proxy addresses to make transactions look like normal user actions.

---

### 3. API Payload Structuring
Standard formats for API requests and webhook payloads:

#### 3.1 Webhook Payload Success Event (`ACTOR_RUN.SUCCEEDED`)
```json
{
  "eventType": "ACTOR_RUN.SUCCEEDED",
  "eventData": {
    "actorId": "apify~instagram-hashtag-scraper",
    "actorRunId": "run_9921abcf",
    "taskId": "task_108291cd",
    "datasetId": "ds_772183efgh"
  }
}
```

#### 3.2 Task 2 Enrichment Input Body
```json
{
  "usernames": [
    "growth_pro",
    "saas_founder_xyz"
  ],
  "proxyConfiguration": {
    "useApifyProxy": true,
    "apifyProxyGroups": ["RESIDENTIAL"]
  }
}
```

---

### 4. Constraints & Best Practices
*   **Rate Limits:** Instagram uses strict IP and account action blocks. Keep scraping intervals long and limit hashtag crawls to small numbers (e.g. 10–20 posts per batch).
*   **Cookie Expiry:** Instagram session cookies (`sessionid`) rotate every few days. The workflow should catch error responses and trigger alerts to prompt manual cookie updates.
