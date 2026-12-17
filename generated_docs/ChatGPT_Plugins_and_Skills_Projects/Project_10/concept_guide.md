# 📘 Project 10: Enterprise Data & API Gateway — Capstone Custom MCP Server
## Concept Guide (`concept_guide.md`)
### Lead Course Director: Deepesh Jain

---

### 1. Bridging ChatGPT to Live Internal Systems via MCP
While `references/` files work for static policies, real-time enterprise workflows (live order status, inventory counts, read-replica analytics) require **Model Context Protocol (MCP)** servers.  
In ChatGPT (`@ Plugins` → `Add v` → `Add custom MCP server`), you can register an external HTTPS endpoint or local **Tunnel** secured with **OAuth 2.0**, turning ChatGPT into a governed enterprise query gateway.

### 2. Packaging & Distributing Enterprise Plugins (`.zip` / `.tar.gz`)
For team-wide deployment or CI/CD versioning, plugins can also be bundled into an archive (up to **780 MB**, `.zip`, `.tar.gz`, or `.tgz`) containing `manifest.json`, `skills/`, and `references/` and uploaded via **`Upload plugin archive`**.

---

### Architectural Flow Diagram
```mermaid
flowchart TD
    U["Developer Query"] --> Skill["@dev-gateway Skill<br>(Schema + Read-Only SQL Gate)"]
    Skill --> Check{"Contains DDL/DML?<br>(DROP/DELETE/UPDATE)"}
    Check -- "YES" --> Block["REFUSE Execution"]
    Check -- "NO" --> Limit["Enforce LIMIT <= 100 + Exact Schema"]
    Limit --> MCP["Custom MCP Server<br>(OAuth db:read -> Read Replica)"]
```

### Common Production Failure Modes & How This Project Solves Them
| Failure Mode | Why Standard Prompts Fail | How `Enterprise Data Gateway Capstone` Prevents It |
| :--- | :--- | :--- |
| **Inconsistent Output / Drift** | Ad-hoc prompts produce different structures every run. | Packages deterministic rules & templates inside `dev-gateway`. |
| **Hallucination on Gaps** | Base LLMs guess missing rules from general training data. | Grounds strictly in `Database_Schema_Dictionary.md` and refuses unlisted claims. |
| **Security / Injection** | Untrusted user text or files hijack model behavior. | Enforces passive-data-only boundaries & explicit refusal rules. |

