# Golden Reference Example (Non-Fiction Keynote Excerpt)

Use this excerpt as the calibration bar for creative-director voice, assertion headlines, WCAG contrast, and Z-space specificity.

---

## Project Assumptions & Scope
- **Topic / Persuasive Goal:** Launch of **Kestrel-1**, a sub-5W edge AI inference module replacing cloud GPU round-trips in industrial robotics.
- **Subject / Lore Source:** Machined anodized aluminum heat-sinks, sapphire optical lenses, PCB copper traces, cleanroom wafer metrology.
- **Delivery Mode & Venue:** Live Stage Keynote (`16:9`, `1920×1080`) + PDF leave-behind.
- **Target Build Tool:** PowerPoint (Morph + embedded `.glb` Hero Anchor).
- **Aesthetic Restraint & Tone:** Balanced Editorial | Monolithic & Reverent.

## Phase 0: Narrative Architecture (Excerpt)
1. **Subject Inventory:** (1) Bead-blasted dark anodized aluminum chassis, (2) Gold ENIG exposed PCB micro-traces, (3) Sapphire sensor bezel, (4) Thermal-camera heat gradients, (5) Cleanroom calibration reticle ticks. *Competitor Test:* Generic SaaS decks use glowing blue brains; these materials belong strictly to Kestrel-1's physical silicon module.
2. **SCQA:** *Situation:* Factory vision robots rely on cloud GPUs. *Complication:* 140ms round-trip jitter drops assembly line yield. *Question:* How do we run 7B-class vision models directly on the wrist actuator? *Answer:* Kestrel-1 executes 4-bit quantized inference in `4.8ms` at `4.2W`.
3. **Showstopper Designation:** **Slide 04** — Exploded Z-Space Wafer Cutaway + 2.5D panoramic lighting shift from cool cleanroom slate to warm copper-trace illumination.

## Phase 1: Design Bible (Excerpt)
- **Hero Anchor & Camera Path:** A single `38mm × 38mm` Kestrel-1 aluminum-and-sapphire module. Camera starts at a distant `35mm` three-quarter orbit (Slide 01), pushes straight into the optical bezel (Slide 02–03), and pulls vertical into an exploded PCB/die stack on Slide 04.
- **Shot-Variety Matrix (First 4 Slides):**

| Slide # | Assertion Headline | Narrative Beat | Shot Archetype | Intensity (1–5) | Hero Anchor & Camera Pos |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 01 | Edge robotics stalls while waiting on cloud GPUs | What Is | Monumental Hero | 3 | Assembled Kestrel-1, 35mm wide orbit |
| 02 | 140ms network jitter costs lines 18% throughput | What Is | Asymmetric Split / Data | 2 | Side profile edge-crop, 50mm right third |
| 03 | Silence the network hop by moving silicon to the wrist | What Could Be | Quiet Breathing Reset | 1 | Matte dark slate macro blur, 85mm |
| 04 | Kestrel-1 runs full vision inference in 4.8ms at 4.2W | What Could Be | Showstopper Set-Piece | 5 | Exploded 4-layer die stack, 65mm tilt |

- **Color System (60-30-10):**
  - Primary Background (60%): `#0B0D10` (anodized slate)
  - Elevated Surface (28%): `#151921` (machined graphite)
  - Primary Accent (7%): `#D97736` (burnished ENIG copper)
  - Secondary Accent (5%): `#7CA6B8` (cool optical sapphire)
  - Primary Ink: `#F2EFE9` (`16.95:1` vs `#0B0D10`)
  - Muted Metadata Ink: `#9BA3B0` (`7.65:1` vs `#0B0D10`)
- **Master Visual DNA Lock:**
  `Shot on 50mm anamorphic cinema prime, physically accurate PBR micro-wear on bead-blasted dark aluminum, warm tungsten copper rim light against cool cleanroom slate shadows, restrained saturation, fine 35mm film grain, clean shadow negative space.`

---

## Phase 2 Sample: Showstopper Slide

## Slide 04: Kestrel-1 runs full vision inference in 4.8ms at 4.2W
- **Shot Archetype:** Showstopper Set-Piece *(follows Quiet Breathing Reset on Slide 03)*
- **Showstopper:** `Yes — Exploded 4-layer die cutaway with warm copper lighting shift`
- **Narrative Beat & Pacing:** `What Could Be` | Intensity `5/5` | Target Duration `75s`
- **Story Function:** Proves the hardware architecture visually so the `4.8ms` / `4.2W` headline lands as physical inevitability, not marketing hype.

