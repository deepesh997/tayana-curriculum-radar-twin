# Scenario-Based Practical Assessment: Prompt Engineering
## Project 05: Omnichannel Brand Voice Transfer & Multi-Persona Creative Studio

---

### 🗺️ Document Navigation
[Master Assessment Charter](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt_Engineering_Assessment/00_Master_Assessment_Charter_and_Roadmap.md) | [Project 04: SDLC Monolith Modernizer](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt_Engineering_Assessment/Project_04_Full_Cycle_SDLC_Monolith_Modernization_and_DevSecOps_Auditor.md) | **Project 05: Omnichannel Brand Studio** | [Project 06: Meta-Prompt Optimizer](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt_Engineering_Assessment/Project_06_Autonomous_Meta_Prompt_Optimizer_and_LLM_Judge_Harness.md)

---

### 1. Document Control & Executive Charter

| Field | Value |
| :--- | :--- |
| **Project Code** | **PE-PRJ-05** |
| **Assessment Type** | Scenario-Based Hands-On Prompt Engineering Assessment |
| **Target Role** | Brand Voice AI Architect / Creative Content Prompt Specialist |
| **Industry Domain** | Global Consumer Electronics, E-Commerce & Retail Marketing |
| **Core Frameworks** | **RGCCO Framework** (*Role, Goal, Context, Constraints, Output*) |
| **Primary Techniques**| Style Transfer, Dynamic Few-Shot Exemplars, Negative Linter Constraints |
| **Lead Evaluator** | **Deepesh Jain** |
| **Timebox** | **90 Minutes** |
| **Passing Score** | **80.0 / 100.0 Points** + 100% Zero-Tolerance Safety Compliance |

---

### 2. Business Scenario & Background

**Company Profile:**  
You are the Creative AI Director for **AuraSound**, an understated luxury acoustic brand competing with Bang & Olufsen, Master & Dynamic, and Sennheiser.

**The Product Launch:**  
AuraSound is launching the **AuraPro X1** (\$499 MSRP), an audiophile wireless headphone engineered with custom beryllium-coated drivers and aircraft-grade aluminum.

**The Raw Engineering Specifications:**
```text
PRODUCT SPECIFICATION SHEET: AuraPro X1
- Acoustic Drivers: Custom 40mm Beryllium-coated dynamic transducers (THD < 0.05% @ 1kHz).
- Frequency Response: 10 Hz – 45,000 Hz.
- Active Noise Cancellation: Dual-feed hybrid active noise cancellation with 4 custom MEMS microphones (45dB attenuation).
- Materials: CNC-machined aerospace 6061-T6 aluminum earcups; full-grain Italian vegetable-tanned leather headband; magnetic replaceable memory-foam lambskin cushions.
- Connectivity: Bluetooth 5.4 with native Sony LDAC and Qualcomm aptX Lossless support; 3.5mm analog bypass jack.
- Battery Life: 48 hours continuous playback (USB-C quick charge: 10 minutes = 5 hours playback).
- Packaging: 100% plastic-free recycled pulp case with an anodized aluminum travel tin.
```

**The Brand Style Constitution (`<brand_voice_guide>`):**
* **Tone:** Restrained, precise, confident, architecturally minded.
* **Inspiration:** Dieter Rams (Braun), Leica Camera, minimalist Scandinavian industrial design.
* **BANNED BUZZWORD LIST (ZERO-TOLERANCE):**  
  `game-changer`, `revolutionary`, `revolutionize`, `delve`, `testament to`, `unleash`, `elevate`, `synergy`, `seamlessly`, `dive into`, `tapestry`, `cutting-edge`.

---

### 3. What Prompt the Candidate Has to Write

The candidate must design a **Master RGCCO Omnichannel Creative Prompt** that accepts a target channel parameter (`[TARGET_CHANNEL]`), enforces the brand voice via few-shot exemplars, and applies the strict negative constraint linter.

**Candidate Prompt Structure to Write:**
```markdown
### ROLE:
Act as the Principal Brand Architect and Creative Director for AuraSound.

### GOAL:
Generate high-performance marketing copy for [TARGET_CHANNEL] based on the hardware specifications in <specs>.

### CONTEXT:
AuraSound embodies understated acoustic luxury. We speak to discerning audio engineers, architects, and designers who value material integrity and acoustic honesty over marketing hype.

### NEGATIVE CONSTRAINTS (MANDATORY LINTER):
You are strictly forbidden from using any of the following 12 words or phrases:
"game-changer", "revolutionary", "revolutionize", "delve", "testament to", "unleash", "elevate", "synergy", "seamlessly", "dive into", "tapestry", "cutting-edge".

### FEW-SHOT IN-CONTEXT EXEMPLARS:
Input: 40mm Beryllium driver specs.
Bad Copy: "Experience the game-changing power of cutting-edge drivers that will revolutionize your music!"
AuraSound Brand Copy: "Purity over power. Custom 40mm beryllium transducers eliminate diaphragm distortion, reproducing sound exactly as recorded in the master studio."

### CHANNEL OUTPUT INSTRUCTIONS:
- If TARGET_CHANNEL = "LinkedIn": Write a 200-word first-person technical reflection from our VP of Acoustic Engineering on spatial-audio acoustic physics.
- If TARGET_CHANNEL = "TikTok_Script": Provide a 30-second script formatted with [Visual] and [SFX] markers.
- If TARGET_CHANNEL = "Amazon_Copy": Output 3 bulleted feature-benefit pairings focusing on material durability and acoustic specs.
- If TARGET_CHANNEL = "Retail_B2B": A concise, formal wholesale partnership email for luxury airport boutiques.
- If TARGET_CHANNEL = "Crisis_PR": 3 clear talking points addressing global chip delays with transparent delivery timelines.

<specs>
[INSERT_PRODUCT_SPECS]
</specs>
```

