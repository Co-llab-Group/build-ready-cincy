#!/usr/bin/env python3
"""Validate all three BuildReady board packages against submission invariants."""

from __future__ import annotations

import html as html_module
import json
import re
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
MAX_BYTES = 25 * 1024 * 1024
EXPECTED_PAGE_POINTS = (2880.0, 2160.0)
FORBIDDEN_IDENTITY = ("hoff", "rudi", "co-llab", "@")

CONCEPTS = {
    "Porchlight": {
        "prefix": "2-family",
        "pdf": ROOT / "output/pdf/BuildReady_2Family_Professional_Porchlight.pdf",
        "vector": ROOT / "boards/2-family/out/porchlight-board-vector.pdf",
        "html": ROOT / "boards/2-family/board/porchlight-board.html",
        "drawings": ("site.svg", "floor-1.svg", "floor-2.svg", "attic.svg", "section.svg"),
        "assets": (
            "renders/hero-no-step-v2.png",
            "renders/streetscape-paired-doors-v3.png",
            "ai-drawings/site.png",
            "ai-drawings/level-1.png",
            "ai-drawings/level-2.png",
            "ai-drawings/attic.png",
            "ai-drawings/section.png",
            "ai-drawings/PROMPTS.md",
        ),
        "required": ("PORCHLIGHT", "SITE PLAN", "LEVEL 1", "LEVEL 2", "ATTIC HALF-STORY", "1,686 SF"),
        "invariants": ("Two porch doors", "36-inch-clear reversed flights", "6'-8\" minimum", "emergency-escape window"),
        "stale": ("1,890 SF", "+/-740 SF", "+/-760 SF", "+/-390 SF", "EXT. STAIR"),
    },
    "Stackhouse": {
        "prefix": "3-family",
        "pdf": ROOT / "output/pdf/BuildReady_3Family_Professional_Stackhouse.pdf",
        "vector": ROOT / "boards/3-family/out/stackhouse-board-vector.pdf",
        "html": ROOT / "boards/3-family/board/stackhouse-board.html",
        "drawings": ("site.svg", "floor-1.svg", "floor-2.svg", "floor-3.svg", "section.svg"),
        "assets": (
            "renders/hero.png",
            "renders/streetscape.png",
            "ai-drawings/site.png",
            "ai-drawings/level-1.png",
            "ai-drawings/level-2.png",
            "ai-drawings/level-3.png",
            "ai-drawings/section.png",
            "ai-drawings/PROMPTS.md",
        ),
        "required": ("STACKHOUSE", "SITE PLAN", "LEVEL 1", "LEVEL 2", "LEVEL 3", "2,410 SF"),
        "invariants": ("Two-door logic", "one enclosed common stair", "6'-8\" minimum", "rear exit through a hall"),
        "stale": ("2,280 SF", "+/-820 SF", "EXT. STAIR"),
    },
    "Courtstack": {
        "prefix": "4-family",
        "pdf": ROOT / "output/pdf/BuildReady_4Family_Professional_Courtstack.pdf",
        "vector": ROOT / "boards/4-family/out/courtstack-board-vector.pdf",
        "html": ROOT / "boards/4-family/board/courtstack-board.html",
        "drawings": ("site.svg", "floor-1.svg", "floor-2.svg", "attic.svg", "section.svg"),
        "assets": (
            "renders/hero.png",
            "renders/streetscape.png",
            "ai-drawings/site.png",
            "ai-drawings/level-1.png",
            "ai-drawings/level-2.png",
            "ai-drawings/attic.png",
            "ai-drawings/section.png",
            "ai-drawings/PROMPTS.md",
        ),
        "required": ("COURTSTACK", "SITE PLAN", "LEVEL 1", "LEVEL 2", "ATTIC", "3,172"),
        "invariants": ("Four doors, two stairs", "two enclosed private upper-unit stairs", "6'-8\" minimum", "no-step route"),
        "stale": ("3,220 SF", "+/-610 SF", "+/-1,000 SF", "EXT. STAIR"),
    },
}


def check(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)
    print(f"PASS {message}")


def command(*args: str) -> str:
    return subprocess.run(args, check=True, text=True, capture_output=True).stdout


def pdf_text(pdf: Path, temp_dir: Path, name: str) -> str:
    output = temp_dir / f"{name}.txt"
    command("pdftotext", str(pdf), str(output))
    return output.read_text(encoding="utf-8")


