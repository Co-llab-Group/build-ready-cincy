#!/usr/bin/env python3
"""Validate the Porchlight board against the competition submission invariants."""

from __future__ import annotations

import json
import re
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path


HERE = Path(__file__).resolve().parent
PROJECT = HERE.parents[2]
PDF = PROJECT / "output" / "pdf" / "BuildReady_2Family_Professional_Porchlight.pdf"
VECTOR_BACKUP = PROJECT / "boards" / "2-family" / "out" / "porchlight-board-vector.pdf"
HTML = HERE / "porchlight-board.html"
MAX_BYTES = 25 * 1024 * 1024
EXPECTED_PAGE_POINTS = (2880.0, 2160.0)


def check(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)
    print(f"PASS {message}")


def command(*args: str) -> str:
    return subprocess.run(args, check=True, text=True, capture_output=True).stdout


def validate_pdf() -> None:
    check(PDF.exists(), "officially named PDF exists")
    check(PDF.stat().st_size <= MAX_BYTES, "PDF is at or below 25 MB")
    info = command("pdfinfo", str(PDF))
    check(re.search(r"^Pages:\s+1$", info, re.MULTILINE) is not None, "PDF has exactly one page")
    match = re.search(r"^Page size:\s+([0-9.]+) x ([0-9.]+) pts$", info, re.MULTILINE)
    check(match is not None, "PDF reports a physical page size")
    width, height = (float(value) for value in match.groups())
    check(abs(width - EXPECTED_PAGE_POINTS[0]) < 0.1 and abs(height - EXPECTED_PAGE_POINTS[1]) < 0.1, "PDF is exactly 40 x 30 inches")
    check(re.search(r"^Form:\s+none$", info, re.MULTILINE) is not None, "PDF is flattened with no form")

    images = command("pdfimages", "-list", str(PDF))
    check(re.search(r"\b12000\s+9000\b", images) is not None, "flattened page is 12000 x 9000 pixels")
    check(re.search(r"\b300\s+300\b", images) is not None, "flattened page is 300 dpi")

    with tempfile.TemporaryDirectory(prefix="porchlight-validation-") as temp_dir:
        final_text_path = Path(temp_dir) / "final-text.txt"
        command("pdftotext", str(PDF), str(final_text_path))
        check(not final_text_path.read_text(encoding="utf-8").strip(), "final PDF contains no live text")

        check(VECTOR_BACKUP.exists(), "internal vector proof exists for content validation")
        proof_text_path = Path(temp_dir) / "proof-text.txt"
        command("pdftotext", str(VECTOR_BACKUP), str(proof_text_path))
        pdf_text = proof_text_path.read_text(encoding="utf-8")
    required = (
        "PORCHLIGHT",
        "SITE PLAN",
        "LEVEL 1",
        "LEVEL 2",
        "ATTIC HALF-STORY",
        "STAIR + ROOF SECTIONS",
        "Concept",
        "1,686 SF",
        "6'-8\"",
        "22'-6\" actual",
    )
    for token in required:
        check(token.lower() in pdf_text.lower(), f'PDF contains required content: "{token}"')
    forbidden_identity = ("hoff", "rudi", "co-llab", "@")
    for token in forbidden_identity:
        check(token not in pdf_text.lower(), f'PDF omits identifying token: "{token}"')


def validate_sources() -> None:
    html = HTML.read_text(encoding="utf-8")
    active_assets = (
        PROJECT / "boards" / "2-family" / "renders" / "hero-no-step-v2.png",
        PROJECT / "boards" / "2-family" / "renders" / "streetscape-paired-doors-v3.png",
        PROJECT / "boards" / "2-family" / "ai-drawings" / "site.png",
        PROJECT / "boards" / "2-family" / "ai-drawings" / "level-1.png",
        PROJECT / "boards" / "2-family" / "ai-drawings" / "level-2.png",
        PROJECT / "boards" / "2-family" / "ai-drawings" / "attic.png",
        PROJECT / "boards" / "2-family" / "ai-drawings" / "section.png",
        PROJECT / "boards" / "2-family" / "ai-drawings" / "PROMPTS.md",
    )
    for asset in active_assets:
        check(asset.exists() and asset.stat().st_size > 0, f"active asset exists: {asset.name}")

    reference_dir = PROJECT / "boards" / "2-family" / "drawings"
    for name in ("site.svg", "floor-1.svg", "floor-2.svg", "attic.svg", "section.svg"):
        ET.parse(reference_dir / name)
        print(f"PASS valid geometry reference: {name}")
    drawing_generator = (reference_dir / "build_drawings.py").read_text(encoding="utf-8")
    check(
        "door_h(x + 89, core_top" not in drawing_generator,
        "bedrooms have no redundant door into the service core",
    )

    narrative_match = re.search(r'<div class="narr">(.*?)</div>', html, re.DOTALL)
    check(narrative_match is not None, "board includes concept narrative")
    narrative = re.sub(r"<[^>]+>", " ", narrative_match.group(1))
    narrative_words = re.findall(r"\b[\w'-]+\b", narrative)
    check(len(narrative_words) <= 300, f"concept narrative is {len(narrative_words)} words (300 maximum)")

    for stale in ("1,890 SF", "+/-740 SF", "+/-760 SF", "+/-390 SF", "EXT. STAIR"):
        check(stale not in html, f'active board omits stale condition: "{stale}"')
    for invariant in ("36-inch-clear reversed flights", "6'-8\" minimum", "1,686 SF total", "emergency-escape window"):
        check(invariant in html, f'active board states resolved invariant: "{invariant}"')

    specs = (
        "2-family-hero-render.json",
        "2-family-streetscape-render.json",
        "2-family-site-plan.json",
        "2-family-floor-1-plan.json",
        "2-family-floor-2-plan.json",
        "2-family-attic-plan.json",
        "2-family-section.json",
        "00-shared-context.json",
        "index.json",
    )
    for name in specs:
        with (PROJECT / "asset-specs" / name).open(encoding="utf-8") as stream:
            json.load(stream)
        print(f"PASS valid JSON spec: {name}")


def main() -> int:
    try:
        validate_pdf()
        validate_sources()
    except (AssertionError, OSError, subprocess.CalledProcessError, ET.ParseError, json.JSONDecodeError) as exc:
        print(f"FAIL {exc}", file=sys.stderr)
        return 1
    print("PASS Porchlight submission package satisfies automated readiness checks")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