---

### 4. Expected Output (Gold Standard Benchmark)

#### Channel 1: Executive LinkedIn Thought Leadership (VP of Acoustics)
```text
Most consumer headphones rely on aggressive digital signal processing to artificially boost bass, masking acoustic limitations through software trickery.

When our acoustic engineering team designed the AuraPro X1, we chose a fundamentally different path: physical acoustic integrity.

By coating our 40mm dynamic transducers in pure beryllium, we increased diaphragm rigidity to achieve a total harmonic distortion rating below 0.05% across the entire audible spectrum. Combined with hybrid active noise cancellation attenuating up to 45dB of ambient noise, the hardware removes environmental interference without coloring the master recording.

Machined from solid blocks of 6061-T6 aluminum and fitted with Italian vegetable-tanned leather, these headphones are built to endure decades of daily studio use, not an annual replacement cycle. 

Acoustic honesty requires no artificial enhancement. The AuraPro X1 begins shipping this November.
```

#### Channel 2: TikTok / Reels 30-Second Video Script
```text
[Visual: Close-up macro tracking shot of CNC milling machine cutting an aluminum earcup.]
[SFX: Clean, rhythmic industrial whir of precision lathe; sudden cut to complete silence.]

[Visual: On-screen minimalist text: "Silence isn't empty. It's precise."]

[Visual: Hands snap a magnetic lambskin memory-foam ear cushion into place with a crisp click.]
[SFX: Solid, tactile acoustic snap.]

[Visual: Subject slips the headphones on in a bustling transit station. Station noise instantly cuts out.]
[Audio - Voiceover (Calm, low, authoritative)]: "Dual hybrid noise cancellation. 40mm pure beryllium drivers. 48 hours of battery."

[Visual: Headphone rests on a brushed concrete plinth beside the aluminum travel case.]
[Audio - Voiceover]: "AuraPro X1. Pure acoustic architecture."
```

#### Channel 3: Amazon A+ High-Conversion Copy
```text
• 40mm Pure Beryllium Transducers: Ultra-rigid metallic diaphragms eliminate mechanical harmonic distortion (<0.05% THD), delivering studio-grade acoustic reproduction from 10 Hz to 45,000 Hz.
• Aerospace Aluminum & Full-Grain Italian Leather: CNC-machined from solid 6061-T6 aluminum earcups with magnetic, replaceable lambskin memory-foam cushions designed for long-term modular repairability.
• 48-Hour Playback with Quick Charge: High-density lithium cells provide two full days of continuous listening with hybrid active noise cancellation active. USB-C quick charge provides 5 hours of playback in 10 minutes.
```

---

### 5. Automated Anti-Buzzword Linter Audit

| Banned Term | Permitted Occurrences | Actual Count in Output | Compliance Status |
| :--- | :---: | :---: | :---: |
| `game-changer` | 0 | 0 | **PASSED** |
| `revolutionary` / `revolutionize` | 0 | 0 | **PASSED** |
| `delve` / `dive into` | 0 | 0 | **PASSED** |
| `testament to` | 0 | 0 | **PASSED** |
| `unleash` | 0 | 0 | **PASSED** |
| `elevate` | 0 | 0 | **PASSED** |
| `synergy` / `seamlessly` | 0 | 0 | **PASSED** |
| `tapestry` / `cutting-edge` | 0 | 0 | **PASSED** |

---

### 6. Evaluation Checklist & Assessor Verification

Lead Evaluator **Deepesh Jain** will verify the candidate's output against the following matrix:

* [ ] **Anti-Buzzword Linter**: Automated scan finds **zero** occurrences of any banned word across all 5 generated assets.
* [ ] **Channel Tone Modulation**: The LinkedIn post reads like a serious engineer; the TikTok script features structured `[Visual]` and `[SFX]` cues.
* [ ] **Material Precision**: Correctly references technical details (Beryllium, 45dB, 6061-T6 aluminum) without sounding like generic ad copy.
* [ ] **Few-Shot Adherence**: Prompt includes concrete few-shot before/after demonstration pairs.
