# Lesson 2: ReAct Prompting Framework, Reflection Patterns, and Critical Thinking Prompts
## Concept Guide • Topic 7: Advanced Planning, Reasoning, and Self-Correction

---

### Overview

This concept guide examines advanced cognitive and reasoning architectures for AI agents in n8n. You will explore the operational mechanics of the ReAct (Reasoning and Acting) prompting framework, analyze self-reflection patterns (where an agent evaluates and refines its own work before responding), learn how to write critical-thinking instructions, and configure validation logic to optimize execution efficiency.

This guide focuses on:
*   Deconstructing the mechanics of the ReAct prompting framework.
*   Implementing Self-Reflection loops on the n8n canvas.
*   Crafting critical-thinking system prompts and validation directives.
*   Managing token usage and loop ceilings during multi-turn self-audits.
*   Tracing the step-by-step lifecycle of an agentic self-correction workflow.

#### Learning Objectives
By the end of this lesson, you should be able to:
*   **Explain** the ReAct framework's iteration steps (Thought -> Action -> Observation).
*   **Describe** the workflow structure of a Self-Reflection (critic-corrector) pattern.
*   **Draft** critical-thinking system instructions that force an agent to check its own work.
*   **Configure** ceiling guardrails to prevent infinite correction loops.
*   **Map** the data path that occurs when an agent audits, rejects, and corrects an output.

---

### 1. The ReAct Prompting Framework

When you prompt a standard LLM, it tries to answer your question immediately in a single forward pass. While this works for simple questions, it often fails for complex tasks requiring calculation, database checks, or sequential planning. To solve this, advanced agents use the **ReAct (Reasoning + Acting)** framework.

> **Simple definition**
>
> *The ReAct Framework is an prompting paradigm that forces an LLM to alternate between reasoning steps (thinking about what to do) and action steps (calling tools) to solve complex problems.*

#### The Mechanics of ReAct Prompting

Under the hood, n8n's AI Agent node injects specific system instructions that guide the model to follow a strict text loop:

1.  **Thought:** The model analyzes the current state and writes down its logical plan.
2.  **Action:** The model outputs a structured tool call block.
3.  **Observation:** n8n runs the tool and appends the result to the conversation context.
4.  **Repeat:** The model reads the observation, writes its next Thought, and continues.

---

### 2. Self-Reflection & Auto-Correction Patterns

A common failure mode of AI agents is generating outputs that look correct but violate logical rules, contain invalid formatting, or include fabricated (hallucinated) data. To solve this, developers implement **Self-Reflection Patterns**.

> **Simple idea**
>
> *Self-Reflection is like having a "writer agent" draft a response and a "copyeditor agent" review it for errors before it is shown to the user.*

#### Standard Execution vs. Self-Reflection

The table below compares a standard agent run with a reflection-based execution:

| Operational Feature | Standard Forward Agent | Reflection/Self-Correction Agent |
| :--- | :--- | :--- |
| **Logic Flow** | User Query -> LLM -> Output delivered to user. | User Query -> LLM draft -> Self-Audit -> Correction loop -> Output. |
| **Output Integrity** | Prone to hallucinations, formatting errors, or rule violations. | High. Errors are intercepted and corrected in the background. |
| **Execution Steps** | Single LLM invocation cycle. | Multiple LLM cycles (1 to draft, 1 to audit, 1+ to correct). |
| **Latency & Cost** | Low latency, low token usage. | Higher latency and token costs due to nested loops. |
| **Best Use Case** | Fast conversational Q&A, simple status checks. | Writing code, generating legal reports, complex JSON validation. |

---

### 3. Writing Critical-Thinking Prompts & Validation Directives

To force an agent to audit itself, you must write **Critical-Thinking Directives** in its system instructions. These directives define a strict quality checklist the agent must verify before outputting its final response.

#### Framing Audit Instructions:

*   **Step-by-Step Verification:** `"Before outputting your final answer, write down a 'Critique' block where you explicitly verify that your answer satisfies all system constraints."`
*   **Constraint Checking:** `"Check if your output contains any assumptions. If so, rewrite the output to remove them."`
*   **Format Validation:** `"Verify that the generated string is valid JSON and contains all required keys. If any keys are missing, run the generation step again."`

---

### 4. Loop Ceilings & Token Management in Reflection

While self-reflection improves accuracy, it carries the risk of **infinite correction loops**. If the "auditor" logic repeatedly rejects the "writer's" output, the agent will loop indefinitely, consuming excessive API tokens and increasing latency.

#### Strategies to Manage Reflection Loops:

1.  **Set Tight Loop Ceilings:** Set the n8n AI Agent node's **Max Iterations** property to a maximum of `3` or `4` runs.
2.  **Explicit Exit Conditions:** Instruct the agent in the system prompt to exit and return the best available draft if a correction attempt has failed twice.
3.  **Use Dedicated Validator Tools:** Connect a custom JavaScript **Code Tool** that runs standard schema validations (e.g. checking JSON parsing). If the tool outputs a validation error, the agent receives a concrete correction clue (Observation) instead of guessing what was wrong.

