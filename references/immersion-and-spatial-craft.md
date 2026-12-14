# Immersion, Spatial Parallax & Cognitive Craft

Immersion fails when motion becomes visual noise. Ground every spatial effect in **Dual Coding Theory** (visual space anchors verbal claims) and **Cognitive Load Theory** (keep extraneous friction near zero).

## 1. Dual-Coding Spatial Memory & Depth Grading

Assign persistent spatial meaning to screen zones so the audience builds a mental map across slides:
- **Background (`0.15×–0.30×` parallax speed):** Panoramic environment, atmospheric sky/room, slow horizon drift. Never compete with foreground ink.
- **Midground (`0.60×–1.00×` speed):** The Persistent 3D Hero Anchor, hardware cutaways, and structural diagrams.
- **Foreground (`1.15×–1.40×` speed):** Crisp typography, micro-metadata registration marks, and interactive hotspots.

## 2. Achieving True 2.5D Immersion Inside Plain PowerPoint / Keynote

PowerPoint and Keynote can feel like a WebGL camera rig without external plugins:

1. **Multi-Slide Panoramic Canvas (Differential Parallax):**
   - Generate or stitch a `2.5×`–`3.5×` wide panoramic backdrop (`~4800×1080`px).
   - Across Slides 1 → 2 → 3, crop or pan the panoramic background **slowly** (`150–250px` shift per slide) while translating the Hero Anchor (`400–600px`) and foreground callouts (`700px+`). Morph interpolates all three speeds simultaneously, creating unmistakable 2.5D depth.
2. **Native `.glb` / `.usdz` 3D Hero Anchors:**
   - PowerPoint (`Insert → 3D Models`) supports compressed `.glb` files; Keynote supports `.usdz`.
   - **Duplication Rule (PowerPoint):** Never copy-paste or delete-and-reinsert a 3D model between slides—always **duplicate the slide (`Ctrl+Shift+D`)**, then rotate/scale the model so Morph tracks the exact object ID.
   - **Shortest-Path Rotation Fix:** PowerPoint picks the shortest rotational arc. If a 3D model spins backward during Morph, insert a subtle intermediate waypoint slide (or `0.2s` auto-advance transition) to guide the rotation direction.
   - **Turntable Loop:** Apply **Animations → Turntable** (loop until next click) for gentle ambient life while speaking on a single slide.
   - **Lighting Sync:** Match PowerPoint's *3D Model Lighting* preset (Warm/Cool/Dramatic) to the panoramic scene's key light temperature.
3. **Section / Summary Zoom, Rack Focus & Video-Mask Dive-Through:**
   - Use **Insert → Slide / Summary Zoom** (`No Outline` + **Return to Zoom**) on hub slides paired with a Gaussian-blurred hub plate vs. sharp detail plate to simulate optical rack focus.
   - Use **Merge Shapes → Subtract** (Rectangle + Bold Type or SVG `Convert to Shape`) over a looping video, then duplicate and scale the mask `8×–15×` past the slide edge under Morph for a dive-through transition.
   - Use **Insert → Cameo** inside a matching geometric HUD mask to place the live presenter cleanly inside the deck's visual world.
4. **Ambient Seamless Video Loops:**
   - On dark Showstopper openers, use an ultra-low-contrast, slow-motion `3–6s` seamless H.264 MP4 loop (drifting dust motes, subtle caustic shimmer, oscillating waveform at `<12%` luminance contrast) set to *Play Automatically + Loop until Stopped*. Never run frantic looping video behind dense charts.

## 3. Smooth Cursor Parallax & Vestibular Safety (Interactive Web)

- **Weighted Lerping (Never Raw Mouse):** Interpolate pointer offsets (`-1` to `+1`) every frame via exponential damping (`current += (target - current) * 0.05`) so camera motion feels heavy and cinematic, never twitchy.
- **Bounded Travel:** Cap camera tilt at `<= 3–5 deg` and layer translation at `<= 18–32px` to prevent motion sickness.
- **Reduced Motion Contract:** Honor `prefers-reduced-motion: reduce` by snapping state transitions cleanly with soft opacity dissolves (`<= 200ms`) and pausing pointer parallax and ambient loops.

## 4. Static PDF Leave-Behind & Venue Failover Rules

Immersive decks still get emailed as PDFs and presented on flaky conference Wi-Fi:
- **Final-Rest Keyframe Legibility:** Every slide's static end-state must read cleanly with zero mid-animation overlaps, hidden text, or translucent collision layers—so `Export → PDF` produces an editorial leave-behind automatically.
- **Offline Failover:** Bundle local `.mp4`/`.webm` + static high-res poster PNG fallbacks for every live demo, WebGL canvas, or cloud-hosted video.
