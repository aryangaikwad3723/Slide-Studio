#!/usr/bin/env python3
"""Deterministic validator for Slide Studio skill files, WCAG contrast, and blueprints."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

BANNED_CLICHES = (
    "game-changing",
    "seamless",
    "seamlessly",
    "unlock",
    "next-gen",
    "delve",
    "elevate",
    "testament",
    "revolutionize",
    "cutting-edge",
    "synergy",
)

GENERIC_TOPIC_TITLES = {
    "overview",
    "agenda",
    "market",
    "problem",
    "solution",
    "product",
    "team",
    "roadmap",
    "conclusion",
    "summary",
    "thank you",
    "introduction",
    "architecture",
    "traction",
    "pricing",
}

CLAUDE_ONLY_TOKENS = (
    "${CLAUDE_SESSION_ID}",
    "${CLAUDE_SKILL_DIR}",
    "${CLAUDE_PLUGIN_ROOT}",
    "${CLAUDE_PROJECT_DIR}",
    "$ARGUMENTS",
)

ALLOWED_CODEX_FRONTMATTER = {"name", "description", "metadata", "license", "allowed-tools"}


def hex_to_rgb(hex_color: str) -> tuple[int, int, int]:
    """Convert #RRGGBB or RRGGBB hex string to 0-255 RGB tuple."""
    cleaned = hex_color.strip().lstrip("#")
    if len(cleaned) == 3:
        cleaned = "".join(ch * 2 for ch in cleaned)
    if not re.fullmatch(r"[0-9a-fA-F]{6}", cleaned):
        raise ValueError(f"Invalid hex color: {hex_color}")
    return int(cleaned[0:2], 16), int(cleaned[2:4], 16), int(cleaned[4:6], 16)


def relative_luminance(rgb: tuple[int, int, int]) -> float:
    """Compute WCAG 2.1 relative luminance for an sRGB color."""
    channels = []
    for val in rgb:
        c = val / 255.0
        channels.append(c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4)
    return 0.2126 * channels[0] + 0.7152 * channels[1] + 0.0722 * channels[2]


def contrast_ratio(hex_a: str, hex_b: str) -> float:
    """Compute WCAG 2.1 contrast ratio (>= 1.0 to 21.0) between two hex colors."""
    lum_a = relative_luminance(hex_to_rgb(hex_a))
    lum_b = relative_luminance(hex_to_rgb(hex_b))
    lighter, darker = max(lum_a, lum_b), min(lum_a, lum_b)
    return (lighter + 0.05) / (darker + 0.05)


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    """Extract top-level YAML frontmatter keys and body from SKILL.md."""
    match = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n(.*)$", text, re.DOTALL)
    if not match:
        return {}, text
    raw_yaml, body = match.groups()
    fields: dict[str, str] = {}
    current_key: str | None = None
    for line in raw_yaml.splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if not line.startswith((" ", "\t")) and ":" in line:
            key, val = line.split(":", 1)
            current_key = key.strip()
            fields[current_key] = val.strip().strip('"').strip("'")
        elif current_key and line.startswith((" ", "\t")):
            fields[current_key] = (fields[current_key] + " " + line.strip()).strip()
    return fields, body


def validate_skill_dir(skill_root: Path) -> tuple[list[str], list[str]]:
    """Validate cross-host skill structure, frontmatter, references, and adapter limits."""
    errors: list[str] = []
    warnings: list[str] = []

    skill_md = skill_root / "SKILL.md"
    if not skill_md.is_file():
        return [f"Missing SKILL.md in {skill_root}"], warnings

    content = skill_md.read_text(encoding="utf-8")
    lines = content.splitlines()
    if len(lines) >= 500:
        errors.append(f"SKILL.md has {len(lines)} lines; keep under 500 lines.")

    fields, _ = parse_frontmatter(content)
    name = fields.get("name", "")
    desc = fields.get("description", "")

    if not re.fullmatch(r"[a-z0-9-]{1,64}", name):
        errors.append(f"Invalid skill name '{name}': must match ^[a-z0-9-]{{1,64}}$.")
    if not desc:
        errors.append("Missing required 'description' in SKILL.md frontmatter.")
    elif len(desc) > 1024:
        errors.append(f"Description exceeds 1024 chars ({len(desc)}).")
    if re.search(r"\b(I can|You can|We help|I will)\b", desc, re.IGNORECASE):
        errors.append("Description must be written in third person (avoid 'I/You/We').")

    extra_keys = set(fields.keys()) - ALLOWED_CODEX_FRONTMATTER
    if extra_keys:
        errors.append(f"Non-portable top-level frontmatter keys found: {sorted(extra_keys)}")

    # Check referenced local paths (including glob patterns) inside SKILL.md
    path_pattern = r"`((?:references|templates|adapters|scripts|examples|scaffolds)/[^`\s]+)`"
    for rel in re.findall(path_pattern, content):
        if "*" in rel:
            if not any(skill_root.glob(rel)):
                errors.append(f"Glob path reference in SKILL.md matched no files: {rel}")
        elif not (skill_root / rel).exists():
            errors.append(f"Broken path reference in SKILL.md: {rel}")

    # Check for Claude-only substitutions across SKILL.md and references/
    scan_files = [skill_md] + list((skill_root / "references").glob("*.md"))
    for md_file in scan_files:
        text = md_file.read_text(encoding="utf-8")
        for token in CLAUDE_ONLY_TOKENS:
            if token in text:
                errors.append(f"Claude-only token '{token}' found in {md_file.name}")

    # Verify GPT Custom Instructions prompt stays within Custom GPT 8,000-char limit
    gpt_adapter = skill_root / "adapters" / "gpt-custom-instructions.md"
    if gpt_adapter.is_file():
        gpt_text = gpt_adapter.read_text(encoding="utf-8")
        fence = re.search(r"```markdown\r?\n(.*?)\r?\n```", gpt_text, re.DOTALL)
        if not fence:
            warnings.append("adapters/gpt-custom-instructions.md has no ```markdown block.")
        elif len(fence.group(1)) > 8000:
            errors.append(
                f"GPT adapter prompt is {len(fence.group(1))} chars (> 8000 Custom GPT limit)."
            )

    return errors, warnings


