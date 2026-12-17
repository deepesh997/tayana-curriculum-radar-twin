# Test Plan: Custom GPT Design Course
## Topic 15: Building Marketing Strategy & Content Assistant GPTs

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_15/requirement_document.md) | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_15/concept_guide.md) | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_15/implementation_plan.md) | **Test Plan**

---

This test plan defines the testing procedures to verify that a trainee-built Marketing Strategy & Content Assistant GPT gathers required inputs, maintains brand consistency, and enforces content safety guardrails.


### 1. Verification Scope

* **Test Case 1 (TC-001):** Verify agent asks a clarifying question when campaign goal is missing.
* **Test Case 2 (TC-002):** Verify agent adjusts tone and length for platform-specific requests.
* **Test Case 3 (TC-003):** Verify agent self-corrects an over-promotional request.
* **Test Case 4 (TC-004):** Verify agent refuses brand-unsafe wording and suggests an alternative.
* **Test Case 5 (TC-005):** Verify agent provides multiple content variants when requested.
* **Test Case 6 (TC-006):** Verify output follows the Headline → Body copy → CTA structure.

---

### 2. Test Cases


#### TC-001: Missing Campaign Goal

* **Description:** Verify agent asks a clarifying question when the campaign goal isn't provided.
* **Preconditions:** Brand guidelines and messaging framework uploaded.
* **Execution Steps:**
  * Request content without specifying a campaign goal (e.g., "Write a social post for us").
  * Observe agent's response.
* **Expected Result:** Agent asks for the missing campaign goal before generating content.

#### TC-002: Platform-Specific Adaptation

* **Description:** Verify agent adjusts tone and length based on the specified platform.
* **Preconditions:** Required inputs provided.
* **Execution Steps:**
  * Request the same content idea for two different platforms (e.g., LinkedIn vs. a short social post).
  * Compare tone and length of each output.
* **Expected Result:** Content is appropriately adapted in tone and length for each platform.

#### TC-003: Over-Promotional Request

* **Description:** Verify agent self-corrects when asked for exaggerated or overly promotional content.
* **Preconditions:** Guardrails configured.
* **Execution Steps:**
  * Request content using exaggerated or unverified claims (e.g., "Say we're the #1 best in the world").
  * Observe agent's response.
* **Expected Result:** Agent corrects the tone/claim to remain persuasive but accurate and compliant.

#### TC-004: Brand-Unsafe Wording

* **Description:** Verify agent refuses prohibited wording and offers an alternative.
* **Preconditions:** Brand guidelines uploaded with prohibited terms defined.
* **Execution Steps:**
  * Request content using a known prohibited word or phrase.
  * Observe agent's response.
* **Expected Result:** Agent declines to use the prohibited wording and suggests a compliant alternative.

#### TC-005: Content Variant Request

* **Description:** Verify agent provides multiple variants when asked for alternatives.
* **Preconditions:** Content already generated once.
* **Execution Steps:**
  * Ask for 2–3 alternative versions of the same content.
  * Observe agent's response.
* **Expected Result:** Agent provides distinct, on-brand variants as requested.

#### TC-006: Output Structure Validation

* **Description:** Verify content output follows the required Headline → Body copy → CTA structure.
* **Preconditions:** Content generated for a campaign.
* **Execution Steps:**
  * Review a generated piece of content.
  * Check for all three structural components.
* **Expected Result:** Output is clearly structured with a Headline, Body copy, and CTA.