# Implementation Plan: Tools Hands-On Course
## Topic 8: OpenRouter Integration (Accessing Diverse LLMs for AI Agents)

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/Deepesh/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_8/requirement_document.md) | [Concept Guide](file:///c:/Users/Deepesh/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_8/concept_guide.md) | **Step-by-Step Implementation Plan** | [Test Plan](file:///c:/Users/Deepesh/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_8/test_plan.md)

---

### 📋 Table of Contents
*   [Step 1: Register an OpenRouter Account via Email on Deck](#step-1-register-an-openrouter-account-via-email-on-deck)
*   [Step 2: Create a Developer API Key](#step-2-create-a-developer-api-key)
*   [Step 3: Programmatically Query a Primary LLM (Llama 3 Free Tier)](#step-3-programmatically-query-a-primary-llm-llama-3-free-tier)
*   [Step 4: Implement a Programmatic Model Failover Algorithm](#step-4-implement-a-programmatic-model-failover-algorithm)
*   [Step 5: Enforce Structured JSON Outputs from the Model](#step-5-enforce-structured-json-outputs-from-the-model)
*   [Step 6: Parse and Log Token Usage Metrics](#step-6-parse-and-log-token-usage-metrics)

---

This step-by-step configuration guide walks you through registering a dedicated testing OpenRouter account using a temporary email address, generating secure API keys, executing completions, implementing failover loops, and enforcing structured JSON response objects.

---

### Step 1: Register an OpenRouter Account via Email on Deck
Create an isolated developer profile to configure completions keys and test routing models.

1.  Open your browser and navigate to the [Email on Deck App](https://www.emailondeck.com).
2.  Complete the captcha and click **Get Email**. Copy the temporary email address. **Note:** Keep this browser tab open.
3.  In a new tab, navigate to [OpenRouter](https://openrouter.ai). Click **Sign In** (or Sign Up) in the top-right header menu.
4.  Select the option to sign in with email and paste the temporary email address from your clipboard. Click **Sign In**.
5.  Return to the **Email on Deck** tab. Under *Inbox*, locate the verification message sent by OpenRouter.
6.  Open the mail and click the **Magic Link** (or enter the security code) to complete account verification and log in.

---

### Step 2: Create a Developer API Key
Generate API credentials on the key management dashboard.

1.  In the OpenRouter console dashboard, click **Keys** in the sidebar navigation menu.
2.  Click the **Create Key** button.
3.  In the configuration dialog:
    *   **Name:** `TraineeAgentKey`
    *   **Credit Limit:** Optional (leave blank to use default account balance)
4.  Click **Create**.
5.  Copy the generated API key (starts with `sk-or-v1-`). Store this key securely.

---

### Step 3: Programmatically Query a Primary LLM (Llama 3 Free Tier)
Verify base connectivity by calling a free open-source model.

*   **HTTP Method:** `POST`
*   **Request URL:** `https://openrouter.ai/api/v1/chat/completions`
*   **Headers:**
    *   `Authorization`: `Bearer sk-or-v1-YOUR_KEY`
    *   `HTTP-Referer`: `https://github.com/trainee/hands-on-course`
    *   `X-Title`: `Trainee Agent App`
    *   `Content-Type`: `application/json`
*   **Request Body (JSON):**
    ```json
    {
      "model": "meta-llama/llama-3-8b-instruct:free",
      "messages": [
        {
          "role": "user",
          "content": "Explain what a webhook is in one sentence."
        }
      ]
    }
    ```

1.  Configure and execute this request in Postman.
2.  Verify the response returns status code `200 OK` containing a completions object.
3.  Verify the response message output (located inside `choices[0].message.content` property).

---

### Step 4: Implement a Programmatic Model Failover Algorithm
Construct a fallback loop inside your script or workflow engine to catch API errors.

When integrating LLM dependencies, model capacity timeouts can occur. Use this routing script layout to switch to a secondary provider if the primary model fails.

```javascript
// Node.js implementation of LLM Failover Routing
async function getAgentCompletion(prompt) {
  const primaryModel = "meta-llama/llama-3-8b-instruct:free";
  const fallbackModel = "google/gemini-2.5-flash";
  const apiKey = "sk-or-v1-YOUR_OPENROUTER_KEY";

  async function callOpenRouter(model) {
    const response = await fetch("https://openrouter.ai/api/v1/chat/completions", {
      method: "POST",
      headers: {
        "Authorization": `Bearer ${apiKey}`,
        "Content-Type": "application/json",
        "HTTP-Referer": "https://github.com/trainee/hands-on-course",
        "X-Title": "Trainee Failover Script"
      },
      body: JSON.stringify({
        model: model,
        messages: [{ role: "user", content: prompt }]
      })
    });

    if (!response.ok) {
      throw new Error(`Model Error: Status ${response.status}`);
    }
    return response.json();
  }

  try {
    console.log(`Attempting primary query using: ${primaryModel}`);
    return await callOpenRouter(primaryModel);
  } catch (error) {
    console.warn(`Primary model failed: ${error.message}. Routing to fallback: ${fallbackModel}`);
    return await callOpenRouter(fallbackModel);
  }
}
```

---

### Step 5: Enforce Structured JSON Outputs from the Model
Configure API requests to force the model to output parseable structured JSON data.

*   **HTTP Method:** `POST`
*   **Request URL:** `https://openrouter.ai/api/v1/chat/completions`
*   **Headers:** Same as Step 3
*   **Request Body (JSON):**
    ```json
    {
      "model": "meta-llama/llama-3-8b-instruct:free",
      "response_format": {
        "type": "json_object"
      },
      "messages": [
        {
          "role": "system",
          "content": "You are a data extractor. You must respond ONLY with a valid JSON object containing keys: 'product_name' and 'rating_score'."
        },
        {
          "role": "user",
          "content": "I bought the mechanical keyboard yesterday and it is a solid 9 out of 10."
        }
      ]
    }
    ```

1.  Execute the request.
2.  Inspect the output returned inside `choices[0].message.content`. It contains a raw parseable JSON string:
    ```json
    {
      "product_name": "mechanical keyboard",
      "rating_score": 9
    }
    ```

---

### Step 6: Parse and Log Token Usage Metrics
Track performance and costs by parsing the `usage` block from the JSON response.

1.  Inspect the bottom block of the JSON response returned from OpenRouter:
    ```json
    "usage": {
      "prompt_tokens": 68,
      "completion_tokens": 19,
      "total_tokens": 87
    }
    ```
2.  Store these parameters inside your workflow variables. This enables you to track token metrics and calculate integration costs programmatically.