---

### 5. The Reflection and Self-Correction Lifecycle

Let us trace how an agentic self-correction loop processes a user request.

#### Step-by-Step Data Flow:

```
Step 1: User Query
  │   "Generate a valid JSON ticket for order 404, setting category to Billing."
  ▼
Step 2: Draft Generation (Iteration 1)
  │   Agent writes Thought: "I will generate the JSON block."
  │   Output Draft: "Here is your JSON: { category: 'Billing', id: 404 }" (Syntax error: invalid quotes)
  ▼
Step 3: Self-Reflection Audit (Iteration 2)
  │   Agent reads prompt guardrail: "Verify JSON syntax."
  │   Thought: "Critique: The generated JSON uses single quotes around key values, which is invalid JSON standard. I must fix this."
  ▼
Step 4: Correction Step (Iteration 3)
  │   Agent rewrites: "{ \"category\": \"Billing\", \"id\": 404 }"
  │   Thought: "Critique: The syntax is correct. All keys are present."
  ▼
Step 5: Output Parsing & Delivery
      Structured Output Parser maps keys successfully.
      Final JSON delivered to user.
```

---

### 6. Common Beginner Misunderstandings

#### Misunderstanding 1: "The agent checks its own work automatically without instructions."
*   **The Reality:** LLMs generate text token-by-token. Once a word is generated, the model cannot delete it or change it during that forward pass. Unless you explicitly instruct the model to write a critique draft, analyze it, and then generate a corrected version, it will output its first attempt immediately, errors and all.

#### Misunderstanding 2: "Plan-and-Solve architecture is the same as ReAct."
*   **The Reality:** ReAct is an interactive loop that alternates between thinking and executing actions step-by-step. Plan-and-Solve builds a complete script of actions *before* running any tools. ReAct is better for tasks requiring intermediate feedback, while Plan-and-Solve is better for structured, predictable operations.

#### Misunderstanding 3: "Self-reflection agents are 100% immune to logical errors."
*   **The Reality:** If the underlying LLM's reasoning capacity is low (e.g., using a smaller, lightweight model), the "auditor" logic will fail to detect errors, or the "writer" logic will fail to correct them. Robust self-reflection requires high-quality models (like GPT-4o or Claude 3.5 Sonnet).

---

### 7. Key Terms Every Beginner Should Know

| Term | Definition |
| :--- | :--- |
| **ReAct Framework** | Reasoning and Acting: An iterative prompting loop where agents think before choosing tool actions. |
| **Self-Reflection** | The process where an agent evaluates its own intermediate outputs against rules before finalizing them. |
| **Loop Ceiling** | The hard limit on reasoning loops (Max Iterations) to prevent runaway execution costs. |
| **Critique Block** | A designated section in the prompt where the model writes down an audit of its current draft. |
| **Forward Pass** | The standard, single-cycle generation flow of an LLM without intermediate feedback loops. |
| **Hallucination Mitigation** | Prompt strategies and constraints designed to minimize fabricated or incorrect outputs. |

---

### 8. Key Takeaways

*   **ReAct structures logic:** The ReAct loop forces agents to state plans (Thoughts) before executing changes (Actions).
*   **Audit before outputting:** Use reflection patterns to inspect drafts against constraints, improving JSON schema compliance.
*   **Prune runaway loops:** Set loop ceilings (Max Iterations) to manage token consumption and API costs.
*   **Clear checklists work best:** Define step-by-step quality rules in the system prompt to guide the self-audit process.

---

### 9. Reflection Questions

1.  **If you instruct an agent to translate a document and verify that no brand names are translated, how would you structure the prompt to use self-reflection?**
    *   *Answer:* You would instruct the agent: `"First, translate the text. Second, review your translation and check if any brand names were changed. Third, if brand names were modified, rewrite the translation to restore the original brand names. Fourth, output the final verified translation."`
2.  **What is the risk of having a very long self-reflection checklist in an agent's system prompt?**
    *   *Answer:* It increases prompt token counts, driving up API costs. It can also cause model confusion, leading the agent to fail to satisfy conflicts in the checklist or time out during reasoning loops.
3.  **Why is ReAct prompting highly susceptible to API token depletion compared to standard conversational prompts?**
    *   *Answer:* Because ReAct alternates loops, sending the entire conversation history, intermediate thoughts, and tool observations back to the LLM with *every single iteration*, creating a massive, compounding token payload.
4.  **If an agent node gets stuck in a loop trying to correct a JSON syntax error, how can you use a validator tool to help it exit?**
    *   *Answer:* Connect a JavaScript code validator tool. When the agent generates a draft, pass it to the validator. If validation fails, the tool returns the exact error traceback (e.g. `"Missing double quotes on line 2"`). The agent reads this observation and can pinpoint the correction, instead of guessing.

---

### 10. What Comes Next

In **Lesson 4 (Hands-On)**, you will implement a self-reflection loop. You will build an agent tasked with generating structured JSON summaries. You will write critical-thinking instructions and validation checks, monitor how the agent critiques and corrects its own draft formats, and set loop ceilings to optimize run costs.
