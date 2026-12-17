# Lesson 25: Gateway
## Concept Guide • Topic 25: Gateway

---

### Overview

While organizations move resources to cloud databases and OneDrive storage, legacy applications often continue running on local hard drives and internal networks. 

To bridge this gap and allow cloud-based workflows to access on-premises resources (such as filesystem directories, SQL databases, or network shared folders), the Power Platform utilizes the **On-Premises Data Gateway**.

---

### 1. Gateway Architecture

The On-Premises Data Gateway acts as a secure reverse-proxy bridge:

```mermaid
graph TD
    A["Cloud: Power Automate (Runs Flow)"] -->|Queries Connector API| B[Azure Service Bus Channel]
    B -->|Relays Encryption Payload| C["On-Premises Data Gateway Client (Local PC)"]
    C -->|Executes Action| D[Local Windows Filesystem / SQL database]
    C -.->|Secure Outbound Tunnel| B
```

* **No Open Ports (Inbound Rules):** The gateway client does not require opening ports in your corporate firewall. It establishes a secure outbound connection to the **Azure Service Bus** using standard HTTPS ports (`443`).
* **Azure Service Bus Channel:** A cloud queue orchestrator that matches flow request payloads with your registered gateway ID.
* **On-Premises Gateway Client:** An application installed on a local Windows server or PC that decrypts requests and executes them locally on behalf of the cloud.

---

### 2. Personal Mode vs. Standard Mode

When installing the gateway client, developers select between two modes:
1. **On-Premises Data Gateway (Standard Mode):**
   * Designed for enterprise administrators.
   * Supports multi-user sharing, high-availability server clustering, and premium database connections (SQL, SAP, Oracle).
   * Runs as a Windows Service.
2. **On-Premises Data Gateway (Personal Mode):**
   * Designed for developers and citizen developers.
   * Runs as a local application under your user session (stops running if you log out of Windows).
   * Cannot be shared with other users.
   * *Ideal for testing and local file sync operations in developer environments.*

---

### 3. File System Connector Settings

The **File System** connector allows cloud flows to read, write, list, and delete files on your local hard drive via the gateway.

To configure this connector:
* **Root Folder:** The path on the local PC representing the connection boundary (e.g. `C:\GatewayIncoming`). The flow cannot traverse outside this boundary.
* **Authentication credentials:** The gateway uses local Windows login credentials to authorize commands. If your Windows account is a Microsoft Entra ID (Azure AD) email, the username must be formatted matching your domain (e.g. `DOMAIN\User`).
 Richmond, USA
