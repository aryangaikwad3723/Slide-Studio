# Existing Deck Rescue, RTL / Multilingual & Jury Rubric

## 1. Existing Deck Rescue Mode (Upgrading Messy PPTX / Docs)

When the user supplies an existing `.pptx`, PDF, or rough doc instead of a greenfield topic:

1. **Extract Fidelity First:** Parse all slide text, speaker notes, chart data, and embedded media before proposing visual changes (`markitdown`, `python-pptx`, or structured dump).
2. **Claim & Redundancy Audit:**
   - Convert every generic header into a Minto **Assertion Headline**.
   - Split overcrowded "wall of bullets" slides (>45 words or 2+ competing ideas) into sequential visual beats.
   - Merge repetitive filler slides and move raw backup tables into labeled Appendix slides (`A1, A2...`).
3. **Preserve Authentic Proof:** Keep real customer logos, genuine product UI screenshots, and verified metrics; tag any unverified gap as `[PLACEHOLDER: ...]`.
4. **Re-Map to Shot-Variety Matrix:** Assign the rescued slides into a continuous Camera Journey and Hero Anchor evolution without altering factual claims.

## 2. Multilingual, RTL & Global Typography Rules

When building decks in **Arabic, Persian, Urdu, Hebrew, CJK, or accented Latin**:
- **Disable Negative Tracking on Joined Scripts:** Never apply negative `letter-spacing` (`-0.02em`) to Arabic/Persian/Urdu—it breaks cursive ligatures. Keep `letter-spacing: 0`.
- **Word-Level Kinetic Reveals:** Never split joined scripts into individual `<span>` characters for animation; mask and reveal **whole lines or whole words**.
- **Mirror Spatial Polarity for RTL:** Flip the Continuous Camera Journey reading sweep from `Right → Left`, place chapter/progress counters on the leading right edge, and sculpt negative-space shadow zones on the **right 45%** for primary headlines.
- **CJK & Line-Height:** Give Chinese/Japanese/Korean display and body type extra breathing room (`line-height: 1.35–1.6`) and avoid razor-thin hairline weights (`<400`) on projected screens.

## 3. Award Jury & Executive Self-Scoring Rubric (100 Points)

Before declaring Phase 2 or Phase 3 complete, score the deck against the target lens and **upgrade the lowest-scoring slide**:

| Dimension | Weight | Award Jury Lens (Awwwards / Red Dot / Behance) | Executive / Investor Lens |
| :--- | :--- | :--- | :--- |
| **Narrative Spine & Claims** | 25 | Emotional oscillation (*What Is* vs. *What Could Be*), unforgettable thesis | Minto Pyramid clarity, SCQA urgency, crisp assertion headlines |
| **Originality & Subject Fit** | 25 | Passes Competitor Test; bespoke visual world & Hero Anchor | Visual metaphor clarifies product moat without distracting |
| **Typography, Space & WCAG** | 20 | Macro-micro editorial tension, 35–45% breathing space, zero clipping | Instant back-row / lit-projector legibility (`>=4.5:1` contrast) |
| **Motion & Spatial Immersion** | 15 | Motivated camera continuity, Showstopper impact, 60fps restraint | Smooth transitions timed to spoken bridges; static PDF-safe |
| **Data Honesty & Craft Proof** | 15 | Real UI/process artifacts, zero stock clichés | Highlight-vs-mute charts, zero fabricated stats (`[PLACEHOLDER]` used) |

**Gate:** Any deck scoring below **`85/100`** or with any single dimension below `70%` of its weight must be revised before handoff.
