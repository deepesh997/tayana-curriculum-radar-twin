# SAP Joule 101 Knowledge Universe
## Module 2: Joule Across SAP Products • Topic 2.4: Joule in SAP Analytics Cloud (SAC) — Conversational Analytics & Just Ask

<p align="center">
  <img src="data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCA0MTIuMzggMjA0IiB3aWR0aD0iNDEyLjM4IiBoZWlnaHQ9IjIwNCI+CjxkZWZzPjxzdHlsZT4uY2xzLTF7ZmlsbDp1cmwoI2xpbmVhci1ncmFkaWVudCk7fS5jbHMtMSwuY2xzLTJ7ZmlsbC1ydWxlOmV2ZW5vZGQ7fS5jbHMtMntmaWxsOiNmZmY7fTwvc3R5bGU+CjxsaW5lYXJHcmFkaWVudCBpZD0ibGluZWFyLWdyYWRpZW50IiB4MT0iMjA2LjE5IiB5MT0iMCIgeDI9IjIwNi4xOSIgeTI9IjIwNCIgZ3JhZGllbnRVbml0cz0idXNlclNwYWNlT25Vc2UiPgo8c3RvcCBvZmZzZXQ9IjAiIHN0b3AtY29sb3I9IiMwMGIxZWIiPjwvc3RvcD4KPHN0b3Agb2Zmc2V0PSIuMjEyIiBzdG9wLWNvbG9yPSIjMDA5YWQ5Ij48L3N0b3A+CjxzdG9wIG9mZnNldD0iLjUxOSIgc3RvcC1jb2xvcj0iIzAwN2ZjNCI+PC9zdG9wPgo8c3RvcCBvZmZzZXQ9Ii43OTIiIHN0b3AtY29sb3I9IiMwMDZlYjgiPjwvc3RvcD4KPHN0b3Agb2Zmc2V0PSIxIiBzdG9wLWNvbG9yPSIjMDA2OWI0Ij48L3N0b3A+PC9saW5lYXJHcmFkaWVudD48L2RlZnM+Cjxwb2x5bGluZSBjbGFzcz0iY2xzLTEiIHBvaW50cz0iMCAyMDQgMjA4LjQxMyAyMDQgNDEyLjM4IDAgMCAwIDAgMjA0Ii8+CjxwYXRoIGNsYXNzPSJjbHMtMiIgZD0ibTI0NC43MjcsMzguMzU5bC00MC41OTMtLjAyNXY5Ni41MThsLTM1LjQ2LTk2LjUxOGgtMzUuMTZsLTMwLjI3Nyw4MC43MTZjLTMuMjI0LTIwLjM1Mi0yNC4yNzctMjcuMzgtNDAuODQtMzIuNjQ5LTEwLjkzNy0zLjUxMi0yMi41NDEtOC42NzgtMjIuNDM0LTE0LjM4Ny4wOTEtNC42ODcsNi4yMjUtOS4wNCwxOC4zNzctOC4zODUsOC4xNy40MzMsMTUuMzczLDEuMDkyLDI5LjcxLDguMDA2bDE0LjEwMi0yNC41NTdjLTEzLjA4OC02LjY1OC0zMS4xNjktMTAuODY3LTQ1Ljk4NS0xMC44ODNoLS4wODZjLTE3LjI3NywwLTMxLjY3Nyw1LjU5OC00MC42MDIsMTQuODI0LTYuMjIxLDYuNDQzLTkuNTcyLDE0LjYyNi05LjcxMiwyMy42NzktLjIyNywxMi40NTQsNC4zNDEsMjEuMjkyLDEzLjkzOCwyOC4zMzgsOC4xMDQsNS45NDQsMTguNDY4LDkuNzk0LDI3LjYwMywxMi42MjYsMTEuMjcsMy40OTIsMjAuNDY3LDYuNTI2LDIwLjM2LDEzLjAwMi0uMDgzLDIuMzU1LS45NzcsNC41NTItMi42NzEsNi4zMzctMi44MDcsMi44OTctNy4xMjQsMy45ODYtMTMuMDg0LDQuMDk4LTExLjQ5Ny4yNDMtMjAuMDI2LTEuNTU5LTMzLjYxLTkuNTg1bC0xMi41MzYsMjQuOTAzYzEzLjU0Niw3LjcwNSwyOS41ODYsMTIuMjIzLDQ1Ljk1MiwxMi4yMjNsMi4xMDYtLjAyNGMxNC4yNDctLjI1NiwyNS43NDUtNC4zMTYsMzQuOTI5LTExLjcxMi41MjctLjQxNiwxLjAwMS0uODQ1LDEuNDg4LTEuMjc3bC00LjA3MywxMC44NzRoMzYuODc1bDYuMTg5LTE4LjgyMmM2LjQ3NywyLjIxNCwxMy44NDcsMy40MzcsMjEuNjc2LDMuNDM3LDcuNjE4LDAsMTQuNzk1LTEuMTcsMjEuMTU2LTMuMjUybDUuOTY1LDE4LjYzN2g2MC4xMzd2LTM4Ljk2OWgxMy4xMTNjMzEuNzA2LDAsNTAuNDU2LTE2LjE0Nyw1MC40NTYtNDMuMjAyLDAtMzAuMTM5LTE4LjIxOS00My45NjktNTcuMDExLTQzLjk2OVptLTkzLjgxNiw4Mi41ODdjLTQuNzM3LDAtOS4xNzctLjgyOC0xMy4wMDYtMi4yNzVsMTIuODY2LTQwLjU5M2guMjQ0bDEyLjY0Myw0MC43MDhjLTMuODAxLDEuMzQ5LTguMTM4LDIuMTYtMTIuNzQ2LDIuMTZabTk2LjE5OS0yMy4zMjRoLTguOTQxdi0zMi43MTFoOC45NDFjMTEuOTI3LDAsMjEuNDM3LDMuOTYxLDIxLjQzNywxNi4xMzksMCwxMi42MDItOS41MSwxNi41NzItMjEuNDM3LDE2LjU3MiIvPgo8L3N2Zz4=" alt="Official SAP Logo" height="38" style="vertical-align: middle; margin-right: 25px;" />
  <img src="data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCA1NDAgMTQwIiB3aWR0aD0iNTQwIiBoZWlnaHQ9IjE0MCI+DQogIDxkZWZzPg0KICAgIDwhLS0gR3JhZGllbnRzIGZvciBKb3VsZSBEaWFtb25kIEZhY2V0cyAtLT4NCiAgICA8bGluZWFyR3JhZGllbnQgaWQ9ImpvdWxlLXRvcCIgeDE9IjAlIiB5MT0iMCUiIHgyPSIxMDAlIiB5Mj0iMTAwJSI+DQogICAgICA8c3RvcCBvZmZzZXQ9IjAlIiBzdG9wLWNvbG9yPSIjMDBGMEZGIi8+DQogICAgICA8c3RvcCBvZmZzZXQ9IjEwMCUiIHN0b3AtY29sb3I9IiMwMDcwRjIiLz4NCiAgICA8L2xpbmVhckdyYWRpZW50Pg0KICAgIDxsaW5lYXJHcmFkaWVudCBpZD0iam91bGUtbGVmdCIgeDE9IjAlIiB5MT0iMCUiIHgyPSIxMDAlIiB5Mj0iMTAwJSI+DQogICAgICA8c3RvcCBvZmZzZXQ9IjAlIiBzdG9wLWNvbG9yPSIjMDBBM0ZGIi8+DQogICAgICA8c3RvcCBvZmZzZXQ9IjEwMCUiIHN0b3AtY29sb3I9IiMwMDRCQjUiLz4NCiAgICA8L2xpbmVhckdyYWRpZW50Pg0KICAgIDxsaW5lYXJHcmFkaWVudCBpZD0iam91bGUtcmlnaHQiIHgxPSIwJSIgeTE9IjAlIiB4Mj0iMTAwJSIgeTI9IjEwMCUiPg0KICAgICAgPHN0b3Agb2Zmc2V0PSIwJSIgc3RvcC1jb2xvcj0iIzVDQkJGRiIvPg0KICAgICAgPHN0b3Agb2Zmc2V0PSIxMDAlIiBzdG9wLWNvbG9yPSIjMDA1N0Q4Ii8+DQogICAgPC9saW5lYXJHcmFkaWVudD4NCiAgICA8bGluZWFyR3JhZGllbnQgaWQ9ImpvdWxlLWNlbnRlciIgeDE9IjAlIiB5MT0iMCUiIHgyPSIxMDAlIiB5Mj0iMTAwJSI+DQogICAgICA8c3RvcCBvZmZzZXQ9IjAlIiBzdG9wLWNvbG9yPSIjRTBGN0ZGIi8+DQogICAgICA8c3RvcCBvZmZzZXQ9IjEwMCUiIHN0b3AtY29sb3I9IiMwMDgwRkYiLz4NCiAgICA8L2xpbmVhckdyYWRpZW50Pg0KICAgIDxsaW5lYXJHcmFkaWVudCBpZD0iZ2xvdy1yaW5nIiB4MT0iMCUiIHkxPSIwJSIgeDI9IjEwMCUiIHkyPSIxMDAlIj4NCiAgICAgIDxzdG9wIG9mZnNldD0iMCUiIHN0b3AtY29sb3I9IiMwMEYwRkYiIHN0b3Atb3BhY2l0eT0iMC44Ii8+DQogICAgICA8c3RvcCBvZmZzZXQ9IjEwMCUiIHN0b3AtY29sb3I9IiMwMDUwRDAiIHN0b3Atb3BhY2l0eT0iMC4yIi8+DQogICAgPC9saW5lYXJHcmFkaWVudD4NCiAgICA8ZmlsdGVyIGlkPSJnbG93IiB4PSItMjAlIiB5PSItMjAlIiB3aWR0aD0iMTQwJSIgaGVpZ2h0PSIxNDAlIj4NCiAgICAgIDxmZUdhdXNzaWFuQmx1ciBzdGREZXZpYXRpb249IjQiIHJlc3VsdD0iYmx1ciIvPg0KICAgICAgPGZlQ29tcG9zaXRlIGluPSJTb3VyY2VHcmFwaGljIiBpbjI9ImJsdXIiIG9wZXJhdG9yPSJvdmVyIi8+DQogICAgPC9maWx0ZXI+DQogIDwvZGVmcz4NCg0KICA8IS0tIEdsb3dpbmcgYmFja2dyb3VuZCByaW5nIC0tPg0KICA8Y2lyY2xlIGN4PSI3MCIgY3k9IjcwIiByPSI1NCIgZmlsbD0ibm9uZSIgc3Ryb2tlPSJ1cmwoI2dsb3ctcmluZykiIHN0cm9rZS13aWR0aD0iMi41IiBvcGFjaXR5PSIwLjYiLz4NCiAgPGNpcmNsZSBjeD0iNzAiIGN5PSI3MCIgcj0iNjIiIGZpbGw9Im5vbmUiIHN0cm9rZT0iIzAwQTNGRiIgc3Ryb2tlLXdpZHRoPSIxIiBzdHJva2UtZGFzaGFycmF5PSI0IDQiIG9wYWNpdHk9IjAuNCIvPg0KDQogIDwhLS0gSm91bGUgTXVsdGktRmFjZXRlZCBDcnlzdGFsIERpYW1vbmQgKENlbnRlcmVkIGF0IHg9NzAsIHk9NzApIC0tPg0KICA8ZyBmaWx0ZXI9InVybCgjZ2xvdykiPg0KICAgIDwhLS0gVG9wIEFwZXggRmFjZXQgLS0+DQogICAgPHBvbHlnb24gcG9pbnRzPSI3MCwyMiA4OCw1MiA3MCw2MiA1Miw1MiIgZmlsbD0idXJsKCNqb3VsZS10b3ApIi8+DQogICAgPCEtLSBMZWZ0IFdpbmcgRmFjZXQgLS0+DQogICAgPHBvbHlnb24gcG9pbnRzPSI1Miw1MiA3MCw2MiA1MCw4OCAyOCw2OCIgZmlsbD0idXJsKCNqb3VsZS1sZWZ0KSIvPg0KICAgIDwhLS0gUmlnaHQgV2luZyBGYWNldCAtLT4NCiAgICA8cG9seWdvbiBwb2ludHM9Ijg4LDUyIDExMiw2OCA5MCw4OCA3MCw2MiIgZmlsbD0idXJsKCNqb3VsZS1yaWdodCkiLz4NCiAgICA8IS0tIENlbnRyYWwgQ3J5c3RhbCBDb3JlIC0tPg0KICAgIDxwb2x5Z29uIHBvaW50cz0iNzAsNjIgOTAsODggNzAsMTE4IDUwLDg4IiBmaWxsPSJ1cmwoI2pvdWxlLWNlbnRlcikiLz4NCiAgICA8IS0tIEJvdHRvbSBMZWZ0IEZhY2V0IC0tPg0KICAgIDxwb2x5Z29uIHBvaW50cz0iNTAsODggNzAsMTE4IDQyLDk0IiBmaWxsPSIjMDAzODgyIiBvcGFjaXR5PSIwLjkiLz4NCiAgICA8IS0tIEJvdHRvbSBSaWdodCBGYWNldCAtLT4NCiAgICA8cG9seWdvbiBwb2ludHM9IjkwLDg4IDk4LDk0IDcwLDExOCIgZmlsbD0iIzAwMkQ2OCIgb3BhY2l0eT0iMC45Ii8+DQogICAgPCEtLSBDZW50ZXIgU3BhcmtsZSBIaWdobGlnaHRzIC0tPg0KICAgIDxwb2x5Z29uIHBvaW50cz0iNzAsNDIgNzQsNTggOTAsNjIgNzQsNjYgNzAsODIgNjYsNjYgNTAsNjIgNjYsNTgiIGZpbGw9IiNGRkZGRkYiIG9wYWNpdHk9IjAuOTUiLz4NCiAgICA8Y2lyY2xlIGN4PSI3MCIgY3k9IjYyIiByPSIzIiBmaWxsPSIjRkZGRkZGIi8+DQogICAgPCEtLSBDb3JuZXIgTWljcm8tc3RhcnMgLS0+DQogICAgPGNpcmNsZSBjeD0iMTA2IiBjeT0iNDAiIHI9IjIiIGZpbGw9IiMwMEYwRkYiLz4NCiAgICA8Y2lyY2xlIGN4PSIzNCIgY3k9Ijk4IiByPSIxLjUiIGZpbGw9IiMwMEYwRkYiLz4NCiAgPC9nPg0KDQogIDwhLS0gVHlwb2dyYXBoeSAvIEJyYW5kIExvY2t1cCAtLT4NCiAgPCEtLSAiU0FQIiBCYWRnZSAvIFRleHQgLS0+DQogIDxnIHRyYW5zZm9ybT0idHJhbnNsYXRlKDE0NSwgMzgpIj4NCiAgICA8cmVjdCB4PSIwIiB5PSIyIiB3aWR0aD0iNjAiIGhlaWdodD0iMjgiIHJ4PSI0IiBmaWxsPSIjMDA3MEYyIi8+DQogICAgPHRleHQgeD0iMzAiIHk9IjIxIiBmb250LWZhbWlseT0iLWFwcGxlLXN5c3RlbSwgQmxpbmtNYWNTeXN0ZW1Gb250LCAnU2Vnb2UgVUknLCBSb2JvdG8sIEhlbHZldGljYSwgQXJpYWwsIHNhbnMtc2VyaWYiIGZvbnQtc2l6ZT0iMTYiIGZvbnQtd2VpZ2h0PSI5MDAiIGZpbGw9IiNGRkZGRkYiIHRleHQtYW5jaG9yPSJtaWRkbGUiIGxldHRlci1zcGFjaW5nPSIxIj5TQVA8L3RleHQ+DQogICAgDQogICAgPCEtLSAiSk9VTEUiIFRleHQgLS0+DQogICAgPHRleHQgeD0iNzQiIHk9IjI1IiBmb250LWZhbWlseT0iLWFwcGxlLXN5c3RlbSwgQmxpbmtNYWNTeXN0ZW1Gb250LCAnU2Vnb2UgVUknLCBSb2JvdG8sIEhlbHZldGljYSwgQXJpYWwsIHNhbnMtc2VyaWYiIGZvbnQtc2l6ZT0iMzAiIGZvbnQtd2VpZ2h0PSI4MDAiIGZpbGw9IiMwQjI1NDUiIGxldHRlci1zcGFjaW5nPSIxIj5Kb3VsZTwvdGV4dD4NCiAgICANCiAgICA8IS0tICJTVFVESU8iIFBpbGwgQmFkZ2UgLS0+DQogICAgPHJlY3QgeD0iMTc1IiB5PSI0IiB3aWR0aD0iODYiIGhlaWdodD0iMjQiIHJ4PSIxMiIgZmlsbD0iI0U4RjRGRCIgc3Ryb2tlPSIjMDA3MEYyIiBzdHJva2Utd2lkdGg9IjEuNSIvPg0KICAgIDx0ZXh0IHg9IjIxOCIgeT0iMjAiIGZvbnQtZmFtaWx5PSItYXBwbGUtc3lzdGVtLCBCbGlua01hY1N5c3RlbUZvbnQsICdTZWdvZSBVSScsIFJvYm90bywgSGVsdmV0aWNhLCBBcmlhbCwgc2Fucy1zZXJpZiIgZm9udC1zaXplPSIxMiIgZm9udC13ZWlnaHQ9IjcwMCIgZmlsbD0iIzAwNzBGMiIgdGV4dC1hbmNob3I9Im1pZGRsZSIgbGV0dGVyLXNwYWNpbmc9IjEuNSI+U1RVRElPPC90ZXh0Pg0KDQogICAgPCEtLSBTdWJ0aXRsZTogRW50ZXJwcmlzZSBCdXNpbmVzcyBBSSAmIEF1dG9ub21vdXMgQWdlbnRzIC0tPg0KICAgIDx0ZXh0IHg9IjAiIHk9IjU2IiBmb250LWZhbWlseT0iLWFwcGxlLXN5c3RlbSwgQmxpbmtNYWNTeXN0ZW1Gb250LCAnU2Vnb2UgVUknLCBSb2JvdG8sIEhlbHZldGljYSwgQXJpYWwsIHNhbnMtc2VyaWYiIGZvbnQtc2l6ZT0iMTMiIGZvbnQtd2VpZ2h0PSI2MDAiIGZpbGw9IiM1NTZCODIiIGxldHRlci1zcGFjaW5nPSIwLjUiPkVudGVycHJpc2UgQnVzaW5lc3MgQUkg4oCiIENvcGlsb3QgJmFtcDsgQWdlbnQgUGxhdGZvcm08L3RleHQ+DQogIDwvZz4NCjwvc3ZnPg==" alt="SAP Joule Studio Logo" height="48" style="vertical-align: middle;" />
