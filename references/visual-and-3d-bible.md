# Visual, 3D, Typography & Data-Viz Design Bible

Use this guide during **Phase 1** to build a coherent cinematic system rather than slide-by-slide decoration.

## 1. Color System (60-30-10, Temperature Arc & Brand-Kit Ingestion)

If the user supplies `brand-kit.json` (see `templates/brand-kit.example.json`), map its tokens directly onto the 60-30-10 roles below instead of inventing a conflicting palette. Otherwise, derive colors from physical materials, light sources, or atmospheres in the Subject Inventory:
- **60% Primary Ground:** The room/world void or architectural canvas (avoid unmotivated `#FFFFFF` or default dark-purple `#0F0A1E` washes).
- **25–30% Secondary Elevated Surface:** Cards, matte panels, structural strata (`+4%` to `+10%` luminance separation on dark; `-4%` to `-8%` warm/cool tint on light).
- **5–8% Primary Accent:** One disciplined signal color reserved strictly for focal data, active states, and the Showstopper trigger.
- **2–5% Secondary Accent:** Supporting edge highlight or secondary series.
- **Color Temperature Arc:** Shift lighting warmth across the emotional arc—cool desaturated slate during *What Is* friction slides → neutral daylight during analytical proof → warm tungsten/amber rim light on *What Could Be* payoff slides.
- **Contrast Gates (WCAG AA):**
  - Body text and chart labels: **`>= 4.5:1`** contrast ratio against their immediate backing surface.
  - Large display headlines (`>= 24pt` / `18.67pt` bold): **`>= 3.0:1`**.
  - **Lit Room Check:** For bright boardrooms, test against ambient washout—avoid dark-gray text on black (`#444` on `#111`) or pastel-on-cream.
  - **Color-Blind Safe Data:** Pair hue differences with luminance contrast, line dash styles, or direct pattern/shape markers—never rely on red vs. green alone.

## 2. Typography, Variable Axes & Micro-Grid Breaking

- **Pairing:** One characterful display family (evoking the subject's era, engineering, or craft) + one crisp geometric/neo-grotesque or editorial serif body + tabular numerals (`tabular-nums`) for every metric, timestamp, and axis.
- **Optical Sizing & Variable Axes:** Enable `font-kerning: normal` (`opsz` auto on variable fonts) and gently animate variable weight/width (`wght`, `wdth`) across Morph/GSAP zoom states so monumental headlines tighten naturally as the camera pushes in.
- **Scale Contrast:** Pair monumental headlines (`100–140pt` hero; `44–64pt` standard slide) with tight tracking (`-0.02em` to `-0.04em` on Latin only; `0` on RTL) and compact line-height (`0.95–1.08`) against razor-sharp micro-metadata (`12–14pt` for projected rooms; `9–11px` purely decorative coordinates/ticks on high-DPI web or video).
- **Micro-Grid Breaking:** Hold 80% of slides strictly inside the 12-column grid, then deliberately break the margin on 1–2 Showstoppers (edge-bleeding display type or overlapping Z-space numerals) so the exception reads as intentional art direction.
- **Safe-Line Length:** Keep body callouts under `45–60` characters per line so the eye reads in one sweep.

## 3. Diegetic UI & Micro-Artifacts

Frame slides with sparse, purposeful hardware/editorial geometry drawn from the subject:
- Hairline `1px` structural dividers (`12–20%` opacity, never heavy boxes).
- Subtle corner registration ticks, chapter index counters (`03 / 12`), and coordinate stamps.
- **No Slop Ornaments:** Avoid title underlines, vertical color edge-stripes on cards, full-bleed rainbow borders, and generic rounded-pill icon badges.

## 4. 3D Art Direction, Optics & Z-Space Occlusion

- **PBR Tactility:** Specify roughness variation, micro-scratches, chamfered specular edges, anisotropic brushed metal, frosted dielectric glass, or subsurface scattering. Real surfaces catch light unevenly.
- **Three-Point + Atmospheric Rig:** Define warm/cool contrast between Key Light and Rim Light, soft ambient bounce, and controlled volumetric haze for depth separation.
- **Virtual Optics:** Alternate focal lengths across the Shot-Variety Matrix—`28–35mm` wide establishing frames, `50mm` balanced editorial, `85–105mm` macro detail with shallow DoF bokeh.
- **Z-Space Occlusion + Contrast Shields:**
  - Tuck monumental display headlines partially *behind* the silhouette of the Persistent 3D Hero Anchor only when readability of every word remains unmistakable.
  - Place a **Contrast Shield** (a `15–40%` directional gradient scrim or low-frequency shadow zone) behind every foreground type block overlapping 3D geometry.

## 5. Master Visual DNA Lock (Consistency Engine)

Draft one reusable 40–70 word block to append verbatim to every Phase 2 image/3D prompt:
1. Cinema lens & optical character (e.g., *shot on 50mm anamorphic prime, subtle edge falloff*).
2. Color grading & lighting temperature (e.g., *muted warm tungsten key against cool slate shadow*).
3. Surface texture & film stock (e.g., *tactile matte patina, subtle 35mm fine grain*).
4. Positive anti-slop style anchors (*physically plausible studio photography/octane PBR render, clean shadow negative space, restrained saturation*).

## 6. Data Visualization Craft

- **Choose Honest Geometry:**
  - *Comparison / Ranking:* Horizontal bar or dot plot (sorted, direct labels).
  - *Before → After:* Slope chart or paired delta bar.
  - *Trend:* Clean line/area with direct endpoint label (no legend hunting).
  - *Flow / Routing:* Sankey or clean directional node diagram.
  - *Never:* 3D extruded pies, dual-axis spaghetti, or cluttered gridlines.
- **Highlight-vs-Mute:** Render baseline series at `20–35%` ink opacity; illuminate only the focal insight in Primary Accent with an inline annotation explaining *why* the number matters.

## 7. Motion Choreography & Sound Cues

- **Physics & Curves:** Entrances decelerate smoothly (`cubic-bezier(0.22, 1, 0.36, 1)` or `0.16, 1, 0.3, 1`); spatial camera travels use balanced ease-in-out; only continuous background drifts run linear.
- **Duration Discipline:** Keep standard slide transitions between `0.65s` and `1.1s`; reserve `1.4–2.0s` for Showstopper reveals.
- **Sound / Foley:** Specify restrained cues (*sub-bass swell at -18dB, dry mechanical relay click, resonant glass chime*) and include intentional silent beats on Reset slides.
