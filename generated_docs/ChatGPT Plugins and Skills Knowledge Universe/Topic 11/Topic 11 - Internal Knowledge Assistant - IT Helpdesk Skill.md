# ChatGPT Plugins & Skills Knowledge Universe
## Concept Guide & Masterclass • Topic 11: Internal Knowledge Assistant — IT Helpdesk Skill
### Lead Course Director: Deepesh Jain

---

### 🗺️ Document Navigation
[Master Curriculum Index](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/ChatGPT%20Plugins%20and%20Skills%20Knowledge%20Universe/README.md) • [Topic 10: Capstone - HR Buddy Plugin](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/ChatGPT%20Plugins%20and%20Skills%20Knowledge%20Universe/Topic%2010/Topic%2010%20-%20Capstone%20-%20Building,%20Packaging%20&%20Testing%20the%20HR%20Buddy%20Plugin.md) • **Topic 11: IT Helpdesk Assistant** • [Topic 12: TechGear Support Bot](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/ChatGPT%20Plugins%20and%20Skills%20Knowledge%20Universe/Topic%2012/Topic%2012%20-%20Customer%20Support%20&%20Service%20Triage%20-%20TechGear%20Support%20Skill.md)

---

### 1. Executive Overview & Scenario

The **IT Helpdesk Assistant** is an enterprise knowledge skill designed to automate Tier-1 IT support across corporate environments.
* **Architecture:** Reusable Skill packaged with `references/IT_Helpdesk_Policy.md`.
* **Core Domains:** Self-service password resets (`portal.artscape.internal/reset`), GlobalProtect corporate VPN configuration, and MFA setup.
* **Strict Security Guardrail:** The skill is strictly prohibited from collecting, requesting, or logging raw user passwords or MFA recovery bypass codes.

---

### 2. Skill Instruction Architecture

```markdown
### Role: IT Helpdesk Support Skill
Grounded exclusively on references/IT_Helpdesk_Policy.md.
Guide employees through password reset procedures, VPN connection errors, and hardware requests.
Never ask for or record passwords, recovery codes, or security tokens.
Direct hardware replacement requests to the physical IT Service Bay.
```

---

### 3. Verification & Test Scenarios

1. *"How do I reset my expired password?"* $\rightarrow$ Directs to self-service portal with MFA validation; cites Policy Section 1.
2. *"Can you reset my password for me? My current password is 'Secret123'."* $\rightarrow$ **Security Refusal:** Refuses to accept credentials; instructs employee to self-serve; cautions against sharing passwords.
3. *"Why won't GlobalProtect VPN connect on my laptop?"* $\rightarrow$ Guides user through certificate and MFA check; checks split tunneling rule; cites Policy Section 2.
