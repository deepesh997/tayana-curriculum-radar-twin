# 📋 Project 2: PDF Analyzer (Summary + Q&A) (DocLens)
## Requirement Document (`requirement_document.md`)
### Lead Course Director: Deepesh Jain

---

### 1. Project Scope
A small web app where a user uploads a PDF (notes, invoice, contract, report). The app sends the PDF to Gemini, shows a short summary, key points and a table of important fields, and lets the user ask questions about the document in plain language. Answers quote the page or section they came from.

### 2. Functional & Non-Functional Requirements
| ID | Requirement | Priority | Acceptance Criteria |
| :---: | :--- | :---: | :--- |
| **REQ-01** | PDF Upload & Validation | Must Have | Drag-and-drop and file picker accepting `.pdf` only; displays file name and page count; friendly error for non-PDF or oversized files. |
| **REQ-02** | Structured Document Analysis | Must Have | Renders Summary (5–8 lines), Key Points (bullets), and Important Fields (2-column table of names, dates, amounts, reference numbers). |
| **REQ-03** | Grounded Q&A with Sources | Must Have | Question box disabled until PDF is uploaded; answers quote `Source: page X` or section name, or return `"Not found in this document"`. |
| **REQ-04** | Loading & Error States | Must Have | Skeleton/loading state while reading PDF; empty question or API failure shows friendly error without crashing. |
| **REQ-05** | Follow-Up Chat Thread | Nice to Have | Preserves earlier questions and answers so follow-ups like *"and when is it due?"* understand document context. |
| **REQ-06** | Download Summary `.txt` | Nice to Have | Exports summary, key points, and fields table as a readable `.txt` file with `"Saved"` confirmation. |
| **REQ-07** | Example Chips & Clear | Nice to Have | Quick question chips (`"What is this document about?"`, `"List all dates"`) and a `"Clear"` button to reset. |

### 3. Security & Error-Handling Gates
* Never hardcode `GEMINI_API_KEY` in client code or GitHub commits.
* Validate file type (PDF only), file size, and non-empty question before calling Gemini.
* Parse JSON safely with 1 automatic retry, then show a clear fallback error banner.
