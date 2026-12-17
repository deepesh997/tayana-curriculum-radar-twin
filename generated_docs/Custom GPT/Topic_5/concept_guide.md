# Concept Guide: Custom GPT Hands-On Course
## Topic 5: Using Knowledge Files (RAG Basics)

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_5/requirement_document.md) | **Concept Guide** | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_5/implementation_plan.md) | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_5/test_plan.md)

---


### 1. What Are Knowledge Files?

Knowledge files are documents uploaded to a Custom GPT to provide authoritative, domain-specific information. They act as the GPT's trusted reference material, grounding its answers in verified facts rather than general model knowledge.


### 2. When to Use Knowledge Files

* Policies —  HR policies, compliance rules, terms of service, internal guidelines.
* FAQs —  Common questions and their approved answers.
* Product documentation —  Specifications, features, pricing, usage guides.
* Internal manuals —  SOPs, process documents, training material.

### 3. Knowledge vs. Instructions

It's important to distinguish these two components, as they serve different roles:

* Instructions = behavior —  Define how the GPT acts (role, tone, scope, format).
* Knowledge files = facts —  Define what the GPT knows and can reference.
A GPT can have excellent instructions but still give wrong answers if its knowledge files are missing, outdated, or poorly structured — and vice versa.


### 4. Retrieval Augmented Generation (RAG)

RAG is the process by which the GPT retrieves relevant content from uploaded files before generating an answer. Instead of relying purely on what the model already "knows," it searches the uploaded documents for relevant sections and grounds its response in that content. This significantly reduces hallucination and improves accuracy for domain-specific queries.


### 5. Limitations of Knowledge Files

* Cannot reason beyond provided content —  The GPT can't infer facts that aren't in the documents; it can only work with what's there.
* Poorly structured files reduce accuracy —  Files with unclear headings, inconsistent formatting, or scanned images (instead of text) are harder to retrieve from correctly.
* Outdated or conflicting documents can lead to inconsistent or incorrect answers if not properly maintained.

### 6. Best Practices for Knowledge Files

* Keep files clean, well-organized, and clearly sectioned (headings, bullet points, short paragraphs).
* Avoid duplicate or conflicting information across multiple files.
* Regularly update knowledge files to prevent stale or incorrect answers.
* Pair knowledge files with clear instructions that tell the GPT to prioritize file content over general knowledge.

> [!NOTE]
> 7. Key Takeaways
> Knowledge files ground a GPT's answers in real, authoritative facts — they are the "source of truth."
> RAG allows the GPT to retrieve relevant content dynamically rather than relying on memorized general knowledge.
> Knowledge files complement instructions — one defines facts, the other defines behavior.
> Well-structured files and clear instructions together are the strongest defense against hallucinated answers.

