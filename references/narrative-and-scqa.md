# Narrative Architecture, Subject Inventory & Delivery Modes

Use this guide during **Phase 0** before choosing colors, fonts, or 3D shaders. Awards and executive rooms reject beautiful decks with vague arguments.

## 1. Subject Inventory (Fictional Lore OR Non-Fiction World)

When the deck has fictional lore, mine its architecture, energy, and artifacts. When the deck is non-fiction (B2B SaaS, hardware, finance, research), **never invent sci-fi fluff**—inventory 6–10 concrete realities unique to *this* subject:

- **Physical artifacts & tools:** circuit traces, kiln bricks, shipping manifests, oscilloscope readouts, glass vials, architectural blueprints.
- **Name & place:** street, city light, climate, native materials, signage typography.
- **Operating constraint:** why it exists (e.g., sub-10ms latency, 14-day curing cycle, zero-trust airgap).
- **Competitor Test:** Substitute the closest competitor into your visual premise. If the premise still works unchanged, discard it and pick a tighter artifact from the inventory.

## 2. Minto Pyramid + SCQA Hook & 5-Second Cold Open

Structure the opening and thesis top-down:

0. **The 5-Second Cold Open (Pattern Interrupt):** Never open Slide 1 with *"Company Logo + Title + Date."* Open with a sharp physical tension frame, a single high-contrast numeric discrepancy, or the Hero Anchor mid-motion—then reveal the deck title cleanly on Slide 2.
1. **Situation:** Ground the room in one undeniable, shared reality (Slide 1–2).
2. **Complication:** Name the shift, bottleneck, or failure breaking that status quo.
3. **Question:** Surface the high-stakes question the audience now expects answered.
4. **Answer (Core Thesis):** State your decisive answer early—then prove it with grouped pillars.

### Assertion Headlines ("One Claim Per Slide")
- Replace topic labels (`"Market"`, `"Technology"`, `"Roadmap"`) with concise claims (`"Edge routing cuts inference spend by 62%"`).
- A viewer skimming only slide headlines should understand the entire argument from Slide 1 to the end.

## 3. Duarte Sparkline Oscillation

Never run a flat emotional line or 10 straight slides of "hype":
- Alternate **What Is** (cost of inaction, friction, messy reality) with **What Could Be** (clarity, breakthrough, proof).
- Place **Quiet Breathing Reset** slides immediately after high-intensity **Showstopper** moments so the next reveal lands hard.

## 4. Delivery Mode Calibration

Adapt density, typography floors, and interactivity to how the deck is consumed:

| Delivery Mode | Text Density | Type Floor | Interactivity |
| :--- | :--- | :--- | :--- |
| **Live Stage Keynote** | 5–15 words/slide; story lives in voice | Display `60–120pt+`, Body `28pt+` | Linear click-cued morphs + spoken bridges |
| **Lit Boardroom Projector** | Scannable claim + 1 chart/visual | Body `20–24pt+`, Meta `12–14pt+` | Light or high-contrast dark mode (no mid-gray) |
| **Async Self-Serve Read-Ahead** | Self-contained 1–2 line callouts + annotations | Body `15–18pt`, Meta `11–12pt` | Appendix links, clear inline chart takeaways |
| **Award Jury Web Submission** | Crisp editorial copy + process/craft proof | Responsive `clamp()`, `16px+` body | Non-linear chapter rail, hover/3D inspection, audio toggle |

## 5. Speaker Bridge Cues, Dead-Air Pauses & Q&A Appendix

- **Spoken Bridge:** Write the exact 1-sentence cue the presenter speaks *just before* advancing (`"...which raises the real constraint—where does that latency actually hide?"` → click morphs into the exploded architecture cutaway).
- **Intentional Dead-Air Silence Beats:** Script explicit `[PAUSE 1.5–2.0s — let room absorb frame]` markers right after Showstopper reveals and Quiet Breathing Reset slides so visuals land before the voice resumes.
- **Appendix Reserve:** Keep deep technical tables, legal/compliance notes, and financial sensitivities in labeled Appendix slides (`A1, A2...`) outside the main arc so the core narrative stays sharp.

## 6. Grounded Copy & Data Hygiene

- Prefer concrete verbs, specific numbers, and human editorial cadence.
- Replace AI clichés (*"game-changing," "seamless," "unlock," "next-gen," "delve," "elevate," "testament," "cutting-edge"*) with measurable mechanics (`"sub-12ms handoff," "single-pass compile," "zero manual reconciliation"`).
- Never invent customer logos, benchmarks, or revenue figures. Emit `[PLACEHOLDER: supply Q3 churn %]` whenever real data is missing.
