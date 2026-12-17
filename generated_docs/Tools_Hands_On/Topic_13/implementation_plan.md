# Step-by-Step Implementation Plan: Tools Hands-On Course
## Topic 13: ChatGPT Integration (AI Content Assistant)

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_13/requirement_document.md) | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_13/concept_guide.md) | **Step-by-Step Implementation Plan** | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_13/test_plan.md)

---

### 📋 Table of Contents
*   [Step 1: Register an OpenAI Developer Account](#step-1-register-an-openai-developer-account)
*   [Step 2: Generate an API Key](#step-2-generate-an-api-key)
*   [Step 3: Verify API Health (GET)](#step-3-verify-api-health-get)
*   [Step 4: Draft System Prompt Rules](#step-4-draft-system-prompt-rules)
*   [Step 5: Run Chat Completion Request (POST)](#step-5-run-chat-completion-request-post)
*   [Step 6: Configure Structured JSON Output](#step-6-configure-structured-json-output)
*   [Step 7: Build a Translation & Summarization Pipeline](#step-7-build-a-translation--summarization-pipeline)
*   [Step 8: Construct the n8n Auto-Draft Workflow](#step-8-construct-the-n8n-auto-draft-workflow)
*   [Step 9: End-to-End Run Verification](#step-9-end-to-end-run-verification)

---

This step-by-step guide walks you through setting up an OpenAI developer account, extracting keys, configuring prompts, and launching a structured content assistant.

---

### Step 1: Register an OpenAI Developer Account
Create your developer profile:

1.  Open your web browser and navigate to [OpenAI Platform](https://platform.openai.com/).
2.  Sign up using Google/GitHub or email.
3.  Complete the registration steps and log in to the platform console.

---

### Step 2: Generate an API Key
Locate your authentication credentials:

1.  In the left sidebar menu, click on the **API Keys** tab.
2.  Click **Create new secret key**.
3.  Name it: `Content-Assistant-Key`.
4.  Copy the generated key (e.g. `sk-proj-abcd...`). Save it securely.

---

### Step 3: Verify API Health (GET)
Use Postman or cURL to confirm your token works:

*   **HTTP Method:** `GET`
*   **Request URL:** `https://api.openai.com/v1/models`
*   **Headers:**
    *   `Authorization`: `Bearer <YOUR_OPENAI_API_KEY>`
*   **Expected Response (200 OK):**
    ```json
    {
      "object": "list",
      "data": [
        { "id": "gpt-4o-mini", "object": "model" }
      ]
    }
    ```

---

### Step 4: Draft System Prompt Rules
Design the assistant's instructions. Copy this template to use in Step 5:

```
You are Ava, a copywriter at APEX Corp.
Your goal is to write blog content based on user prompts.
Follow these rules:
1. Output in clean Markdown format with a title, introduction, and bullet points.
2. Keep the content under 150 words.
3. Maintain a professional tone.
```

---

### Step 5: Run Chat Completion Request (POST)
Trigger a text generation run using Postman or cURL:

*   **HTTP Method:** `POST`
*   **Request URL:** `https://api.openai.com/v1/chat/completions`
*   **Headers:**
    *   `Authorization`: `Bearer <YOUR_OPENAI_API_KEY>`
    *   `Content-Type`: `application/json`
*   **Body (JSON Raw):**
    ```json
    {
      "model": "gpt-4o-mini",
      "messages": [
        {
          "role": "system",
          "content": "You are Ava, a copywriter at APEX Corp. Keep responses under 150 words."
        },
        {
          "role": "user",
          "content": "Draft a short pitch for a SaaS CRM tool."
        }
      ],
      "temperature": 0.7
    }
    ```
*   **Expected Response (200 OK):**
    Returns a completion payload containing the generated text inside `choices[0].message.content`.

---

### Step 6: Configure Structured JSON Output
Enforce a JSON structure for database integration:

*   **HTTP Method:** `POST`
*   **Request URL:** `https://api.openai.com/v1/chat/completions`
*   **Headers:**
    *   `Authorization`: `Bearer <YOUR_OPENAI_API_KEY>`
    *   `Content-Type`: `application/json`
*   **Body (JSON Raw):**
    ```json
    {
      "model": "gpt-4o-mini",
      "messages": [
        {
          "role": "system",
          "content": "You are a summarization assistant. Summarize input text. Return a JSON object with keys: 'summary' (string) and 'keyPoints' (array of strings)."
        },
        {
          "role": "user",
          "content": "The meeting went well. We decided to launch on Friday and assigned John to oversee the deployment checklist."
        }
      ],
      "temperature": 0.1,
      "response_format": { "type": "json_object" }
    }
    ```
*   **Expected Response (200 OK):**
    The `content` field returns a valid JSON string matching the specified schema.

---

### Step 7: Build a Translation & Summarization Pipeline
Set up n8n to connect incoming content requests with OpenAI:

1.  Add a **Webhook Node** listening for POST requests. The payload should include the input text to summarize.
2.  Add an **HTTP Request Node** to send the text to OpenAI:
    *   **Method:** `POST`
    *   **URL:** `https://api.openai.com/v1/chat/completions`
    *   **Body:** Paste the JSON payload from Step 6.
    *   **Headers:** `Authorization: Bearer <YOUR_OPENAI_API_KEY>`.
3.  Add a **Code Node** to parse the output:
    *   Code:
        ```javascript
        const rawJson = JSON.parse($input.first().json.choices[0].message.content);
        return [{ json: rawJson }];
        ```
4.  Connect the output to a **Slack Node** to share the summary with the team:
    `"Meeting Summary: {{ $json.summary }} Key Points: {{ $json.keyPoints.join(', ') }}"`
5.  Activate the n8n workflow.

---

### Step 8: End-to-End Run Verification
1.  Send a POST request to your n8n webhook containing target text:
    `{"text": "John completed the code. Launch is delayed to Monday."}`
2.  Check the Slack channel: verify that the formatted summary is posted.
3.  Review n8n execution history to confirm that tokens are consumed and the JSON parses successfully.
