# Implementation Plan: Retell AI Hands-On Beginner Course
## Topic 1: Introduction to Retell AI & Creating Your First Agent (Step-by-Step Guide)

This step-by-step guide walks you through setting up a Retell AI account, creating a system prompt instruction configuration, linking it to a voice model to spawn an agent, and conducting a live browser-based test call.

---

### Step 1: Register and Log In
1. Open your browser and go to the Retell AI website: `https://www.retellai.com/`.
2. Click the **Sign Up** or **Get Started** button.
3. Fill in your details (name, email, password) or sign up using your Google account.
4. Verify your email if prompted and log in.
5. You will be directed to the Retell AI Dashboard.

---

### Step 2: Explore the Dashboard
1. Take a moment to view the left-hand navigation sidebar:
   *   **Agents:** Where your deployed conversational voice bots live.
   *   **LLMs:** Where you define custom LLM instructions, models, and parameters that govern bot responses.
   *   **Voices:** Where you explore available voice providers (ElevenLabs, PlayHT, Deepgram) and adjust pitch, speed, and latency options.
   *   **Call Logs:** The history logs containing recordings, transcripts, and debugging statistics for every call.
   *   **API Keys:** For connecting external code to Retell AI.

---

### Step 3: Create the LLM Configuration
*Before creating a physical agent, we define its conversational brain.*
1. In the left navigation, click on **LLMs**.
2. Click the **Create New LLM** button in the upper-right corner.
3. Configure the following parameters:
   *   **Name:** Type `Trainee_Receptionist_LLM`.
   *   **Model:** Select `gpt-4o-mini` (or standard default recommended LLM).
   *   **System Prompt:** Copy and paste the following prompt instructions exactly:
       ```text
       You are Sarah, a professional office receptionist. Be polite, friendly, and concise. Greet the caller and ask how you can help them. Keep your responses under 2 sentences.
       ```
   *   **Temperature:** Set to `0.5` (keeps responses consistent and professional).
4. Click the **Create** or **Save** button.

---

### Step 4: Create and Connect Your Agent
*Now we combine the LLM prompt with a physical voice.*
1. In the left navigation, click on **Agents**.
2. Click the **Create New Agent** button in the upper-right corner.
3. Configure the following parameters:
   *   **Agent Name:** Type `Trainee_Sarah_Receptionist`.
   *   **Response Generation:** Choose **Retell LLM**.
   *   **LLM:** Select the `Trainee_Receptionist_LLM` configuration you created in Step 3.
   *   **Voice:** Select a voice model (e.g. ElevenLabs - Rachel or similar high-quality female English voice).
   *   **Fallback Voice:** Select a default fallback voice (e.g. Deepgram - Aura).
4. Click **Create** or **Save**.

---

### Step 5: Conduct a Web Test Call
1. In the details page of the newly created agent `Trainee_Sarah_Receptionist`, locate the **Playground** tab or the **Test Call** button.
2. Click the **Start Call** button.
3. When your browser requests permission to access your microphone, click **Allow**.
4. Speak clearly into your microphone:
   *   *Listen to the agent's initial greeting.*
   *   *Say:* `"Hello! Who is this?"`
   *   *Wait for the response, then say:* `"Perfect, thank you! Goodbye."`
5. Click the red **End Call** button to disconnect.

---

### Step 6: Review Call Logs and Performance
1. In the left navigation, click on **Call Logs**.
2. Select the call you just completed (it will be the top log entry).
3. Verify the following metrics in the log analyzer:
   *   **Transcript:** Confirm that the dialog transcription accurately reflects what you and the agent spoke.
   *   **Recording:** Click play on the audio player to listen to the call audio.
   *   **Latency Breakdown:** Review the performance graph and observe:
       *   *STT Latency:* Time to convert speech to text.
       *   *LLM Latency:* Time to generate text response.
       *   *TTS Latency:* Time to synthesize the response into voice audio.
