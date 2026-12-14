# Award Packaging, Case-Study Export & Venue Pre-Flight

Use this guide before submitting a finished deck to **Awwwards / FWA / Red Dot / Behance** or shipping a presentation file to an unfamiliar venue computer.

## 1. Venue Pre-Flight Codec & Font Parity Matrix

Never discover broken video codecs or missing fonts five minutes before going on stage:

| Asset Type | Safe Cross-Platform Spec | Risky / Avoid |
| :--- | :--- | :--- |
| **Video Loops / Demos** | **H.264 MP4** (`yuv420p`, `-14 LUFS`, `faststart`) + static PNG poster frame | HEVC/H.265, ProRes, VP9 inside Windows PowerPoint |
| **3D Models** | **`.glb`** (`< 5 MB` PPTX, `< 2 MB` Draco Web) or **`.usdz`** (Keynote) | Raw un-decimated `.fbx` / `.obj` (`> 25 MB`) |
| **Fonts (`.pptx`)** | Office-safe pairing (`Cambria` + `Arial`) **or** TTF/OTF embedded (*Embed all characters*) + high-res PNG lockups for `120pt+` display art | Variable-only WOFF2 fonts not installed on venue Windows PC; `Aptos` |
| **Leave-Behind PDF** | Export every slide at its **Final Rest Frame** (zero mid-fade overlaps) with embedded vector text | Relying on stacked animations that overlap when flattened to PDF |

## 2. Award Case-Study & Showreel Packaging (Phase 3 Bonus)

When preparing a finished deck for **Behance, Dribbble, Awwwards, or FWA**:

1. **Key-Frame Capture:** Render stills of Slide 1 (Cold Open), each Showstopper peak, 1–2 Data/Craft slides, and the Finale across desktop (`1920×1080`) and mobile (`375×667` for web decks).
2. **Behance Bento Presentation Strip:** Assemble one vertical showcase image containing:
   - Hero cover frame + 1-line design thesis
   - Extracted Phase 1 Design System panel (60-30-10 HEX swatches, typography scale specimen, diegetic micro-artifacts)
   - Showstopper Z-Space breakdown (3-layer exploded wireframe → final lit render)
   - 2×3 or 3×3 grid of key slides showing shot variety across the deck
3. **60fps Showreel Walkthrough (Awwwards / FWA Video):** Record a clean `45–60s` continuous capture at `1920×1080` (`60fps`) demonstrating smooth camera continuity, interactive slider/hotspot response, Overview Grid (`G`), and audio reactivity—never cut abruptly between jarring angles.
