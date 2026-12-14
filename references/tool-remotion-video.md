# Video & Motion Deck (`Remotion` / `After Effects`) Playbook

Use this guide when **Target Build Tool = Video / Remotion / After Effects**.

## 1. Deterministic Frame-Math (Zero Wall-Clock State)

- Every visual property must be a pure function of `frame` (`useCurrentFrame()`, `spring()`, `interpolate()` in Remotion; keyframed expressions in After Effects).
- **Never** use CSS transitions/keyframes, `setTimeout`, or unseeded `Math.random()` inside video compositions—multi-threaded headless renders will flicker or desync.
- Ensure `interpolate()` input ranges are strictly increasing and clamped (`extrapolateLeft: "clamp"`, `extrapolateRight: "clamp"`).

## 2. Shared World Camera Rig

Instead of cutting between disconnected slide comps, build one continuous world (`2×–3×` viewport dimensions or a `@remotion/three` 3D scene) and drive one shared camera timeline (`fx`, `fy`, `zoom` / 3D camera curve):
- **Hold → Move → Hold Cadence:** Repeated adjacent keyframes create clean reading holds; camera travels last `14–24` frames (`~0.5–0.8s` at 30fps) with strong ease-out (`cubic-bezier(0.16, 1, 0.3, 1)`).
- Never animate important text *while* the camera is in a fast whip—move the camera to the destination, hold, then trigger the text reveal.
- End every deck with a `1.5–2.5s` stable final hold.

## 3. Broadcast & Mobile Readability

- Target `1920×1080` (`16:9`) at `30fps` or `60fps`.
- Keep body/callout text **`>= 36–40px`** on `1080p` frames (viewers often watch pitch videos on phones or embedded players).
- Use `tabular-nums` for every ticking counter, timestamp, or telemetry readout.
- Keep kinetic captions/subtitles to **max 2 lines**, highlighting at most `1–3` focal words per beat.

## 4. Audio Mixing & Sync

- Place voiceover/narration cues on exact frame timestamps (via Whisper word timestamps or beat grid—never guess seconds by eye).
- Mix voiceover clearly on top, ducking ambient bed/music `-20` to `-22 LU` underneath; master final stereo export near **`-14 LUFS`** (BT.709 color space, `faststart` MP4).

## 5. Frame-Level Visual QA

Before delivering a full render:
1. Render **still frames** for Slide 1 hook, every camera arrival, every Showstopper peak, and the final hold.
2. Render a **contact sheet** (every 2s or 25/50/75% marks) + a **whip strip** across fast transitions to catch clipping, dead frames, or Z-space legibility failures.
