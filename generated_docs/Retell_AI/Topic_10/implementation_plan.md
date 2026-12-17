# Implementation Plan: Retell AI Hands-On Beginner Course
## Topic 10: Analytics, Monitoring, and Latency Optimization (Step-by-Step Guide)

This step-by-step guide walks you through navigating the latency debugger, reading waterfall graphs, identifying bottlenecks, swapping LLM models, compressing prompt sizes, choosing fast synthesized voices, and validating your optimized latency baselines.

---

### Step 1: Open the Latency Debugger Dashboard
To optimize your voice agent, you must first inspect the baseline latency traces from previous calls:
1. Log into your Retell AI Dashboard.
2. In the left navigation menu, click on **Call Logs**.
3. Select a completed conversation (e.g., from Topic 8) and click **View Debugger** or **Latency Graph**.
4. Analyze the waterfall chart breakdown:
   *   **Speech-to-Text (STT) Latency:** The delay in converting voice audio to text (typically 120ms - 220ms).
   *   **LLM Latency / Time-to-First-Token (TTFT):** The time the LLM takes to process the context window and output the first token (typically 250ms - 600ms).
   *   **Text-to-Speech (TTS) Latency:** The delay in synthesizing the first text character into audio bytes (typically 100ms - 250ms).
   *   **Network Transport (RTT):** The transit delay routing audio packets to the client (typically 50ms - 150ms).
5. Record your baseline **P90 End-to-End Latency** (e.g., 1.25 seconds).

---

### Step 2: Track API Billed Costs
Before optimizing, check the financial overhead of your call:
1. Scroll to the **Billing** or **Session Info** section of the call log detail.
2. Observe the cost components:
   *   **Retell Base Minutes:** Billed per-minute rate.
   *   **Telephony / Carrier Charges:** Telephony trunk line usage cost.
   *   **LLM Tokens Billed:** Number of input prompt tokens and output tokens generated. Note how bloated prompts increase token bills.

---

### Step 3: Switch to an Optimized, Fast LLM Model
Large models (like GPT-4o) have high intelligence but higher latency. For standard receptionist tasks, smaller models (like GPT-4o-mini) provide a major latency reduction:
1. Navigate to **Agents** and select `Trainee_Sarah_Receptionist`.
2. In the agent configuration panel, find **LLM Model**.
3. Change the model parameter from `gpt-4o` to `gpt-4o-mini` (or `claude-3-5-haiku`).
4. Click **Save**.

---

### Step 4: Refactor and Compress the LLM System Prompt
A larger prompt increases the input token size, leading to longer processing delays. Compressing instructions speeds up LLM Time-to-First-Token (TTFT):
1. Locate your LLM Prompt text block.
2. Optimize your prompt instructions by trimming filler words:

*   **Before (Bloated Prompt - 110 words):**
    > "You are Sarah, and you are working as a receptionist for our office which is located at 123 Main Street. Your job is to answer calls and be polite. When customers call, make sure to ask them how they are doing today, then tell them a brief overview of the company history, which is that we were founded in 2015 by three colleagues. After that, ask for their name and help them. Always speak in a friendly tone and make sure you do not rush the customer."
*   **After (Optimized Prompt - 33 words):**
    > "Role: Sarah, office receptionist.  
    > Tone: Polite, brief.  
    > Goal: Help callers.  
    > Instructions: Speak in 1-2 short sentences. Welcome the user, ask for their name, and address their request."

3. Paste the optimized prompt into the dashboard and click **Save**.

---

### Step 5: Select a Low-Latency Text-to-Speech (TTS) Voice
Different voice models are optimized for speed over others:
1. In the agent settings, navigate to the **Voice Configuration** panel.
2. Switch your voice selection to a high-speed model variant:
   *   *ElevenLabs Standard* -> Switch to **ElevenLabs Turbo** (designed for low-latency voice streaming).
   *   Alternatively, select a native **Retell Low-Latency** voice.
3. Save configurations.

---

### Step 6: Test and Compare Performance Baselines
1. Open the agent playground and launch a test call.
2. Say: `"Hi, is this Sarah?"`
3. Engage in a brief dialogue and hang up.
4. Go to **Call Logs** and open the new call record's latency graph.
5. Compile and compare your baseline metrics:

| Performance Metric | Baseline (Before) | Optimized (After) | Improvement |
| :--- | :--- | :--- | :--- |
| **LLM Model** | `gpt-4o` | `gpt-4o-mini` | - |
| **Prompt Size** | ~110 words | ~33 words | 70% smaller |
| **TTS Voice Model** | ElevenLabs Standard | ElevenLabs Turbo | - |
| **Time-to-First-Token (TTFT)** | 480 ms | 190 ms | -290 ms |
| **Total End-to-End Latency** | 1.25 seconds | 680 ms | **-570 ms (45% faster!)** |
| **Token Cost / call** | Higher | Minimal | Lowered billing |
