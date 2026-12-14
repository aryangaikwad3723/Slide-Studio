# AI Visual Prompting & Authentic Asset Pipeline

Never default to generating synthetic artwork when authentic subject proof exists.

## 1. Asset Priority Hierarchy

1. **Authentic Project Assets (Highest Priority):** Real product UI, live code/terminal outputs, authentic photography, CAD/hardware renders, verified customer telemetry.
2. **Domain / Archival Media:** Authentic historical, architectural, or material photography relevant to the Subject Inventory.
3. **Custom SVG / Parametric 3D:** Clean vector diagrams, Three.js procedural geometry, or interactive HTML/CSS mockups.
4. **AI Image / 3D Asset Generation (Conceptual & Atmospheric):** Use for hero worlds, tactile material backdrops, and macro 3D metaphors that cannot be photographed.

## 2. Preventing Style Drift Across Slides (Reference Anchoring)

A text-only style suffix reduces drift, but true visual continuity across 10–15 slides requires **reference anchoring**:

1. **Generate the Anchor Turnaround First:** Create Slide 1's Hero Anchor image (or a 3-angle studio sheet) first and save its **Seed** and **Image URL / File**.
2. **Propagate Reference Inputs:** In every subsequent slide generation call:
   - **Midjourney:** Pass `--sref <hero_anchor_url>` + `--seed <seed>` (and `--cref` if a character/mascot persists).
   - **Flux / SDXL / ComfyUI:** Use IP-Adapter / Redux style conditioning from the Hero Anchor frame + locked sampler/LUT.
   - **Imagen / Nano Banana / GPT Image:** Attach the Hero Anchor still as an image reference (`"Maintain the exact material finish, lighting temperature, and Hero Anchor geometry from the attached reference frame"`).
3. **Lock Palette & Temperature:** Keep the exact Master Visual DNA Lock verbatim at the end of every prompt—never change lighting mood mid-deck unless executing a deliberate Showstopper lighting shift.

## 3. Sculpting Negative Space Inside Image Prompts

AI generators fill the entire frame with busy detail unless told explicitly *where to stay quiet*. Always carve typography zones using spatial + luminance language:

- **Left-Text Split:** `"Left 45% of the frame submerged in smooth, low-frequency deep slate shadow (#0B0D10) with zero foreground clutter to hold crisp typography; Hero Anchor positioned cleanly in the right third."`
- **Top-Header Wide:** `"Upper 35% composed of calm, softly defocused atmospheric haze with uniform dark tonal value for headline legibility; Hero Anchor anchored along the lower horizon."`
- **Bottom-Overlay Monumental:** `"Lower 30% grounded in matte dark stone floor with soft shadow falloff for caption placement."`

## 4. Prompt Formula (Ready-to-Paste 16:9 Structure)

```text
[Shot Framing & Camera Lens, e.g., 85mm macro three-quarter shot], [Persistent Hero Anchor & exact state], [Subject environment & tactile PBR material wear], [Key/Rim/Volumetric lighting direction], [Explicit negative-space zone & luminance for UI typography], --ar 16:9 -- [VERBATIM MASTER VISUAL DNA LOCK]
```

## 5. Visual Slop Banned from Prompts

Describe physical craft positively instead of asking for "futuristic/epic/hyperrealistic":
- Replace *"glowing neon cyberpunk"* → `"warm tungsten practical filament edge-light against matte anodized aluminum"`.
- Replace *"abstract floating spheres/waves"* → `"machined brass vernier ring resting on dark honed basalt"`.
- Replace *"8k hyperrealistic masterpiece"* → `"shot on Hasselblad / ARRI Alexa, physically accurate roughness map, fine 35mm film grain"`.
