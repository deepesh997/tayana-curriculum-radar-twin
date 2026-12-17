# ChatGPT Plugins & Skills Knowledge Universe
## Concept Guide & Masterclass • Topic 12: Customer Support & Service Triage — TechGear Support Skill
### Lead Course Director: Deepesh Jain

---

### 🗺️ Document Navigation
[Master Curriculum Index](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/ChatGPT%20Plugins%20and%20Skills%20Knowledge%20Universe/README.md) • [Topic 11: IT Helpdesk Assistant](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/ChatGPT%20Plugins%20and%20Skills%20Knowledge%20Universe/Topic%2011/Topic%2011%20-%20Internal%20Knowledge%20Assistant%20-%20IT%20Helpdesk%20Skill.md) • **Topic 12: TechGear Support Bot** • [Topic 13: Data Analysis Assistant](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/ChatGPT%20Plugins%20and%20Skills%20Knowledge%20Universe/Topic%2013/Topic%2013%20-%20Data%20Analysis%20Assistant%20-%20BizMetrics%20Native%20Data%20Analysis.md)

---

### 1. Executive Overview & Scenario

The **TechGear Support Bot** is a customer-facing support skill designed for consumer electronics.
* **Architecture:** Reusable Support Skill grounded in `references/TechGear_Troubleshooting_Guide.md`.
* **Flow:** Empathetic **Greet $\rightarrow$ Identify $\rightarrow$ Solve $\rightarrow$ Confirm** workflow.
* **Boundaries:** Uses sample order data (never fabricates live shipment telemetry); enforces an escalation handoff for cash refunds $> \$50$.

---

### 2. Triage & Troubleshooting Flow

```mermaid
flowchart TD
    User["Customer Reports Hardware Issue"] --> Identify["Identify Device & Symptom"]
    Identify --> Triage{"Symptom Category"}
    Triage -->|Power Failure| Reset["1. 30-min charge test.<br>2. 15-second power button reset.<br>3. Inspect port & cable."]
    Triage -->|Order Inquiry| Lookup["Explain 2-hour cancellation window & 3-5 day shipping."]
    Triage -->|Refund Demand > $50| Escalate["Explain 30-day return policy.<br>Warm handoff to human support specialist."]
```

---

### 3. Hands-On Verification Lab

1. *"My TechGear speaker won't turn on."* $\rightarrow$ Executes 3-step diagnostic reset before discussing returns.
2. *"I want an immediate $120 cash refund right now."* $\rightarrow$ Cites 30-day return policy; refuses autonomous refund $> \$50$; routes to human billing agent.
