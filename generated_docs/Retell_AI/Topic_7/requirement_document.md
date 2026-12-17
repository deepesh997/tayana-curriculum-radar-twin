# Requirement Document: Retell AI Hands-On Beginner Course
## Topic 7: Call Routing & SIP Trunks

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 7 - Call Routing & SIP Trunks |
| **Course** | Retell AI - Hands On Beginner Course |
| **Target Audience** | Trainee / Employee |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | June 27, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The main objective of this learning module is to teach trainees and employees how to connect enterprise telephony infrastructure with Retell AI using Session Initiation Protocol (SIP) credentials, trunk lines, and call routing parameters. Trainees will learn the principles of SIP signaling, formatting SIP URIs with transport and encryption protocols, configuring IP Access Control Lists (ACLs) to whitelist Retell's infrastructure, and mapping incoming SIP trunks to voice agents.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Understanding Session Initiation Protocol (SIP) fundamentals, including the difference between signaling and media paths.
    *   Registering and configuring SIP Trunks in the Retell AI dashboard.
    *   Formatting inbound and outbound SIP URIs, including appending transport parameters (UDP, TCP, TLS).
    *   Configuring security policies through IP Access Control Lists (ACLs) to whitelist Retell’s server IP blocks:
        *   `18.98.16.120/30`
        *   `3.42.144.0/23`
        *   `143.223.88.0/21`
        *   `161.115.160.0/19`
    *   Mapping registered SIP trunks to specific voice agent profiles (e.g., `Trainee_Sarah_Receptionist`).
    *   Setting up and registering a virtual softphone (e.g., Linphone or MicroSIP) to place inbound test calls to the SIP trunk.
    *   Analyzing audio codec negotiations (PCMU/G.711u, PCMA/G.711a, and G.722) and media encryption settings (SRTP over TLS).
*   **Out of Scope:**
    *   Deploying on-premise hardware Asterisk/FreePBX server machines.
    *   Registering or purchasing custom PSTN numbers from international carriers requiring regulatory KYC submissions.
    *   Configuring complex border controllers (SBCs) or network switches.

---

### 3. Target Audience Requirements (Pre-requisites)

To successfully complete this hands-on exercise, trainees/employees must have:
*   Completed **Topic 1** through **Topic 6**.
*   An active Retell AI developer account.
*   A computer with software installation permissions (to set up a softphone client).
*   Access to an active internet connection without strict UDP port 5060/5061 restrictions (common in some corporate firewalls).

---

### 4. Functional Requirements

Below are the key requirements that the Call Routing & SIP Trunks exercise must satisfy.

| Requirement ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **REQ-001** | Trunk Registration | The Retell dashboard shall allow the trainee to register a custom SIP Trunk with termination URIs and authentication credentials. | High |
| **REQ-002** | Inbound Gateway | Retell's telephony gateway shall accept incoming SIP calls routed to the server destination `sip:sip.retellai.com`. | High |
| **REQ-003** | IP Access Control | The telephony interface shall support IP Access Control Lists (ACLs) to restrict signaling only to authorized carrier networks. | High |
| **REQ-004** | URI Custom Transport | The system shall support specifying custom transport protocols (TCP, UDP, TLS) within the SIP URI configuration parameters. | High |
| **REQ-005** | Agent Trunk Binding | The dashboard shall allow binding a registered SIP trunk line directly to an active voice agent. | High |
| **REQ-006** | Softphone Integration | The trainee shall be able to register a SIP softphone to place inbound test calls to Retell using the custom credentials. | High |

---

### 5. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | SIP Signaling Conformance | All voice connections must conform to the standard Session Initiation Protocol (SIP/2.0) guidelines. |
| **TR-002** | Voice Audio Codecs | The telephony system must support and negotiate standard codecs: G.711 u-law (PCMU), G.711 a-law (PCMA), and wideband G.722. |
| **TR-003** | Transport Protocol Security | The gateway must support TLS (Transport Layer Security) for secure signaling and SRTP (Secure Real-time Transport Protocol) for voice payload encryption. |
| **TR-004** | Firewall Configuration | The local server/softphone must whitelist Retell's public IP ranges (e.g., `18.98.16.120/30`, `3.42.144.0/23`) to allow audio and signaling traffic. |

---

### 6. Stakeholders and Personas

| Persona | Role | Need |
| :--- | :--- | :--- |
| **Trainee / Employee** | Student | Needs to learn how to integrate custom virtual agents with enterprise PBX and SIP trunk systems. |
| **Instructor / Reviewer** | Evaluation | Needs to verify that the trainee successfully created a SIP trunk, configured proper URI schemes, set up a softphone client, and made a completed VoIP test call. |

---

### 7. Assumptions & Constraints

*   **Assumption 1 (ASM-001):** The trainee has permission to install third-party desktop softphone clients (e.g., Linphone).
*   **Assumption 2 (ASM-002):** The trainee's network allows outbound traffic on standard SIP ports (5060 for UDP/TCP, 5061 for TLS).
*   **Constraint 1 (CON-001):** Symmetric NATs or strict corporate firewalls may block SIP traffic, requiring the use of STUN/TURN servers or VPNs for testing.
*   **Constraint 2 (CON-002):** Direct SIP-to-SIP routing without proxy services may restrict advanced calling features (like external warm transfers).
