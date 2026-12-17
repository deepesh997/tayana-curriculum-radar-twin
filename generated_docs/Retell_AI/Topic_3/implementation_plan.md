# Implementation Plan: Retell AI Hands-On Beginner Course
## Topic 3: Voices, Speech Synthesis, & Pronunciation (Step-by-Step Guide)

This step-by-step guide walks you through navigating voice selections, comparing different TTS providers (ElevenLabs, Play.ht, Deepgram), tuning speech rate and pitch settings, creating custom pronunciation dictionaries with phonetic spellings, and auditing time-to-first-byte (TTFB) latency.

---

### Step 1: Access Voice Settings
1. Log into your Retell AI Dashboard at `https://dashboard.retellai.com/`.
2. In the left navigation sidebar, click on **Voices**.
3. Here you will see a list of pre-configured voices and options to explore voice providers.

---

### Step 2: Compare TTS Providers
*Different TTS providers offer different trade-offs between naturalness/expressiveness and time-to-first-byte (TTFB) latency.*
1. Review the available providers on the screen:
   *   **ElevenLabs:** High-fidelity, highly expressive, and emotional voices. Ideal for human-like realism, but has a higher time-to-first-byte (TTFB) latency (typically 500ms - 800ms).
   *   **Play.ht:** High quality and conversational. Offers a good balance of natural delivery and customizable parameters.
   *   **Deepgram (Aura):** Built for speed and low latency. Ideal for fast-paced customer service, having a very low TTFB (typically 100ms - 200ms), but is slightly less expressive.
2. Select an ElevenLabs voice (e.g., `ElevenLabs - Rachel`) for your agent to start.

---

### Step 3: Configure Speech Rate & Pitch
*Adjusting parameters can fine-tune delivery to make the agent sound less sluggish or more professional.*
1. Go to the **Agents** tab on the left navigation.
2. Click on your receptionist agent profile `Trainee_Sarah_Receptionist` to open its settings.
3. Locate the **Voice Settings** section.
4. Modify the following parameters:
   *   **Speech Rate (Speed):** Increase the multiplier slightly to `1.05` (a 5% increase). This makes the agent respond slightly faster, reducing dead-air feeling.
   *   **Pitch:** Keep at the baseline `1.0` or adjust slightly to check the tone differences.
5. Click **Save** to update the settings.

---

### Step 4: Configure Pronunciation Dictionary & Phonetic Rules
*Unusual words, industry jargon, and acronyms can cause TTS engines to mispronounce or read out letter-by-letter.*
1. Navigate to the **Pronunciation Dictionaries** tab (typically under settings or voice configuration).
2. Click **Create Pronunciation Dictionary** or **Add Rule**.
3. Name your dictionary `Trainee_Pronunciation_Dictionary`.
4. Add the following translation entries:
   *   **Original Word:** `SaaS`
   *   **Phonetic Spelling / Sounds Like:** `sass`
   *   *(This prevents the agent from reading it out letter-by-letter as "S-A-A-S")*
   *   **Original Word:** `Retell`
   *   **Phonetic Spelling / Sounds Like:** `ree-tell`
   *   *(This ensures correct phonetic syllable emphasis)*
5. Click **Save**.
6. Go back to your `Trainee_Sarah_Receptionist` agent settings, find the **Pronunciation Dictionary** configuration, select `Trainee_Pronunciation_Dictionary`, and save.

---

### Step 5: Live Testing in Playground
1. In the agent configuration panel, click on the **Playground** tab or the **Test Call** button.
2. Click **Start Call** and grant microphone permissions if prompted.
3. Converse with the agent and explicitly test the voice parameters and pronunciation:
   *   *Listen to check if the 1.05x speech speed feels natural.*
   *   *Say:* `"Do you offer a SaaS solution for Retell?"`
   *   *Listen closely to how the agent pronounces "SaaS" and "Retell".*
4. Click the red **End Call** button to disconnect.

---

### Step 6: Audit Latency & TTFB in Call Logs
1. Navigate to the **Call Logs** tab on the left menu.
2. Click on the log corresponding to the call you just completed.
3. Look at the latency diagnostics panel and locate the **TTS Latency / TTFB (Time-To-First-Byte)**.
4. Note the latency value (for ElevenLabs, it will likely be between 500ms and 800ms).
5. Go back to **Agents**, edit `Trainee_Sarah_Receptionist`, change the voice to a speed-optimized voice (e.g., `Deepgram - Aura-Athena`), and click **Save**.
6. Start a new playground call, speak one sentence, and hang up.
7. Return to **Call Logs**, open the latest log, and compare the TTS Latency (TTFB) against the previous call log. You will observe that Deepgram's TTFB is significantly lower (typically 100ms - 200ms).
