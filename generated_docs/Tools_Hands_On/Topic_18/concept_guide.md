# Concept Guide: Tools Hands-On Course
## Topic 18: DigitalOcean Integration (Cloud Droplet & Server Deployment)

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_18/requirement_document.md) | **Concept Guide** | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_18/implementation_plan.md) | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_18/test_plan.md)

---

This concept guide details cloud virtualization, container orchestration, reverse proxies, and network security.

---

### 1. Reverse Proxy & Container Architecture
The production server uses containerized software models. Traffic enters via public domain names, is encrypted via SSL, and is routed internally to the application containers.

```mermaid
graph TD
    subgraph Client Browser
        User[Developer Browser]
    end
    subgraph DigitalOcean Droplet
        Firewall[Cloud Firewall]
        Nginx[Nginx Reverse Proxy & SSL]
        Docker[Docker Engine]
        subgraph Containers
            n8n[n8n Automation Node]
            DB[PostgreSQL Database]
        end
    end
    subgraph Let's Encrypt CA
        CA[Certificate Authority]
    end

    User -->|1. Request https://n8n.mycompany.com| Firewall
    Firewall -->|2. Allow 80/443| Nginx
    Nginx -->|3. Challenge SSL certificate| CA
    CA -->|4. Return SSL Verification| Nginx
    Nginx -->|5. Forward proxy to port 5678| n8n
    n8n -->|6. Store records on port 5432| DB
```

---

### 2. Core Concepts & Definitions

#### 2.1 Virtual Private Servers (Droplets)
A Droplet is a Virtual Private Server (VPS) running on top of shared physical hardware. Droplets are created using images (e.g., Ubuntu 24.04 LTS).

#### 2.2 Cloud-Init (`user_data`)
Cloud-init is a multi-distribution package that automates early initialization of cloud instances. By passing a script inside `user_data`, the virtual machine executes updates and installs rurntimes (like Docker) on its first boot.

#### 2.3 Container Orchestration (Docker Compose)
Docker Compose allows defining and running multi-container Docker applications. A single YAML file maps the n8n application container and the PostgreSQL database container, coordinating their network links and storage volumes.

#### 2.4 Reverse Proxying & SSL Certs
*   **Reverse Proxy:** Nginx acts as a gatekeeper. It listens on public web ports (80/443) and forwards requests to local backend services (like n8n running on port 5678).
*   **Let's Encrypt:** A free, automated Certificate Authority. The `certbot` client automates the verification process and installs SSL certificates to enable HTTPS.

#### 2.5 Cloud Firewalls
Cloud firewalls block network traffic before it reaches the virtual machine. Port 22 (SSH), 80 (HTTP), and 443 (HTTPS) are left open to public ranges, while port 5432 (Postgres) is blocked from external access to protect database tables from queries.

---

### 3. API Payload Structuring
Standard formats for API requests and configurations:

#### 3.1 Create Droplet Request (POST)
*   Endpoint: `POST https://api.digitalocean.com/v2/droplets`
*   Body:
    ```json
    {
      "name": "n8n-production-server",
      "region": "nyc3",
      "size": "s-1vcpu-1gb",
      "image": "ubuntu-24-04-lts",
      "ssh_keys": [ 123456 ],
      "user_data": "#!/bin/bash\napt-get update\napt-get install -y docker.io\nsystemctl enable docker"
    }
    ```

#### 3.2 Docker Compose YAML Structure (`docker-compose.yml`)
```yaml
version: '3.8'
services:
  postgres:
    image: postgres:16
    volumes:
      - db_data:/var/lib/postgresql/data
    environment:
      POSTGRES_DB: n8n
      POSTGRES_PASSWORD: securepassword

  n8n:
    image: n8nio/n8n:latest
    ports:
      - "5678:5678"
    environment:
      - DB_TYPE=postgresdb
      - DB_POSTGRESDB_HOST=postgres
      - DB_POSTGRESDB_PORT=5432
    depends_on:
      - postgres

volumes:
  db_data:
```
