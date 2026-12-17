# Lesson 6: Meeting Scheduler Copilot with Outlook 365
## Concept Guide • Topic 6: Meeting Scheduler Copilot with Outlook 365

---

### Overview

Coordinating meetings across busy schedules is one of the most common friction points in enterprise collaboration. In Microsoft Copilot Studio, combining natural language entity parsing with **Microsoft 365 Outlook connectors** allows you to build an executive-grade **Meeting Scheduler Copilot** that captures attendee emails, dates, durations, and agendas, and automatically dispatches calendar invitations with Microsoft Teams meeting links.

This concept guide details how system entities handle temporal expressions, the mechanics of the Outlook 365 Calendar API via Power Automate, timezone conversions, and calendar invite generation.

#### Learning Objectives
By the end of this guide, trainees will be able to:
1. **Explain** the mechanics of calendar booking integrations using the Microsoft 365 connector ecosystem.
2. **Utilize** multiple system entities in sequence: `Email`, `Date and time`, and `Number`.
3. **Construct** ISO-8601 compliant timestamps using Power Automate date/time manipulation functions.
4. **Deploy** the `Create event (V4)` action with online Microsoft Teams meeting links enabled.
5. **Ingest** the resulting calendar event URL back into Copilot Studio for instant user access.

---

### 1. Calendar Integration Architecture

The Meeting Scheduler Copilot connects natural conversational prompts to Microsoft Exchange Online via cloud flows:

```mermaid
sequenceDiagram
    autonumber
    actor Organizer as Employee / Organizer
    participant Copilot as Copilot Studio
    participant Flow as Power Automate
    participant Outlook as Exchange Online / Outlook 365
    actor Attendee as Invited Colleague

    Organizer->>Copilot: "Schedule a 30-minute sync with pat@contoso.com next Tuesday at 2 PM"
    Copilot->>Copilot: Extracts Attendee, Date, Time, Duration
    Copilot->>Flow: Passes parameters (Attendee, StartDateTime, Duration, Subject)
    Note over Flow: Calculates EndDateTime using addMinutes()
    Flow->>Outlook: Executes "Create event (V4)" (isOnlineMeeting = true)
    Outlook->>Attendee: Dispatches calendar invite with Teams link
    Outlook-->>Flow: Returns Event ID & WebLink
    Flow-->>Copilot: Returns { EventWebLink, ConfirmationID }
    Copilot->>Organizer: "📅 Meeting scheduled! Click here to view in Outlook."
```

---

### 2. Temporal Entities & Timezone Standardization

Handling dates and times in conversational AI requires precision:
* **System Entity `Date and time`:** When a user types *"next Tuesday at 2 PM"*, the NLU engine parses this relative expression into a concrete date/time string.
* **ISO-8601 Format:** Outlook APIs require dates formatted as `YYYY-MM-DDTHH:mm:ssZ`.
* **Timezone Awareness:** Always verify whether the user input reflects UTC or local tenant time (e.g. Eastern Standard Time `UTC-5` or India Standard Time `UTC+5:30`).

---

### 3. Key Properties of the Outlook "Create Event (V4)" Action

Power Automate provides standard connector actions for Office 365 Calendar:

| Parameter | Type | Purpose | Best Practice / Formula |
| :--- | :--- | :--- | :--- |
| **Calendar ID** | String | The target calendar. | Default to `Calendar` (the primary mailbox calendar). |
| **Subject** | String | Title of the meeting. | `varMeetingSubject` |
| **Start time** | DateTime | When the meeting begins. | Ingested from Copilot Studio variable. |
| **End time** | DateTime | When the meeting concludes. | Calculated using expression `addMinutes(StartDateTime, Duration)`. |
| **Required attendees** | String | Semicolon-delimited list of email addresses. | Extracted email variables. |
| **Is online meeting** | Boolean | Automatically provisions a Microsoft Teams audio/video link. | Set to `Yes` (true). |

---

### 4. Meeting Conflict Pre-Checking (Advanced Consideration)

In basic Level 1 implementations, the flow directly schedules the meeting. In advanced scenarios, an action can query `Find meeting times` or `Get calendar view` to detect conflicts before booking. For Level 1, we focus on clean appointment dispatch and confirmation.

---

### 5. Portfolio Showcase Value

Adding this project to your professional portfolio demonstrates:
* Direct integration between conversational AI and Microsoft 365 productivity services.
* Mastery of temporal system entity extraction and time manipulation formulas.
* Practical business value: eliminating manual calendar coordination overhead.
