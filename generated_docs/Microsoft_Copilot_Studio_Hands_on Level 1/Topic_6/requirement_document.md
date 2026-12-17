# Requirement Document: Microsoft Copilot Studio Hands-On Course
## Topic 6: Meeting Scheduler Copilot with Outlook 365

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 6 - Meeting Scheduler Copilot with Outlook 365 |
| **Course** | Microsoft Copilot Studio Hands-on – Level 1 |
| **Target Role** | Business Automation Engineer / Citizen Developer / Functional Consultant |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | September 2026 |

---

### 2. Objectives & Scope

#### 2.1 Module Objective
The objective of this project is to develop an executive-level **Meeting Scheduler Copilot** in Microsoft Copilot Studio. The copilot captures attendee email addresses, preferred dates, start times, durations, and agenda subjects, securely calls a Power Automate flow to book the meeting in Office 365 Outlook Calendar, automatically provisions a Microsoft Teams meeting link, and delivers a clickable event confirmation back to the user.

#### 2.2 Project Scope
* **In Scope:**
  * Extracting attendee emails using the `Email` system entity.
  * Extracting meeting start time and date using the `Date and time` system entity.
  * Extracting meeting duration in minutes using the `Number` system entity.
  * Building a cloud flow named `Schedule_Outlook_Meeting_Flow` using the `Create event (V4)` connector action.
  * Enabling automatic Microsoft Teams online meeting creation.
  * Returning the created event's `WebLink` and `ID` to Copilot Studio.
* **Out of Scope:**
  * Complex multi-attendee free/busy schedule optimization (covered in advanced modules).
  * Room mailbox resource reservation (e.g. conference room projectors).

---

### 3. Prerequisites & Environment Setup
* Copilot Studio and Power Automate in a shared tenant environment.
* An active Office 365 mailbox with Outlook Calendar permissions.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Business Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-001** | **Calendar Coordination Efficiency** | Scheduling simple 1-on-1 and team syncs consumes an estimated 15 minutes of employee time per meeting. | High |
| **BRD-002** | **Automated Video Conference Links** | Remote workforce productivity requires all calendar bookings to automatically include Microsoft Teams links. | High |
| **BRD-003** | **Immediate Confirmation Link** | The organizer must receive instant verification and a direct URL to view the meeting on their Outlook calendar. | Medium |

---

### 5. Product Requirements Document (PRD)

| ID | Feature Name | Product Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-001** | **Conversational Booking Intake** | Bot must prompt for meeting title, attendee email, start date/time, and duration (in minutes). | High |
| **PRD-002** | **Automated Duration Calculation** | The cloud flow must dynamically calculate `EndDateTime` by adding duration minutes to `StartDateTime`. | High |
| **PRD-003** | **Native Calendar Invite Dispatch** | Outlook connector must generate calendar events with email invites sent directly to all listed attendees. | High |
| **PRD-004** | **Clickable WebLink Return** | The bot must output a Markdown hyperlink allowing the user to open the event in Outlook Web App (OWA). | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements

| ID | Component | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | Meeting Topic Triggers | Topic shall trigger on phrases: *"Schedule a meeting"*, *"Book an appointment"*, *"Set up a call"*, *"Calendar invite"*. | High |
| **FR-002** | Subject Collection | Prompt user: *"What is the topic or subject of the meeting?"* $\rightarrow$ store in `varSubject`. | High |
| **FR-003** | Attendee Collection | Prompt user: *"Who should be invited? (Enter email)"* using System Entity `Email` $\rightarrow$ store in `varAttendeeEmail`. | High |
| **FR-004** | Start Time Collection | Prompt user: *"When should the meeting start?"* using System Entity `Date and time` $\rightarrow$ store in `varStartDateTime`. | High |
| **FR-005** | Duration Collection | Prompt user: *"What is the duration in minutes? (e.g., 30 or 60)"* using System Entity `Number` $\rightarrow$ store in `varDurationMinutes`. | High |
| **FR-006** | Flow Action Invocation | Flow shall execute `Create event (V4)` with parameters mapped, setting `IsOnlineMeeting = true`. | High |
| **FR-007** | Confirmation Rendering | Copilot shall output: *"📅 Your meeting '{varSubject}' is confirmed! [Open in Outlook]({varWebLink})"* | High |

#### 6.2 Non-Functional Requirements

| ID | Quality Attribute | Specification | Measurement |
| :--- | :--- | :--- | :--- |
| **NFR-001** | Booking Latency | End-to-end calendar event creation shall complete within 3.5 seconds. | Flow Run History |
| **NFR-002** | Calendar Synchronization | Outlook event must appear in the organizer's calendar immediately upon completion. | Outlook Web Client |

---

### 7. Technical Requirements

| ID | Parameter | Specification |
| :--- | :--- | :--- |
| **TR-001** | Connector | `Office 365 Outlook` |
| **TR-002** | Action | `Create event (V4)` |
| **TR-003** | End Date Formula | `addMinutes(triggerBody()?['text_2'], triggerBody()?['number'])` |

---

### 8. User Stories with Acceptance Criteria

#### User Story US-001
* **As a** team leader,  
* **I want to** instruct the copilot to book a 30-minute sync with a colleague,  
* **So that** both calendars are updated and a Microsoft Teams link is created automatically.

**Acceptance Criteria:**
* **AC-001.1:** The copilot captures meeting title, attendee email, start time, and duration.
* **AC-001.2:** An Outlook event appears in both users' calendars containing a valid Teams join link.
* **AC-001.3:** The copilot provides a direct clickable link to open the event in Outlook.

---

### 9. Assumptions, Dependencies & Risks

* **Assumptions:** Organizer and attendee have valid email addresses recognized by Exchange Online.
* **Dependencies:** Office 365 Outlook connection authenticated with calendar write permissions.
* **Risks:** Relative date expressions (e.g. "tomorrow at 3") must be interpreted in the correct user timezone. *Mitigation: Standardize timezone in flow settings.*

---

### 10. Traceability Matrix

| Business Req | Product Req | Functional Req | User Story | Test Case ID |
| :--- | :--- | :--- | :--- | :--- |
| **BRD-001** | **PRD-001** | **FR-001, FR-002, FR-003, FR-004** | **US-001** | `TC-06-01` |
| **BRD-002** | **PRD-002** | **FR-005, FR-006** | **US-001** | `TC-06-02` |
| **BRD-002** | **PRD-003** | **FR-006** | **US-001** | `TC-06-03` |
| **BRD-003** | **PRD-004** | **FR-007** | **US-001** | `TC-06-04` |
