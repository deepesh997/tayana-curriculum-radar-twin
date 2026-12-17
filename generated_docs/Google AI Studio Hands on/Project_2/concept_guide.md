# 📘 Project 2: PDF Analyzer (Summary + Q&A) (DocLens)
## Concept Document (`concept_guide.md`)
### Lead Course Director: Deepesh Jain

---

### Overview
A small web app where a user uploads a PDF (notes, invoice, contract, report). The app sends the PDF to Gemini, shows a short summary, key points and a table of important fields, and lets the user ask questions about the document in plain language. Answers quote the page or section they came from.

**Estimated Time:** 45 – 90 Minutes • **Mode:** Google AI Studio Build Mode

---

### 1. Core Concepts Taught
* **Multimodal File Upload (PDF):** Sending uploaded PDF documents directly to Gemini from a web app.
* **Structured JSON Extraction (`responseSchema`):** Extracting `title`, `summary`, `keyPoints[]`, `fields[]`, and `documentType` into predictable UI cards and tables.
* **Grounded Q&A with Citations:** Returning `{ answer, source, found }` and instructing Gemini to say `"Not found in this document"` rather than hallucinating.
* **Multi-Turn Document Chat:** Passing prior Q&A history so follow-up questions like *"and when is it due?"* resolve against the uploaded PDF.

```mermaid
flowchart LR
    Upload["PDF Upload<br>(Drag & Drop / Picker)"] --> Gemini1["Gemini Flash<br>(Analysis JSON Schema)"]
    Gemini1 --> Views["Summary + Key Points<br>+ Fields Table"]
    Views --> QA["Ask About Document<br>(Follow-up Chat Thread)"]
    QA --> Gemini2["Gemini Flash<br>(Q&A Schema + Citations)"]
    Gemini2 --> Export["Download Summary .txt"]
```
