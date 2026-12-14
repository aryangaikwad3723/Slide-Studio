# Keynote (Magic Move) & Figma Slides Execution Playbook

Use this guide when **Target Build Tool = Keynote** or **Figma Slides / Prototype**.

---

## A. Apple Keynote (Magic Move + USDZ 3D)

1. **Magic Move Continuity:**
   - Duplicate Slide A to build Slide B so object IDs remain identical.
   - Keynote interpolates position, scale, rotation, opacity, and text-block size natively without `!!` prefixes.
   - For **text-character morphs**, toggle *Match: By Character* or *By Word* on titles that evolve between slides, keeping font family consistent.
2. **Native 3D Hero Anchor (`.usdz`):**
   - Keynote natively embeds `.usdz` 3D models (`Insert → 3D Object`).
   - Place the `.usdz` Hero Anchor across consecutive slides with different rotation angles/scales—**Magic Move interpolates the 3D camera/object rotation smoothly** between slides.
3. **True Z-Space Layering:**
   - Sandwich display type between a static background plate and a transparent PNG cutout (or position `.usdz` layers cleanly over/under text boxes with a soft radial gradient scrim behind the text).
4. **Export Safety:**
   - Export both `.key` (live presenter file with embedded fonts/media) and `1080p`/`4K` ProRes/H.264 video fallback if presenting on unfamiliar venue hardware.

---

## B. Figma Slides / Figma Interactive Prototype

1. **Componentize the Diegetic System:**
   - Turn the **Diegetic Frame** (corner brackets, chapter counter, hairline grid), **Contrast Shield**, and **Data Cards** into master components with **Figma Variables** bound to the Phase 1 Color & Type tokens.
2. **Smart Animate Parity:**
   - Every persistent element (Hero Anchor layer, background atmospheric glow/plate, chapter indicator, morphing divider) **must share the exact same layer name and hierarchy depth** across frames (`HeroAnchor / Core`, `HeroAnchor / OuterRing`).
   - Wrap text blocks in **Auto Layout** frames with fixed width/hug rules so copy edits never break spacing or overflow the `1920×1080` artboard.
3. **Interactive Prototype Controls (Awwwards / Jury Mode):**
   - Add **Interactive Components** for Showstopper drill-downs (hover states, before/after state toggles, tab switches inside a single slide).
   - Wire `Key/Gamepad` (`ArrowRight`, `ArrowLeft`) **and** subtle bottom navigation hotspots so judges can either step linearly or jump chapters cleanly.
   - Keep `Smart Animate` easing matched to Phase 1 (`Custom Bezier: 0.22, 1, 0.36, 1`, `650–900ms`).
4. **Vector & Raster Hygiene:**
   - Keep all micro-artifacts, charts, and icons as crisp vector paths; export 3D renders at `2×` (`3840×2160` max) compressed WebP/PNG so prototype loading stays snappy in browser review.
