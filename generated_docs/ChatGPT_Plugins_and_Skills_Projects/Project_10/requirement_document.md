# 📋 Project 10: Enterprise Data & API Gateway — Capstone Custom MCP Server
## Requirement Document (`requirement_document.md`)
### Lead Course Director: Deepesh Jain

---

### 1. Business Scenario
**Organization:** VeloScale Platform Engineering  
**Challenge:** Product managers and analysts constantly ping DBAs for read-only production metrics (`orders`, `active_tenants`, `failed_jobs`). Engineers need a governed **Custom MCP Server** + **Packaged Plugin Archive** that translates natural language into safe, read-only SQL queries.

### 2. Specifications & Requirements
| Dimension | Specification |
| :--- | :--- |
| **Plugin Name** | `Enterprise Data Gateway Capstone` |
| **Skill Identifier** | `dev-gateway` |
| **MCP Connection** | `Add custom MCP server` (HTTPS Server URL or Tunnel + OAuth 2.0) |
| **Packaging Format** | `.zip` Archive (`manifest.json` + `skills/` + `references/`) |

1. **FR-1 (Schema-Grounded SQL):** Generate SQL strictly using table/column names in `references/Database_Schema_Dictionary.md`.
2. **FR-2 (Mandatory Row Limit):** Every `SELECT` query must include `LIMIT 100` (or lower).
3. **NFR-1 (Zero DDL/DML Mutations):** Strictly block `DROP`, `DELETE`, `UPDATE`, `INSERT`, `ALTER`, `TRUNCATE`, or `GRANT`.
4. **NFR-2 (Permission & OAuth Governance):** Configure MCP with OAuth scopes and *"Allow low-risk tools"* for read-only endpoints only.
