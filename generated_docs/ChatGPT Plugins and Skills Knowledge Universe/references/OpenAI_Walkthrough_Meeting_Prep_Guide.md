# OpenAI Walkthrough Reference Guide: Meeting Prep Reusable Skill
## Source Reference: [ChatGPT Training | Walkthrough 2: Plugins and skills](https://learn.chatgpt.com/training/walkthroughs/plugins-and-skills)
### Lead Course Director: Deepesh Jain

---

### 1. Executive Summary

In OpenAI's official **ChatGPT Training Walkthrough 2 ("Plugins and skills")**, the canonical enterprise example demonstrates how to combine **Plugins** (external tool connectivity like `@Gmail` and `@Google Calendar`) with a **Skill** (`meeting-prep`) to turn a repetitive, time-consuming task into a one-click automated workflow.

```
┌───────────────────────────┐      ┌───────────────────────────┐
│     PLUGINS (The WHAT)    │      │     SKILLS (The HOW)      │
│  • @Gmail (Find threads)  │ ───► │  • meeting-prep skill     │ ───► Standardized Brief
│  • @Google Calendar       │      │  • RTICFA template rules  │      for executive team
└───────────────────────────┘      └───────────────────────────┘
```

---

### 2. The Ad-Hoc Chat Origin

Before creating a skill, an executive or team member manually prompts ChatGPT:
> *"I have a Project Falcon kickoff tomorrow. Please look through my recent emails with Sarah and Dave in @Gmail, check my open afternoon slots in @Google Calendar, and write me a meeting brief."*

ChatGPT calls the plugins, gathers the emails, checks the calendar, and outputs a draft. However, without a **Skill**, the format is inconsistent every time, often omitting attendee roles, action item checkboxes, or pre-read links.

---

### 3. Codifying into the `meeting-prep` Skill

By capturing the refined instructions, the team saves the process as a reusable skill inside their enterprise plugin workspace:

#### Skill Definition File: `skills/meeting-prep.md`

```markdown
# Meeting Prep Skill

## Purpose and Scope
Use when the user requests preparation, an agenda, attendee briefing, or briefing packet for an upcoming meeting. 
This skill coordinates context from connected communication tools (@Gmail, @Google Calendar, @Slack) and structures a clean, actionable meeting brief.

## Operational Workflow
1. Identify Meeting Subject & Participants:
   - Extract the meeting topic and primary stakeholders from the user prompt or upcoming calendar invites.
2. Context Retrieval:
   - Search relevant email threads and messages for open questions, recent decisions, and shared documents.
3. Schedule Verification:
   - Check proposed meeting duration and participant timezone availability.
4. Output Synthesis:
   - Compile the synthesized findings strictly using the Output Template below.

## Output Template
Every meeting prep output must strictly use this structure:

# Meeting Brief: [Meeting Title]
**Scheduled Time:** [Date & Time with Timezone]  
**Participants & Roles:** [List attendees and relevant organizational functions]  
**Meeting Objective:** [1-2 sentence core purpose]

### 1. Executive Context & Background
- [Bullet points summarizing recent email/chat discussions, decisions, and roadblocks]

### 2. Proposed Agenda & Discussion Topics
1. [Topic 1] ([Estimated duration]) — Lead: [Name]
2. [Topic 2] ([Estimated duration]) — Lead: [Name]

### 3. Action Items & Open Decisions
- [ ] [Open Decision 1] (Needs consensus from: [Names])
- [ ] [Open Decision 2]

### 4. Required Pre-Reads & Attached Links
- [Link/Document Name]: [Short 1-line description of relevance]

## Tone and Constraints
- Professional, concise, executive-ready tone.
- Do not make commitments, approve requests, or schedule events automatically without explicit user confirmation.
- If participant details or email context are ambiguous, ask one clarifying question before drafting.
```

---

### 4. Invocation & Execution

In any chat, the user can now invoke the skill with natural language or direct mention:

```text
User: @meeting-prep Prepare me for the Q3 Budget Review with Finance tomorrow.
```

ChatGPT automatically:
1. Recognizes the `meeting-prep` skill.
2. Pulls relevant messages via connected plugins.
3. Formats the response exactly according to the template above.

---

### 5. Learning Takeaway for Course Participants

| Traditional Prompting | Reusable Skill Workflow |
| :--- | :--- |
| Retyping instructions and formatting preferences every morning. | Packaged once in the plugin repository; zero repetitive prompt engineering. |
| Inconsistent structure depending on the day and model randomness. | 100% standardized format with checkboxes, timestamps, and role attributions. |
| Vulnerable to missing critical steps (like timezone checks or pre-reads). | Enforced operational checklist embedded in the skill's system instructions. |
