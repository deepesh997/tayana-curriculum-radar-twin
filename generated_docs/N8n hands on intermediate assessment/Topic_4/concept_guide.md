# Concept Guide: N8N Hands-On Intermediate Assessment
## Topic 4: Support Ticket Priority Routing & Conditional Logic

### 🗺️ Document Navigation
**Concept Guide** | [Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_4/requirement_document.md) | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_4/implementation_plan.md) | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_4/test_plan.md)

---

### 1. Architectural Routing: IF vs. Switch Nodes

In workflow automation, routing decisions direct items down different paths depending on business criteria:

| Feature | IF Node | Switch Node |
| :--- | :--- | :--- |
| **Outputs** | Exactly 2 (`true` and `false`) | 2 to N outputs + optional Fallback |
| **Ideal For** | Binary checks (e.g. `isValid == true`, `amount > 100`) | Multi-state categorization (status codes, priority tiers, regions) |
| **Maintenance** | Cascading multiple IF nodes creates hard-to-read "pyramid" canvases | Clean, parallel branch fan-out from a single node |

---

### 2. Anatomy of the n8n Switch Node

The n8n **Switch** node supports multiple operating modes:
1. **Rules Mode (Recommended):** Define explicit comparison rules. Output `0` corresponds to Rule 1, Output `1` to Rule 2, etc.
2. **Fallback Port:** Catches any item that fails to match all defined rules. In enterprise systems, **never omit the fallback port**—unmatched items would otherwise silently disappear from execution logs.

```text
                               ┌───> [Output 0: Low]      ──> Tier 0 / General
                               ├───> [Output 1: Medium]   ──> Tier 1 Support
[Incoming Ticket] ──> [Switch] ├───> [Output 2: High]     ──> Tier 2 Support
                               ├───> [Output 3: Urgent]   ──> On-Call Escalation
                               └───> [Fallback]           ──> Manual Triage Desk
```

---

### 3. Normalization Before Switching

To avoid routing failures due to minor user typos or casing discrepancies (e.g., `"urgent"` vs. `"Urgent"` vs. `" URGENT "`), production workflows always sanitize strings before passing them into the Switch node:
```javascript
const cleanPriority = String(item.priority || '').trim();
// Standardize to Title Case for exact rule matching
const normalized = cleanPriority.charAt(0).toUpperCase() + cleanPriority.slice(1).toLowerCase();
```

> [!NOTE]
> **Key Takeaways**
> * Use Switch nodes instead of nested IF chains when evaluating three or more paths.
> * Always enable the **Fallback Output** to prevent data loss on unexpected inputs.
> * Sanitize and normalize string values before matching them against strict equality rules.
