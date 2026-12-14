# PowerPoint (Morph + pptxgenjs / OOXML) Execution Playbook

Use this guide when **Target Build Tool = PowerPoint**.

## 1. Cinematic Morph Engineering (`!!` Object, `!!Word` & `!!Char`)

PowerPoint **Morph** transitions automatically animate shared objects across consecutive slides, **and** can morph completely different shapes/images or split text dynamically via the Selection Pane (`Alt+F10`):

1. Open **Home → Select → Selection Pane**.
2. Prefix matching elements across Slide A and Slide B with **`!!`**—e.g., `!!hero-anchor`, `!!panel-bg`, `!!accent-ring`.
3. **Kinetic Text Morphs (`!!Word` / `!!Char`):** Rename matching text boxes across consecutive slides with `!!Word-<id>` or `!!Char-<id>` (and enable *Effect Options → Words / Characters*) to animate individual words or letters flying and re-grouping smoothly into a new headline.
4. Keep Morph durations between **`0.70s` and `1.10s`** (`1.25–1.80s` for Showstoppers and Dive-Through transitions).
5. **Off-Canvas Staging:** Place incoming elements just outside the `13.33" × 7.5"` canvas on Slide N-1, then slide them onto the canvas on Slide N so entrances feel camera-driven.
6. **Native `.glb` 3D Models + Turntable + Waypoints:** Insert compressed `.glb` files (`<5MB`) via **Insert → 3D Models**. Always **duplicate the slide (`Ctrl+Shift+D`)** rather than copy-pasting so Morph tracks the 3D object ID. If Morph takes the wrong shortest rotation arc, insert a `0.2s` auto-advance intermediate waypoint slide. Add **Animations → Turntable** (loop until next click) for subtle idle rotation during narration, and match the **3D Model Lighting** preset to your background's color temperature.
7. **Panoramic 2.5D Parallax, Rack Focus & Summary Zoom:**
   - Pan a `2.5×`–`3.5×` panoramic backdrop slowly (`~180px`/slide) while Hero Anchors (`~450px`) and foreground type (`~700px`) travel faster under Morph.
   - **Optical Rack Focus:** Pair a Gaussian-blurred panoramic backdrop on an Overview Hub slide with a crisp destination plate; clicking a **Slide Zoom** (`Insert → Zoom`, *Zoom Border = No Outline*, **Return to Zoom** checked, or transparent PNG hotspot) triggers a camera rack-focus dive into the detail slide.
8. **Video-Inside-Text & Vector Silhouettes (`Merge Shapes` + Dive-Through Morph):**
   - Place a full-bleed dark/matte rectangle at the back, set bold display type (or an SVG converted via **Right-Click → Convert to Shape → Ungroup**) on top, select **Rectangle first**, `Shift`-select the Text/Vector, and click **Shape Format → Merge Shapes → Subtract** to punch a transparent window.
   - Place a muted looping H.264 MP4 video behind the cut window (`Play Automatically` + `Loop until Stopped`).
   - **Dive-Through Morph:** Duplicate the slide (`Ctrl+D`), scale the cut mask `8×–15×` past the canvas boundaries on Slide B, and apply a `1.4s` Morph—the viewer dives straight *through* a letterform into the live video world.
9. **PowerPoint Cameo (Live Presenter Inside Lore Frame) & Progressive Chart Builds:**
   - Use **Insert → Cameo → Camera Shape** to embed the live presenter inside a geometric/HUD mask and Morph its scale and corner position across slides.
   - Build multi-series charts progressively across 2–3 duplicated Morph slides (muted baseline first → focal node scales along curve → inline annotation slides in) or via **Animation → By Element in Series**.
10. **Dual-Screen / Ultrawide Stage Mode (`2560×1080` / `32:9`):** When targeting wide venue LED walls, center the Hero Anchor, pin chapter telemetry far-left, and lock active claims to the right third so the speaker never occludes typography.

> **Starter Script & Pre-Flight:** Copy `scaffolds/pptx-starter.js` for programmatic builds, and run the venue codec/font parity checklist in `references/award-export-and-packaging.md` before shipping.

## 2. True Z-Space Occlusion in PowerPoint

To tuck display typography *behind* a 3D Hero Anchor without software-level WebGL:
1. Export the Hero Anchor render in **two PNG layers**: (a) Full background scene, and (b) Foreground Hero Anchor cutout with clean alpha transparency.
2. Layer order on slide: `Background Scene` (bottom) → `Display Headline Text Box` (middle) → `Foreground Hero Anchor Cutout` (top).
3. Keep at least 75% of every letterform unobstructed and add a soft translucent gradient rectangle behind the text layer as a Contrast Shield.

## 3. Programmatic Generation (`pptxgenjs` Gotchas)

When generating `.pptx` via Node `pptxgenjs`:
- **Canvas Size:** Set `pres.layout = "LAYOUT_WIDE"` (`13.33" × 7.5"`) explicitly before adding slides (`LAYOUT_16x9` defaults to `10" × 5.625"`).
- **Hex Formatting:** Never include `#` or 8-digit alpha hex (`color: "1A1D24"`, not `"#1A1D24"` or `"00000020"`). Use `transparency: 0–100` on fills/images and `opacity: 0.0–1.0` on shadows.
- **No Shared Option Objects:** `pptxgenjs` mutates option objects in place—instantiate fresh shadow/fill objects per call.
- **Shadow Offsets:** Keep `offset >= 0` (use `angle: 270` for upward shadows; negative offsets corrupt files).
- **Spacing & Margins:** Set `margin: 0` on text boxes aligning with hairline rules; use `charSpacing` (not `letterSpacing`); use `paraSpaceAfter` for bullet spacing (`bullet: true`, never literal `•`).
- **Native Charts Only:** Use `slide.addChart()` for bars, lines, scatter, and combos (for secondary axes, declare *both* `valAxes` and `catAxes` with two entries each; on stacked bars, `dataLabelPosition` must be `ctr`, `inEnd`, or `inBase`—never `outEnd`). Use PNGs only for Sankey/network diagrams PowerPoint lacks natively.
- **Speaker Notes:** Always write spoken bridges into `slide.addNotes("...")`.

## 4. Safe Cross-Platform Fonts & Layout Guardrails

| Role | QA-Safe Office Fonts (Zero Width Drift) | Custom Brand Font Rule |
| :--- | :--- | :--- |
| **Display / Header** | `Cambria`, `Bookman Old Style`, `Century Schoolbook`, `Arial` | Allowed with `~10%` extra width slack; embed fonts or export video/PDF for stage |
| **Body / Data** | `Arial`, `Calibri`, `Times New Roman`, `Courier New` | Avoid `Aptos` (missing on older Office) |

- Maintain `0.5"` minimum outer margins and `0.3–0.5"` gaps between groups.
- **Never** draw horizontal accent bars under titles or colored vertical edge stripes on cards.

## 5. Mandatory Visual & XML QA

1. Validate OOXML integrity (relationship/chart/XSD checks).
2. Convert `.pptx` → PDF (`soffice --headless --convert-to pdf`) → `150 DPI` PNG/JPG (`pdftoppm`) and inspect **every single slide** for text clipping, box overlaps, low contrast, and leftover placeholders.
