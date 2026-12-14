/**
 * Slide Studio — pptxgenjs Production Starter
 * Enforces LAYOUT_WIDE (13.33" x 7.5"), 0.5" safe margins, clean 6-char hex colors,
 * fresh per-call option objects, Morph-ready !!objectName hooks, and speaker notes.
 *
 * Usage: node scaffolds/pptx-starter.js [output.pptx]
 */
"use strict";

const PptxGenJS = require("pptxgenjs");

const PALETTE = {
  bg: "0B0D10",
  surface: "151921",
  accent: "D97736",
  secondary: "7CA6B8",
  ink: "F2EFE9",
  muted: "9BA3B0",
};

const SAFE = { w: 13.333, h: 7.5, margin: 0.5, gutter: 0.35 };

// Fresh factory functions prevent pptxgenjs in-place mutation bugs
const makeShadow = () => ({
  type: "outer",
  color: "000000",
  blur: 14,
  offset: 4,
  angle: 90,
  opacity: 0.35,
});

function addFrameChrome(slide, slideNum, totalSlides, sectionTag) {
  slide.background = { color: PALETTE.bg };
  slide.addText(
    `${String(slideNum).padStart(2, "0")} / ${String(totalSlides).padStart(2, "0")} // ${sectionTag}`,
    {
      x: SAFE.margin,
      y: 0.35,
      w: 7.5,
      h: 0.3,
      margin: 0,
      fontFace: "Arial",
      fontSize: 12,
      charSpacing: 2,
      color: PALETTE.muted,
    }
  );
  // Subtle hairline rule (never a title underline or card edge-stripe)
  slide.addShape("line", {
    x: SAFE.margin,
    y: SAFE.h - 0.48,
    w: SAFE.w - SAFE.margin * 2,
    h: 0,
    line: { color: PALETTE.muted, width: 0.5, transparency: 75 },
  });
}

function buildDeck(outPath = "award-deck-output.pptx") {
  const pres = new PptxGenJS();
  pres.layout = "LAYOUT_WIDE"; // 13.333" x 7.5"
  pres.title = "Award Deck Starter";

  // Slide 1: Monumental Hero
  const s1 = pres.addSlide();
  addFrameChrome(s1, 1, 2, "MONUMENTAL HERO");
  s1.addText("Edge inference drops wrist latency to 4.8ms", {
    x: SAFE.margin,
    y: 1.9,
    w: 6.4,
    h: 2.2,
    margin: 0,
    fontFace: "Cambria",
    fontSize: 44,
    bold: true,
    color: PALETTE.ink,
  });
  s1.addText("Match !!hero-anchor across slides in PowerPoint Selection Pane for Morph continuity.", {
    x: SAFE.margin,
    y: 4.3,
    w: 5.8,
    h: 0.9,
    margin: 0,
    fontFace: "Arial",
    fontSize: 16,
    color: PALETTE.muted,
  });
  // Morph-linked hero placeholder (rename to !!hero-anchor in Selection Pane if editing manually)
  s1.addShape("roundRect", {
    x: 7.7,
    y: 1.55,
    w: 4.8,
    h: 4.4,
    rectRadius: 0.08,
    fill: { color: PALETTE.surface },
    line: { color: PALETTE.accent, width: 1.25 },
    shadow: makeShadow(),
    objectName: "!!hero-anchor",
  });
  s1.addNotes("Spoken bridge: Notice how the module sits at the center—watch it expand into proof.");

  // Slide 2: Native Data Split
  const s2 = pres.addSlide();
  addFrameChrome(s2, 2, 2, "ASYMMETRIC DATA");
  s2.addText("Local memory eliminates 96% of network round-trip jitter", {
    x: SAFE.margin,
    y: 1.0,
    w: 7.2,
    h: 1.1,
    margin: 0,
    fontFace: "Cambria",
    fontSize: 32,
    bold: true,
    color: PALETTE.ink,
  });
  s2.addChart(
    pres.ChartType.bar,
    [{ name: "Latency (ms)", labels: ["Cloud GPU", "Kestrel-1"], values: [140, 4.8] }],
    {
      x: SAFE.margin,
      y: 2.5,
      w: 6.8,
      h: 3.9,
      barDir: "bar",
      chartColors: [PALETTE.accent],
      showTitle: false,
      showLegend: false,
      showValue: true,
      dataLabelPosition: "outEnd",
      dataLabelColor: PALETTE.ink,
      catAxisLabelColor: PALETTE.ink,
      valAxisLabelColor: PALETTE.muted,
      valGridLine: { color: PALETTE.muted, size: 0.5 },
      catGridLine: { style: "none" },
    }
  );
  // Hero Anchor evolved state on right
  s2.addShape("roundRect", {
    x: 8.1,
    y: 2.1,
    w: 4.5,
    h: 4.1,
    rectRadius: 0.08,
    fill: { color: PALETTE.surface },
    line: { color: PALETTE.secondary, width: 1.25 },
    shadow: makeShadow(),
    objectName: "!!hero-anchor",
  });
  s2.addNotes("Spoken bridge: With latency locked below 5ms, here is our rollout timeline.");

  return pres.writeFile({ fileName: outPath }).then(() => outPath);
}

if (require.main === module) {
  const out = process.argv[2] || "award-deck-output.pptx";
  buildDeck(out).then((file) => console.log(`Generated: ${file}`));
}

module.exports = { buildDeck, PALETTE, SAFE, makeShadow };
