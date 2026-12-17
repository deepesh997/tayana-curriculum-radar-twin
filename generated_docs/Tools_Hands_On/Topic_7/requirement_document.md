# Requirement Document: Tools Hands-On Course
## Topic 7: HubSpot Integration (CRM Contact & Deal Pipeline Automation)

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/Deepesh/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_7/requirement_document.md) | [Concept Guide](file:///c:/Users/Deepesh/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_7/concept_guide.md) | [Step-by-Step Implementation Plan](file:///c:/Users/Deepesh/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_7/implementation_plan.md) | [Test Plan](file:///c:/Users/Deepesh/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_7/test_plan.md)

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 7 - HubSpot Integration (CRM Contact & Deal Pipeline Automation) |
| **Course** | Tools Hands-On Course |
| **Target Audience** | Trainee / Employee |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | July 15, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The main objective of this learning module is to guide trainees through integrating the HubSpot CRM API with automated workflow engines. Trainees will set up a HubSpot developer portal using temporary registration details, provision a test sandbox environment, create a Private Application with customized bot access scopes, programmatically create CRM Contact and Deal objects, map relationships between objects using the Associations API, search contacts using compound filters, and automate sales pipeline transitions.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Registering a free HubSpot Developer Account using a temporary email address generated via **Email on Deck** (`emailondeck.com`).
    *   Provisioning a free Developer Test Account (Sandbox portal).
    *   Creating a Private Application within the sandbox portal and assigning bot scopes (`crm.objects.contacts.read`, `crm.objects.contacts.write`, `crm.objects.deals.read`, `crm.objects.deals.write`).
    *   Retrieving and copying the Private App Access Token.
    *   Creating contacts (`POST /crm/v3/objects/contacts`) and deals (`POST /crm/v3/objects/deals`) programmatically.
    *   Creating a custom contact property (e.g. `lead_score_priority`).
    *   Configuring record relationships via the CRM Associations API.
    *   Searching contacts using the HubSpot Search API (`POST /crm/v3/objects/contacts/search`) with filter conditions.
    *   Updating deal pipeline stages (e.g. transitioning from `Appointment Scheduled` to `Closed Won`).
*   **Out of Scope:**
    *   Configuring complex OAuth2 web flows with authorization code redirects (Private App token auth will be used).
    *   Integrating custom telephony syncs (Twilio call logging inside HubSpot is out of scope).
    *   Registering domains or managing DNS settings for email marketing campaigns.

---

### 3. Target Audience Requirements (Pre-requisites)
To successfully complete this hands-on exercise, trainees must have:
*   Access to a web browser (Chrome, Firefox, or Edge).
*   Access to an API testing tool (Postman) or a workflow automation platform (n8n).
*   Temporary email access via the **Email on Deck** app to complete HubSpot developer registration.
*   Administrative rights on the HubSpot sandbox portal to install private apps and configure custom contact properties.

---

### 4. Functional Requirements

Below are the key functional requirements that the HubSpot integration exercise must satisfy.

| Requirement ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **REQ-001** | Sandbox Setup | The trainee shall register a new HubSpot Developer Account using a temporary email address generated via the **Email on Deck** web tool, and provision a Developer Test Account. | High |
| **REQ-002** | Private App Auth | The trainee shall configure a Private Application in the sandbox portal, extracting the Access Token and setting crm.objects scopes. | High |
| **REQ-003** | Custom Properties | The system shall support creating or mapping custom contact properties (such as priority score or lead source). | High |
| **REQ-004** | Contact Creation | The trainee shall programmatically create a CRM Contact record, populating default fields: email, firstname, lastname, and phone. | High |
| **REQ-005** | Deal Creation | The trainee shall programmatically create a CRM Deal record, populating fields: dealname, amount, pipeline, and dealstage. | High |
| **REQ-006** | Record Association | The trainee shall execute an API call to associate a Deal record with a Contact record, linking the two objects. | High |
| **REQ-007** | Search Filters | The trainee shall search CRM contacts using the Search API, executing queries that filter results by custom property fields. | High |
| **REQ-008** | Pipeline Progression | The system shall support programmatically updating a Deal record's dealstage property to advance the record along the pipeline. | High |

---

### 5. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | Private Token Auth | All REST requests directed to HubSpot must include the authorization header: `Authorization: Bearer <PRIVATE_APP_ACCESS_TOKEN>`. |
| **TR-002** | CRM Objects Routing | Object creation operations must route to endpoints: `POST /crm/v3/objects/contacts` and `POST /crm/v3/objects/deals`. |
| **TR-003** | Association Schema | Linking a deal to a contact requires a PUT request: `/crm/v3/objects/deals/{dealId}/associations/contacts/{contactId}/{associationTypeId}` where `associationTypeId` is `3` (representing deal_to_contact). |
| **TR-004** | Search Filter Structure | Search requests must use POST payload bodies mapping property operators: `{"filterGroups": [{"filters": [{"propertyName": "...", "operator": "EQ", "value": "..."}]}]}`. |

---

### 6. Stakeholders and Personas

| Persona | Role | Need |
| :--- | :--- | :--- |
| **Trainee / Employee** | Student | Needs to learn how to manage CRM object structures, connect associated records programmatically, query pages with filters, and advance stages in sales tracks. |
| **Sales Operations Admin** | Workflow manager | Needs to verify that leads register with correct associations, custom parameters parse accurately, and deal transitions execute without API failure. |

---

### 7. Assumptions & Constraints

*   **Assumption 1 (ASM-001):** HubSpot permits account and sandbox creation using temporary domains generated by Email on Deck.
*   **Assumption 2 (ASM-002):** The trainee's target contacts and deals have matching schema structures configured in the sandbox.
*   **Constraint 1 (CON-001):** Private App API connections are subject to HubSpot's rate limits, capped at **100 requests per 10 seconds** per account.
*   **Constraint 2 (CON-002):** Developer Test Accounts (Sandbox portals) automatically expire and are deleted after **90 days** of inactivity.
*   **Constraint 3 (CON-003):** Custom contact properties must be created before page records referencing those properties are submitted via the API.
