# 📋 Project 2: Restaurant Delivery Order Voice Agent (BiteLine)
## Requirement Document (`requirement_document.md`)
### Lead Course Director: Deepesh Jain

---

### 1. Project Scope
Build a restaurant delivery voice agent using `gpt-live-1.1` with Client Delegation (`delegation.type: "client"`). The voice layer takes the caller's order naturally while your backend delegates menu lookups, cart updates, and order placement to your existing text/SOP agent over a sideband WebSocket.

### 2. Functional & Non-Functional Requirements
| ID | Requirement | Priority | Acceptance Criteria |
| :---: | :--- | :---: | :--- |
| **REQ-01** | WebRTC + Client Delegation Session | Must Have | Session created with `delegation.type: "client"` and sideband WebSocket connected. |
| **REQ-02** | Menu Lookup & Cart State | Must Have | Backend text agent validates items, sizes, and prices against `menu.json`. |
| **REQ-03** | Live Order Confirmation | Must Have | Voice agent reads back items and total before finalizing order. |
| **REQ-04** | Mid-Order Modifications | Must Have | Caller can interrupt to change quantity or remove an item; cart updates accurately. |
| **REQ-05** | Live Order Summary UI | Nice to Have | Browser displays real-time cart items and subtotal synced from backend events. |
| **REQ-06** | Out-of-Stock / Invalid Item Handling | Must Have | Backend returns clear unavailable message; voice agent suggests alternatives. |

### 3. Security, Privacy & Latency Gates
* Never hardcode `OPENAI_API_KEY` in client code; run all delegation and menu/order logic on the server.
* Validate item IDs, quantities (> 0), and delivery address on the backend before confirming an order.
* Set a timeout on backend delegation calls so the caller is never left in dead silence.
