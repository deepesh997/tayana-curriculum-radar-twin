# Requirement Document: Retell AI Hands-On Beginner Course
## Topic 11: Security, Rate Limits, and Production Scaling

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 11 - Security, Rate Limits, and Production Scaling |
| **Course** | Retell AI - Hands On Beginner Course |
| **Target Audience** | Trainee / Employee |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | June 27, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The main objective of this learning module is to teach trainees and employees how to secure, audit, and scale production-ready voice agent operations in Retell AI. Trainees will learn to manage and rotate API keys, configure personally identifiable information (PII) redaction rules, set data retention policies, configure Dual-Tone Multi-Frequency (DTMF) keypad inputs for secure transaction captures, and design concurrency plans to handle multiple simultaneous calling lines.

#### 2.2 Learning Scope
*   **In Scope:**
    *   API Key safety management, including creating restricted keys and executing key rotation strategies.
    *   Understanding concurrency limits (managing the default 20 free concurrent call slots, purchasing expansion slots, and enterprise scalability).
    *   Analyzing API rate limits (conformance with 100 requests per 10 seconds limits).
    *   Configuring PII Redaction to sanitize transcripts and voice recordings of sensitive fields (names, phone numbers, email addresses, credit cards, SSNs, passwords, PINs).
    *   Implementing DTMF (keypad tone) secure data capture to collect sensitive digits (like credit cards) directly from the telephone keypad without recording or transcribing them.
    *   Defining data retention rules to automatically purge call recordings and transcript text files (from 1 day to 2 years).
    *   Auditing end-to-end transport and storage encryption standards (TLS 1.2+ in transit, AES-256 at rest) for HIPAA and SOC 2 compliance.
*   **Out of Scope:**
    *   Deploying on-premise hardware security modules (HSMs) or managing private encryption key stores (KMS).
    *   Implementing rate limiters or security firewalls on external CRM systems.

---

### 3. Target Audience Requirements (Pre-requisites)

To successfully complete this hands-on exercise, trainees/employees must have:
*   Completed **Topic 1** through **Topic 10**.
*   An active Retell AI developer account.
*   A configured agent profile (`Trainee_Sarah_Receptionist`).

---

### 4. Functional Requirements

Below are the key requirements that the Security, Rate Limits, and Production Scaling exercise must satisfy.

| Requirement ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **REQ-001** | PII Redaction | The dashboard shall allow the trainee to enable PII redaction settings to sanitize sensitive customer data in transcripts and voice logs. | High |
| **REQ-002** | API Key Security | The developer console shall support creating, disabling, and rotating API keys with custom naming labels. | High |
| **REQ-003** | Concurrency Plan | The dashboard shall display current concurrent call usage and provide paths to increase concurrent call caps for multi-line scaling. | High |
| **REQ-004** | DTMF Capture | The voice orchestrator shall support DTMF capture for sensitive digit entries, muting corresponding audio logs. | High |
| **REQ-005** | Retention Rules | The system shall support setting custom retention windows (ranging from 1 day to 2 years) to automatically delete call recordings and transcripts. | High |
| **REQ-006** | Compliance Audit | The call log debugger shall indicate if PII redaction, encryption, or DTMF rules were applied to the call session. | High |

---

### 5. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | Encryption Standards | The platform must encrypt all audio streams and REST payloads using TLS 1.2 or higher (in transit) and AES-256 algorithms (at rest). |
| **TR-002** | Rate Limiting Enforcement | The API gateway must enforce a rate limit of 100 requests per 10 seconds per API key, returning standard HTTP `429 Too Many Requests` codes upon breach. |
| **TR-003** | VAD DTMF Interception | The telephony gateway must capture standard RFC 2833 DTMF tones, bypassing voice transcription for corresponding inputs. |

---

### 6. Stakeholders and Personas

| Persona | Role | Need |
| :--- | :--- | :--- |
| **Trainee / Employee** | Student | Needs to learn how to make conversational voice bots compliant with security regulations and scale them up to handle large concurrent calling volumes. |
| **Instructor / Reviewer** | Evaluation | Needs to verify that the trainee rotated API keys, enabled PII redaction, set retention rules, and successfully tested DTMF entry masking. |

---

### 7. Assumptions & Constraints

*   **Assumption 1 (ASM-001):** The trainee's testing volume does not saturate API rate limits, but scaling plans are modeled realistically.
*   **Assumption 2 (ASM-002):** The trainee understands basic regulatory compliance terms (HIPAA, GDPR, SOC 2).
*   **Constraint 1 (CON-001):** DTMF digit capture relies on clean telephony connections; heavy audio jitter on VoIP routes can cause tone packet loss.
*   **Constraint 2 (CON-002):** Deleting recordings or transcripts using retention rules is a permanent operation and cannot be recovered by support.