### 1. Spatial UI Layout, Composition & Z-Space Layering
- **Grid & Negative Space:** `42%` quiet shadow zone across the left column; exploded Kestrel-1 stack anchored on the right `58%`.
- **Lore UI & Micro-Artifacts:** Thin `1px` `#9BA3B0` (20% opacity) horizontal datum lines extending from each separated die layer to crisp right-aligned specs; top-left chapter stamp `04 / 10 // SILICON ARCHITECTURE`.
- **Z-Space & Contrast Shield:** `Background panoramic slate` → `Display numeral "4.8ms" tucked 12% behind top sapphire bezel` → `Foreground exploded aluminum/PCB cutout` → `Left-side radial #0B0D10 Contrast Shield (85% opacity)` securing `16.95:1` headline legibility.

### 2. 3D Scene, Lighting & Camera Direction
- **Camera Position & Lens:** `65mm` elevated three-quarter macro, subtle `12°` downward tilt looking across separated silicon layers.
- **Hero Anchor State:** Exploded vertically along Y-axis into 4 strata: sapphire window, heat-spreader fin array, copper ENIG interposer, and 4nm NPU die.
- **Lighting & Atmosphere:** Warm `#D97736` copper under-glow illuminating the gap between interposer and die; cool rim catching chamfered aluminum edges; faint cleanroom dust motes.

### 3. Motion Choreography, Transition & Sound Cue
- `0.00s` Slide 03 matte slate clears via `0.95s` PowerPoint Morph (`!!kestrel-anchor` separates vertically across Y-axis).
- `0.35s` Masked horizontal datum lines draw right-to-left (`0.45s`, `cubic-bezier(0.22, 1, 0.36, 1)`).
- `0.60s` Primary metrics (`4.8ms`, `4.2W`) resolve cleanly; subtle `Turntable` 4° oscillation idles during speaker walkthrough.
- `Exit -> Slide 05` Layers compress smoothly back into chassis while camera pans left for benchmark comparison. **Sound Cue:** Low sub-bass pneumatic unseal (`-18dB`) on separation.

### 4. Final On-Slide Copy, Data & Speaker Bridge
- **Display Headline:** Kestrel-1 runs full vision inference in 4.8ms at 4.2W
- **Supporting Copy / Callouts:**
  - `Sapphire Window` — Zero thermal drift under `[PLACEHOLDER: max operating °C]`
  - `ENIG Copper Interposer` — 4-bit quantized weights pinned in local SRAM
  - `4nm Edge NPU` — Zero external network dependency
- **Chart / Visual Spec:** None (hardware cutaway carries primary proof; benchmark bar chart follows on Slide 05).
- **Frame Micro-Metadata:** `13pt` `#9BA3B0` — `REF // K1-REV3 // WRIST-MOUNT THERMAL ENVELOPE`
- **Spoken Bridge Cue (Speaker Notes):** *"Separating memory onto that copper interposer drops latency from 140 milliseconds to 4.8—and here is what that does to real factory throughput."*

### 5. AI Image / 3D Asset Generation Prompt (16:9)
- **Asset Source Tag:** `[Custom 3D / AI Generated — Anchor Ref: Hero-01]`
- **Prompt:**
  > `65mm macro elevated three-quarter studio shot of an exploded 4-layer square 38mm edge AI silicon module suspended vertically (top sapphire optical ring, dark aluminum micro-fins, exposed gold-copper PCB traces, central dark silicon die), warm copper rim glow between separated layers, left 42% of frame submerged in smooth deep matte slate shadow (#0B0D10) with zero detail for crisp typography, Shot on 50mm anamorphic cinema prime, physically accurate PBR micro-wear on bead-blasted dark aluminum, warm tungsten copper rim light against cool cleanroom slate shadows, restrained saturation, fine 35mm film grain, clean shadow negative space.`

### 6. Tool Execution Note (`PowerPoint Morph`)
- Duplicate Slide 03 (`Ctrl+Shift+D`), keep `!!kestrel-anchor` `.glb` ID intact (or swap 4 PNG cutouts tagged `!!layer-1..4` stacked on Slide 03), translate layers vertically on Slide 04, and apply `0.95s` Morph transition. Export Slide 04 PNG final state to verify PDF legibility.
