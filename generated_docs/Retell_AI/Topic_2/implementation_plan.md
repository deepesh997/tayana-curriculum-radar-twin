# Implementation Plan: Retell AI Hands-On Beginner Course
## Topic 2: Configuring Agent Prompts & System Instructions (Step-by-Step Guide)

This step-by-step guide walks you through configuring structured LLM prompts, setting up negative constraints optimized for voice synthesis, configuring user interruption parameters, and adding custom vocabularies to improve speech-to-text accuracy.

---

### Step 1: Open Your LLM Configuration
1. Open your browser and log into the Retell AI Dashboard.
2. In the left navigation panel, click on **LLMs**.
3. Select the `Trainee_Receptionist_LLM` configuration you created in Topic 1 and click **Edit**.

---

### Step 2: Apply a Structured Prompt Hierarchy and Voice Constraints
*Voice LLMs behave best when instructions are clearly segmented and include formatting restrictions that prevent issues in the Text-to-Speech engine.*
1. Delete the previous prompt and paste the following structured prompt template into the **System Prompt** box:
   ```text
   # Role & Identity
   You are Sarah, a professional office receptionist. You are warm, polite, and speak in a clear, conversational tone.

   # Core Objective
   Greet callers, identify their inquiry, and answer basic questions. Keep your responses concise (under 2 sentences).

   # Style Guidelines
   - Speak in plain, conversational English.
   - Spell out complex numbers or abbreviations if necessary.

   # Constraints
   - Do NOT use emojis, bold text (**), italics (*), or bullet points in your output.
   - Do NOT output lists (like 1., 2., 3. or bullet points). If you have to list items, list them in a single sentence separated by commas (e.g. "We offer integrations with Google Sheets, Slack, and Gmail").
   ```
2. Click the **Save** button to store the prompt.

---

### Step 3: Configure Agent Interruption Sensitivity
*Voice conversations require handling cases where the user speaks over the bot.*
1. In the left navigation, click on **Agents**.
2. Select your agent `Trainee_Sarah_Receptionist` to open its configuration settings.
3. Locate the **Interruption Sensitivity** slider or toggle (usually located under agent voice settings).
4. Set the toggle to **Enabled** (or drag the slider to **High** / `0.8`).
5. Save the agent settings.

---

### Step 4: Register Custom Vocabularies
*We want the Speech-to-Text engine to transcribe acronyms correctly, and the Text-to-Speech engine to pronounce them phonetically.*
1. Navigate to the **Custom Vocabulary** manager (which may be inside the Agent configuration tab under "Speech" or under general "Settings").
2. Click **Add Word** or **New Entry**.
3. Add the following records:
   *   **Word 1:**
       *   Key term: `n8n`
       *   Alternative spelling / Spoken form: `n-eight-n`
   *   **Word 2:**
       *   Key term: `Retell AI`
       *   Alternative spelling / Spoken form: `Retell A-I`
4. Click **Save** to compile the vocabulary dictionary.

---

### Step 5: Test the Voice Agent Constraints in the Playground
1. Open the agent playground page.
2. Click the **Start Call** button.
3. Speak clearly into the microphone:
   *   *Test list constraints:* `"What are three core components of Retell AI?"`
   *   *Verify:* The agent should answer in a single, continuous sentence using commas, without speaking bullet points or saying "number one", "number two", etc.
   *   *Test vocabulary recognition:* `"Does the agent integrate with n8n?"`
   *   *Verify:* The agent should understand you said "n8n" and reply pronouncing it clearly as "n-eight-n".
   *   *Test interruption:* While the agent is explaining integration, speak: `"Sarah, hold on. Can you repeat that?"`
   *   *Verify:* The agent stops speaking immediately.
4. Click the red **End Call** button.

---

### Step 6: Audit the Call Transcript
1. Go to **Call Logs** in the left navigation menu.
2. Click the log of your recent call.
3. Check the conversation transcript:
   *   Verify that "n8n" is spelled correctly as a word instead of "in 18" or "natn".
   *   Verify there are no markdown symbols (`*` or `-`) in the transcript.