def validate_pdf(name: str, config: dict, temp_dir: Path) -> None:
    pdf = config["pdf"]
    vector = config["vector"]
    check(pdf.exists(), f"{name}: officially named PDF exists")
    check(pdf.stat().st_size <= MAX_BYTES, f"{name}: PDF is at or below 25 MB")

    info = command("pdfinfo", str(pdf))
    check(re.search(r"^Pages:\s+1$", info, re.MULTILINE) is not None, f"{name}: PDF has exactly one page")
    match = re.search(r"^Page size:\s+([0-9.]+) x ([0-9.]+) pts$", info, re.MULTILINE)
    check(match is not None, f"{name}: PDF reports a physical page size")
    width, height = (float(value) for value in match.groups())
    check(
        abs(width - EXPECTED_PAGE_POINTS[0]) < 0.1 and abs(height - EXPECTED_PAGE_POINTS[1]) < 0.1,
        f"{name}: PDF is exactly 40 x 30 inches",
    )
    check(re.search(r"^Form:\s+none$", info, re.MULTILINE) is not None, f"{name}: PDF has no form")

    images = command("pdfimages", "-list", str(pdf))
    image_rows = [line for line in images.splitlines() if re.match(r"\s*1\s+\d+\s+image\s+12000\s+9000\b", line)]
    check(len(image_rows) == 1, f"{name}: PDF is one 12000 x 9000 raster image")
    check(re.search(r"\b300\s+300\b", image_rows[0]) is not None, f"{name}: flattened image is 300 dpi")
    check(not pdf_text(pdf, temp_dir, f"{name}-final").strip(), f"{name}: final PDF contains no live text")

    check(vector.exists(), f"{name}: internal vector proof exists")
    proof_text = pdf_text(vector, temp_dir, f"{name}-proof")
    for token in config["required"]:
        check(token.lower() in proof_text.lower(), f'{name}: proof contains "{token}"')
    for token in FORBIDDEN_IDENTITY:
        check(token not in proof_text.lower(), f'{name}: proof omits identifying token "{token}"')


def validate_sources(name: str, config: dict) -> None:
    prefix = config["prefix"]
    concept_root = ROOT / "boards" / prefix
    html_path = config["html"]
    check(html_path.exists(), f"{name}: self-contained board HTML exists")
    board_html = html_path.read_text(encoding="utf-8")
    visible_html = html_module.unescape(board_html)

    narrative_match = re.search(r'<div class="narr">(.*?)</div>', board_html, re.DOTALL)
    check(narrative_match is not None, f"{name}: concept narrative exists")
    narrative = html_module.unescape(re.sub(r"<[^>]+>", " ", narrative_match.group(1)))
    words = re.findall(r"\b[\w'-]+\b", narrative)
    check(len(words) <= 300, f"{name}: narrative is {len(words)} words (300 maximum)")

    for token in config["invariants"]:
        check(token.lower() in visible_html.lower(), f'{name}: board states invariant "{token}"')
    for token in config["stale"]:
        check(token.lower() not in visible_html.lower(), f'{name}: board omits stale condition "{token}"')
    for relative in config["assets"]:
        asset = concept_root / relative
        check(asset.exists() and asset.stat().st_size > 0, f"{name}: active asset exists: {asset.name}")
    for drawing in config["drawings"]:
        ET.parse(concept_root / "drawings" / drawing)
        print(f"PASS {name}: valid geometry reference: {drawing}")

    specs = sorted((ROOT / "asset-specs").glob(f"{prefix}-*.json"))
    check(bool(specs), f"{name}: asset specs found")
    for spec in specs:
        with spec.open(encoding="utf-8") as stream:
            data = json.load(stream)
        check(
            data.get("status") in {"generated", "final_candidate", "optional"},
            f"{name}: resolved status in {spec.name}",
        )


def main() -> int:
    try:
        with tempfile.TemporaryDirectory(prefix="buildready-validation-") as temp:
            temp_dir = Path(temp)
            for name, config in CONCEPTS.items():
                validate_pdf(name, config, temp_dir)
                validate_sources(name, config)
    except (AssertionError, OSError, subprocess.CalledProcessError, ET.ParseError, json.JSONDecodeError) as exc:
        print(f"FAIL {exc}", file=sys.stderr)
        return 1
    print("PASS All three BuildReady board packages satisfy automated readiness checks")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
