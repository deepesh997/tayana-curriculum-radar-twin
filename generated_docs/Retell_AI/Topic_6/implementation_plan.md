# Implementation Plan: Retell AI Hands-On Beginner Course
## Topic 6: Custom LLM Integration (OpenAI/Claude) (Step-by-Step Guide)

This step-by-step guide walks you through setting up a custom WebSocket server using Node.js, integrating it with the OpenAI API for real-time response generation, securing the handshake using URL authentication tokens, tunneling the connection with ngrok, configuring the agent in Retell AI, and testing the system end-to-end.

---

### Step 1: Set Up Your Project & Dependencies
1. Create a new directory for your project and initialize it:
   ```bash
   mkdir retell-custom-llm
   cd retell-custom-llm
   npm init -y
   ```
2. Install the required dependencies:
   ```bash
   npm install ws openai dotenv
   ```
3. Create a `.env` file in the root directory to store your credentials:
   ```env
   PORT=8080
   OPENAI_API_KEY=your_openai_api_key_here
   CUSTOM_AUTH_TOKEN=my_secure_handshake_token_123
   ```

---

### Step 2: Write the WebSocket Server Code
Create a file named `server.js` and paste the following code. This implementation handles WebSocket connections, validates the authentication token, parses incoming JSON messages, streams response tokens from OpenAI, and formats the output payloads for Retell AI.

```javascript
require('dotenv').config();
const WebSocket = require('ws');
const { OpenAI } = require('openai');
const url = require('url');

const openai = new OpenAI({
  apiKey: process.env.OPENAI_API_KEY,
});

const PORT = process.env.PORT || 8080;
const wss = new WebSocket.Server({ port: PORT });

console.log(`WebSocket server starting on port ${PORT}...`);

wss.on('connection', async (ws, req) => {
  // Parse query parameters to implement custom handshake authentication
  const requestUrl = url.parse(req.url, true);
  const authToken = requestUrl.query.auth_token;

  if (authToken !== process.env.CUSTOM_AUTH_TOKEN) {
    console.log(`[Auth Failed] Unauthorized connection attempt from ${req.socket.remoteAddress}`);
    ws.write('HTTP/1.1 401 Unauthorized\r\n\r\n');
    ws.terminate();
    return;
  }

  console.log(`[Connected] Secure WebSocket connection established with Retell`);

  // System prompt to direct your custom voice agent
  const systemPrompt = `You are Sarah, a professional office receptionist.
Keep your responses very brief, casual, and friendly. 
Answer in a maximum of 1-2 sentences. 
If the user says goodbye or wants to end the call, close the conversation politely.`;

  // Maintain local call history context
  let conversationHistory = [
    { role: "system", content: systemPrompt }
  ];

  ws.on('message', async (message) => {
    try {
      const data = JSON.parse(message);
      console.log(`[Received Event] interaction_type: ${data.interaction_type}`);

      // Retell sends update_only to provide transcription updates in real time
      if (data.interaction_type === 'update_only') {
        console.log(`[Transcript Update] Current:`, data.transcript);
        return;
      }

      // Retell sends response_required when the user finishes speaking and the agent must reply
      if (data.interaction_type === 'response_required') {
        const latestTranscript = data.transcript;
        
        // Construct standard chat query formatting from Retell transcript array
        conversationHistory = [
          { role: "system", content: systemPrompt },
          ...latestTranscript.map(t => ({
            role: t.role === 'agent' ? 'assistant' : 'user',
            content: t.content
          }))
        ];

        console.log(`[LLM Query] Requesting OpenAI Chat Completion...`);

        // Check if the user said goodbye to trigger programmatic call termination
        const userSpokeLast = latestTranscript[latestTranscript.length - 1];
        const userText = userSpokeLast ? userSpokeLast.content.toLowerCase() : "";
        const shouldEndCall = userText.includes("goodbye") || userText.includes("bye bye");

        // Request streaming output from OpenAI to reduce latency
        const stream = await openai.chat.completions.create({
          model: 'gpt-4o',
          messages: conversationHistory,
          stream: true,
        });

        // Stream tokens back to Retell
        for await (const chunk of stream) {
          const content = chunk.choices[0]?.delta?.content || '';
          if (content) {
            const responsePayload = {
              response_type: "response",
              content: content,
              end_call: false
            };
            ws.send(JSON.stringify(responsePayload));
          }
        }

        // If conversation is terminating, send final payload with end_call: true
        if (shouldEndCall) {
          const hangupPayload = {
            response_type: "response",
            content: "Thank you for calling. Have a wonderful day. Goodbye!",
            end_call: true
          };
          ws.send(JSON.stringify(hangupPayload));
          console.log(`[Call Control] Signaled end_call: true to Retell`);
        }
      }
    } catch (err) {
      console.error("[Error processing message]", err);
    }
  });

  ws.on('close', () => {
    console.log('[Disconnected] WebSocket connection closed by Retell');
  });
});
```

---

### Step 3: Run the Server and Set Up ngrok
1. Start your server locally:
   ```bash
   node server.js
   ```
2. In a separate terminal window, open a public HTTP tunnel using ngrok:
   ```bash
   ngrok http 8080
   ```
3. Copy the secure Forwarding address generated by ngrok (e.g., `https://a1b2-34-56-78-90.ngrok-free.app`).
4. Replace `https://` with `wss://` to formulate your public WebSocket address:
   `wss://a1b2-34-56-78-90.ngrok-free.app`

---

### Step 4: Configure the Custom LLM Agent in the Dashboard
1. Log into your Retell AI Dashboard at `https://dashboard.retellai.com/`.
2. In the left navigation sidebar, click on **Agents** and then **Create New Agent**.
3. Configure the agent settings:
   *   **Name:** `Trainee_Sarah_Custom_LLM`
   *   **LLM Type:** Select **Custom LLM**.
   *   **LLM WebSocket URL:** Input your secure WebSocket URL, appending the required route parameters and the authentication query token:
       `wss://a1b2-34-56-78-90.ngrok-free.app/llm-websocket?auth_token=my_secure_handshake_token_123`
   *   **Voice:** Select a synthesized voice (e.g., `ElevenLabs - Rachel`).
4. Click **Create Agent** to save.

---

### Step 5: Test the Integration
1. Inside the configuration panel for your new agent `Trainee_Sarah_Custom_LLM`, click **Test Call** or open the **Playground**.
2. Click **Start Call** and grant microphone access.
3. Speak to the agent: `"Hello, who is this?"`
4. Monitor your terminal output. You should see incoming logs:
   *   `[Connected] Secure WebSocket connection established with Retell`
   *   `[Received Event] interaction_type: response_required`
   *   `[LLM Query] Requesting OpenAI Chat Completion...`
5. The agent will reply: `"Hello! I'm Sarah, your receptionist. How can I help you today?"`
6. End the call by saying: `"Okay, goodbye."`
7. Observe the server console logging `[Call Control] Signaled end_call: true to Retell` and then `[Disconnected] WebSocket connection closed by Retell`.
