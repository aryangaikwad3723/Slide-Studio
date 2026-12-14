#!/usr/bin/env python3
"""Automated static & optional Playwright viewport-fit QA for interactive web decks."""

from __future__ import annotations

import argparse
import functools
import http.server
import re
import socketserver
import sys
import threading
from pathlib import Path

VIEWPORTS = (
    ("desktop-fhd", 1920, 1080),
    ("laptop-hd", 1280, 720),
    ("tablet-portrait", 768, 1024),
    ("mobile", 375, 667),
)


def audit_html_static(html_text: str) -> list[str]:
    """Verify non-negotiable viewport-fit, semantic, and reduced-motion invariants statically."""
    errors: list[str] = []
    checks = (
        (r"100dvh", "Missing '100dvh' dynamic viewport lock."),
        (r"overflow\s*:\s*hidden", "Missing 'overflow: hidden' to prevent internal scrollbars."),
        (r"prefers-reduced-motion", "Missing 'prefers-reduced-motion' accessibility rule."),
        (r"<main\b", "Missing semantic <main> container."),
        (r"<section\b", "Missing semantic <section> slide elements."),
        (r"<nav\b", "Missing semantic <nav> navigation controls."),
        (r"clamp\(", "Missing fluid clamp() typography/spacing scaling."),
    )
    for pattern, msg in checks:
        if not re.search(pattern, html_text, re.IGNORECASE):
            errors.append(msg)

    if re.search(r"\blorem\s+ipsum\b|\[INSERT\b|\bTODO\b", html_text, re.IGNORECASE):
        errors.append("Unresolved placeholder text found in HTML deck.")
    return errors


class _QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format: str, *args: object) -> None:
        return


def _launch_browser(p: object):
    """Launch Playwright Chromium, falling back to system Chrome or Edge if needed."""
    for kwargs in ({}, {"channel": "chrome"}, {"channel": "msedge"}):
        try:
            return p.chromium.launch(**kwargs)  # type: ignore[attr-defined]
        except Exception:
            continue
    return p.chromium.launch()  # type: ignore[attr-defined]


def run_playwright_qa(html_path: Path, screenshot_dir: Path | None) -> list[str]:
    """If playwright is installed, serve locally over HTTP and verify rendering + zero overflow."""
    try:
        from playwright.sync_api import sync_playwright  # type: ignore
    except ImportError:
        return ["INFO: playwright Python package not installed; skipped live browser render."]

    errors: list[str] = []
    handler = functools.partial(_QuietHandler, directory=str(html_path.parent.resolve()))
    with socketserver.TCPServer(("127.0.0.1", 0), handler) as httpd:
        port = httpd.server_address[1]
        thread = threading.Thread(target=httpd.serve_forever, daemon=True)
        thread.start()
        target_url = f"http://127.0.0.1:{port}/{html_path.name}"
        try:
            with sync_playwright() as p:
                browser = _launch_browser(p)
                for name, width, height in VIEWPORTS:
                    page = browser.new_page(viewport={"width": width, "height": height})
                    console_errors: list[str] = []
                    page.on("pageerror", lambda err: console_errors.append(str(err)))
                    page.on(
                        "console",
                        lambda msg: console_errors.append(msg.text) if msg.type == "error" else None,
                    )
                    page.goto(target_url, wait_until="networkidle")
                    overflow = page.evaluate(
                        "() => ({ sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth, sh: document.documentElement.scrollHeight, ch: document.documentElement.clientHeight })"
                    )
                    if overflow["sh"] > overflow["ch"] or overflow["sw"] > overflow["cw"]:
                        errors.append(
                            f"Viewport overflow detected at {name} ({width}x{height}): scroll={overflow['sw']}x{overflow['sh']}, client={overflow['cw']}x{overflow['ch']}."
                        )
                    # Exercise keyboard navigation & Overview Grid
                    page.keyboard.press("ArrowRight")
                    page.wait_for_timeout(800)
                    counter_after_next = page.locator("#slideCounter").inner_text()
                    if not counter_after_next.startswith("02"):
                        errors.append(f"ArrowRight navigation failed at {name}: {counter_after_next}")
                    visible_slides = page.evaluate(
                        "Array.from(document.querySelectorAll('section.slide')).filter(s => parseFloat(getComputedStyle(s).opacity) > 0.05).length"
                    )
                    if visible_slides != 1:
                        errors.append(f"Expected 1 visible slide after transition at {name}, found {visible_slides}.")
                    page.keyboard.press("g")
                    if not page.locator("#overviewModal.open").is_visible():
                        errors.append(f"Overview Grid ('g') failed to open at {name}.")
                    page.keyboard.press("Escape")
                    if console_errors:
                        errors.append(f"Console/JS errors at {name}: {console_errors}")
                    if screenshot_dir:
                        screenshot_dir.mkdir(parents=True, exist_ok=True)
                        page.screenshot(path=str(screenshot_dir / f"qa-{name}.png"))
                    page.close()
                browser.close()
        finally:
            httpd.shutdown()
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="QA an interactive HTML presentation deck.")
    parser.add_argument("html_file", help="Path to standalone HTML deck.")
    parser.add_argument("--browser", action="store_true", help="Run Playwright viewport-fit check.")
    parser.add_argument("--screenshots", help="Optional directory to save viewport QA screenshots.")
    args = parser.parse_args(argv)

    html_path = Path(args.html_file)
    if not html_path.is_file():
        print(f"ERROR: File not found: {html_path}", file=sys.stderr)
        return 2

    errors = audit_html_static(html_path.read_text(encoding="utf-8"))
    if args.browser:
        ss_dir = Path(args.screenshots) if args.screenshots else None
        for msg in run_playwright_qa(html_path, ss_dir):
            if msg.startswith("INFO:"):
                print(msg)
            else:
                errors.append(msg)

    for err in errors:
        print(f"ERROR: {err}", file=sys.stderr)
    if errors:
        print(f"FAILED ({len(errors)} error(s))", file=sys.stderr)
        return 1

    print("PASSED (web deck QA clean)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
