# Interactive Web Deck (`Three.js` / `GSAP` / `HTML`) Playbook

Use this guide when **Target Build Tool = Interactive Web Deck**. Built decks must feel like Awwwards/FWA interactive experiences—not scrolled landing pages or laggy WebGL demos. Start from `scaffolds/web-deck-starter.html` and `scaffolds/svg-kit.html` when building single-file HTML decks.

## 1. Viewport-Fit Lock (Hard Gate)

Every slide must fill exactly one viewport with zero internal scrollbars:
- Enforce `.slide { height: 100vh; height: 100dvh; width: 100vw; overflow: hidden; position: relative; }`.
- Scale all display and body typography fluidly via `clamp(min, preferred, max)` (never negate `clamp()` directly—use `calc(-1 * clamp(...))`).
- Test and verify at `1920×1080`, `1280×720`, `768×1024`, and `375×667`. If content overflows on `1280×720`, split the slide—never shrink body copy below `14–16px`.

## 2. State Machine, GSAP `Flip` & Choreography

- Treat every slide index (`0..N-1`) as a deterministic state object. Support:
  - Keyboard: `ArrowRight` / `ArrowLeft`, `Space`, `Home`/`End`, `G` or `Esc` for an **Overview Grid** (essential for award judges jumping non-linearly).
  - Pointer: mouse wheel (debounced), touch swipe, and a minimal diegetic chapter scrubber.
- **GSAP `Flip` & SVG Morphs:** Capture DOM bounding boxes with `Flip.getState(".chart-node, .hero-card")` before toggling slide layout classes, then run `Flip.from(state, { duration: 1.0, ease: "expo.inOut", scale: true, absolute: true })` so elements physically fly across layouts like PowerPoint Morph. Animate SVG line charts with `stroke-dashoffset` or `MorphSVG`.
- Scope all animations inside `gsap.context()` (reverting cleanly on unmount/slide switch) and animate compositor-friendly properties (`transform`, `opacity`, `clip-path`).

## 3. Three.js Hero Anchor, GLSL Shaders & Studio HDRI

- Keep **one shared WebGL `<canvas>`** mounted behind/between DOM layers rather than spawning per-slide contexts.
- Animate a single camera rig (`camera.position`, `camera.lookAt` target, `camera.fov`) along waypoints mapped to your Continuous Camera Journey Map, with weighted pointer lerping (`current += (target - current) * 0.05`).
- **Custom GLSL & Tactile SVG Filters:** Use restrained Fresnel rim shaders, subtle grain post-processing, or SVG `<feTurbulence>` / `<feDisplacementMap>` filters tied strictly to physical subject materials (paper grain, heat haze, liquid refraction)—never rainbow neon bloom.
- **Studio HDRI Reflections:** Bake or load one lightweight `.hdr` environment via `PMREMGenerator` for realistic metallic/glass speculars on the Hero Anchor. Keep draw calls **`< 50`**.
- **True Z-Space Occlusion:** Project 3D world coordinates (`vector.project(camera)`) to anchor diegetic SVG callouts directly onto parts of the 3D mesh, or sandwich DOM headlines between background canvas and foreground alpha layers.
- **Performance Budget:** Compress GLB models with **Draco / Meshopt** (`< 2 MB` initial payload), cap `devicePixelRatio` at `Math.min(window.devicePixelRatio, 2)`, pause render loops on `visibilitychange`, and fall back cleanly to CSS 3D when WebGL2 is unavailable.

## 4. Interactivity, Soundscape & Second-Screen Sync

- **Interactive Data Parameter Sliders:** On key *What Could Be* proof slides, let judges/executives adjust 1–2 real input sliders (e.g., *Fleet Size*, *Latency Target*) and update both inline charts and Hero Anchor state live.
- **Inspectable Hotspots:** Clickable pins on the Hero Anchor opening focused matte spec drawers.
- **Web Audio Reactive Soundscape:** Synthesize subtle filtered ambient pads and click foley via Web Audio API tied to transition velocity, gated behind an explicit **"Sound Off / On"** toggle per browser autoplay policy.
- **Second-Screen QR Mobile Sync (Optional Live/Jury Mode):** Pair a phone companion via WebSockets / WebRTC (`QR` on Slide 1) to act as a haptic presenter remote (showing Speaker Notes + timer) or synchronized deep-dive viewer.

## 5. Accessibility & Automated Visual QA

- Support `prefers-reduced-motion: reduce` (snap camera/slides cleanly with soft dissolves `<=200ms`, disable parallax and ambient loops).
- Use semantic landmarks (`<main>`, `<section aria-roledescription="slide">`, `<nav aria-label="Slide navigation">`) and `aria-live="polite"`.
- **Verification:** Run `python scripts/qa_web_deck.py <deck.html>` (checks static `100dvh`/semantic/motion invariants and, when Playwright is installed, verifies zero console errors and `scrollHeight <= clientHeight` across desktop and mobile viewports with verification screenshots).