</p>

---

### 🏛️ Official SAP Reference & Enterprise Attribution

> [!NOTE]
> **Enterprise Architecture & Course Mapping**
> * **Master Curriculum:** SAP Joule 101 Knowledge Universe
> * **Module 2:** Joule Across SAP Products
> * **Primary Technical Standard:** SAP BTP System Landscape, SAP Cloud Identity Services (IAS/IPS), SAP Build Work Zone, and S/4HANA Cloud Integration.
> * **Target Audience:** SAP Functional Consultants, Enterprise Architects, Basis/Cloud Administrators, and Technical Integration Leads.
> * **Trademarks:** SAP S/4HANA, SAP Ariba, SAP BTP, SAP Analytics Cloud, and SAP Integration Suite are registered trademarks of SAP SE.

---

### Executive Summary
Enabling conversational analytics in **SAP Analytics Cloud** requires more than simple text-to-SQL translation. It requires semantic indexing, dual OAuth client separation, and analytical model governance via the **Just Ask** engine.

---

### 1. Why Conversational Analytics Isn't Simple

Generic chatbots fail at enterprise analytics because they lack understanding of dimensional hierarchies, measure aggregations, and currency conversions. SAC models must be semantically enriched through the "Just Ask" engine before Joule can reason over them.

---

### 2. Dual OAuth Client Architecture

```text
 ┌────────────────────────────────────────────────────────────────────────┐
 │                    DUAL OAUTH CLIENT ARCHITECTURE                      │
 ├────────────────────────────────────────────────────────────────────────┤
 │                                                                        │
 │  1. DESIGN-TIME OAUTH CLIENT:                                          │
 │     • Used by SAP Build Work Zone / CDM                                │
 │     • Discovers analytical models, measures, and role definitions      │
 │                                                                        │
 │  2. RUNTIME OAUTH CLIENT:                                              │
 │     • Evaluates conversational queries using user's delegated identity │
 │     • Enforces Data Access Control (DAC) so users only see their data  │
 │                                                                        │
 └────────────────────────────────────────────────────────────────────────┘
```

---

### 3. System Formation Prerequisite

Joule requires an active **System Formation** in BTP Cockpit linking SAC to at least one transactional system (S/4HANA or SuccessFactors). This ensures analytical insights are contextually linked to operational workflows.