def _extract_dna_lock(text: str) -> str | None:
    """Extract the Phase 1 Master Visual DNA Lock string if defined."""
    match = re.search(
        r"Master Visual DNA Lock[^\n]*\n+(?:>\s*)?`?([^\n`]+)`?",
        text,
        re.IGNORECASE,
    )
    if not match:
        return None
    lock = match.group(1).strip().strip("`").strip()
    if lock.startswith("[") or len(lock) < 20:
        return None
    return lock


def _check_phase1_wcag(text: str, errors: list[str]) -> None:
    """Verify Primary Ink and Muted Ink contrast against Primary Background when present."""
    bg_match = re.search(r"Primary Background[^\n]*?(#[0-9a-fA-F]{6})", text, re.IGNORECASE)
    if not bg_match:
        return
    bg_hex = bg_match.group(1)
    for label in ("Primary Ink", "Muted Metadata Ink"):
        ink_match = re.search(rf"{label}[^\n]*?(#[0-9a-fA-F]{{6}})", text, re.IGNORECASE)
        if ink_match:
            fg_hex = ink_match.group(1)
            ratio = contrast_ratio(bg_hex, fg_hex)
            if ratio < 4.5:
                errors.append(
                    f"WCAG AA failure: {label} ({fg_hex}) on Primary Background ({bg_hex}) is {ratio:.2f}:1 (< 4.5:1)."
                )


def validate_blueprint_text(text: str, max_slide_words: int = 85) -> tuple[list[str], list[str]]:
    """Validate a generated Phase 1 / Phase 2 markdown blueprint."""
    errors: list[str] = []
    warnings: list[str] = []

    # 1. Check unresolved placeholders (except intentional [PLACEHOLDER: ...])
    for pattern, label in (
        (r"\blorem\s+ipsum\b", "Lorem ipsum"),
        (r"\[INSERT\b[^\]]*\]", "Unfilled [INSERT ...] bracket"),
        (r"\b(?:TODO|TBD)\b", "TODO/TBD marker"),
    ):
        if re.search(pattern, text, re.IGNORECASE):
            errors.append(f"Found unresolved placeholder: {label}")

    # 2. Check banned AI slop buzzwords
    lowered = text.lower()
    found_cliches = [word for word in BANNED_CLICHES if re.search(rf"\b{re.escape(word)}\b", lowered)]
    if found_cliches:
        errors.append(f"Banned AI cliché words found: {', '.join(found_cliches)}")

    # 3. Check Shot-Variety Matrix consecutive duplicate archetypes
    matrix_rows: list[tuple[str, str]] = []
    for line in text.splitlines():
        if not line.strip().startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 4 and re.fullmatch(r"\d{1,2}", cells[0]):
            slide_num = cells[0]
            headline = cells[1]
            archetype = cells[3]
            if archetype:
                matrix_rows.append((slide_num, archetype))
            clean_head = re.sub(r"[^a-z\s]", "", headline.lower()).strip()
            if clean_head in GENERIC_TOPIC_TITLES:
                warnings.append(
                    f"Slide {slide_num} headline '{headline}' looks like a topic label; rewrite as an assertion claim."
                )

    for idx in range(1, len(matrix_rows)):
        prev_num, prev_arch = matrix_rows[idx - 1]
        curr_num, curr_arch = matrix_rows[idx]
        if prev_arch.lower() == curr_arch.lower():
            errors.append(
                f"Consecutive duplicate Shot Archetype '{curr_arch}' on Slides {prev_num} and {curr_num}."
            )

    # 4. Check Phase 1 required headings & WCAG colors if Phase 1 is present
    if re.search(r"##\s*Phase\s*1", text, re.IGNORECASE):
        for required in ("Hero Anchor", "Shot-Variety", "Master Visual DNA Lock", "Color System"):
            if required.lower() not in lowered:
                errors.append(f"Phase 1 missing required section: '{required}'")
        _check_phase1_wcag(text, errors)

    # 5. Check Phase 2 slide blocks for headline claims, structural fields, word budget, and DNA Lock
    dna_lock = _extract_dna_lock(text)
    slide_matches = list(re.finditer(r"^##\s+Slide\s+(\d+)\s*:\s*(.+)$", text, re.MULTILINE))
    for i, match in enumerate(slide_matches):
        slide_num, headline = match.group(1), match.group(2).strip()
        start = match.end()
        end = slide_matches[i + 1].start() if i + 1 < len(slide_matches) else len(text)
        block = text[start:end]

        clean_head = re.sub(r"[^a-z\s]", "", headline.lower()).strip()
        if clean_head in GENERIC_TOPIC_TITLES:
            warnings.append(
                f"Phase 2 Slide {slide_num} title '{headline}' is a generic label; use a complete claim."
            )

        if "spoken bridge" not in block.lower():
            warnings.append(f"Slide {slide_num} missing Spoken Bridge Cue.")
        if "contrast shield" not in block.lower():
            warnings.append(f"Slide {slide_num} missing Contrast Shield spec.")

        copy_match = re.search(
            r"###\s*4\.\s*Final On-Slide Copy.*?(?=###\s*5\.|\Z)",
            block,
            re.DOTALL | re.IGNORECASE,
        )
        if copy_match:
            words = re.findall(r"\b\w+\b", copy_match.group(0))
            if len(words) > max_slide_words:
                warnings.append(
                    f"Slide {slide_num} copy/notes section has {len(words)} words (> {max_slide_words} budget)."
                )

        if dna_lock:
            prompt_match = re.search(
                r"###\s*5\.\s*AI Image.*?(?=###\s*6\.|\Z)",
                block,
                re.DOTALL | re.IGNORECASE,
            )
            if prompt_match:
                normalized_prompt = " ".join(prompt_match.group(0).split())
                normalized_lock = " ".join(dna_lock.split())
                if normalized_lock not in normalized_prompt:
                    errors.append(
                        f"Slide {slide_num} AI prompt does not embed the Phase 1 Master Visual DNA Lock verbatim."
                    )

    return errors, warnings


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate Slide Studio skill, WCAG contrast, or blueprints.")
    parser.add_argument("target", nargs="?", help="Blueprint markdown file or skill directory (with --check-skill).")
    parser.add_argument(
        "--check-skill",
        action="store_true",
        help="Lint the skill directory itself for cross-host compatibility and valid references.",
    )
    parser.add_argument(
        "--contrast",
        nargs=2,
        metavar=("BG_HEX", "FG_HEX"),
        help="Compute exact WCAG 2.1 contrast ratio between two hex colors.",
    )
    parser.add_argument(
        "--max-words",
        type=int,
        default=85,
        help="Word budget warning threshold per Phase 2 Section 4 copy block (default: 85).",
    )
    args = parser.parse_args(argv)

    if args.contrast:
        ratio = contrast_ratio(args.contrast[0], args.contrast[1])
        aa_body = "PASS" if ratio >= 4.5 else "FAIL"
        aa_large = "PASS" if ratio >= 3.0 else "FAIL"
        print(f"Contrast {args.contrast[0]} vs {args.contrast[1]}: {ratio:.2f}:1 (AA Body: {aa_body}, AA Large: {aa_large})")
        return 0 if ratio >= 4.5 else 1

    if not args.target:
        parser.print_help()
        return 2

    target = Path(args.target)
    if args.check_skill:
        errors, warnings = validate_skill_dir(target)
    else:
        if not target.is_file():
            print(f"ERROR: File not found: {target}", file=sys.stderr)
            return 2
        errors, warnings = validate_blueprint_text(
            target.read_text(encoding="utf-8"), max_slide_words=args.max_words
        )

    for w in warnings:
        print(f"WARN: {w}")
    for e in errors:
        print(f"ERROR: {e}", file=sys.stderr)

    if errors:
        print(f"FAILED ({len(errors)} error(s), {len(warnings)} warning(s))", file=sys.stderr)
        return 1

    print(f"PASSED (0 errors, {len(warnings)} warning(s))")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
