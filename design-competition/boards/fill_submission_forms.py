#!/usr/bin/env python3
"""Create project-prefilled, still-interactive submission form drafts."""

from __future__ import annotations

import html
import re
import textwrap
from pathlib import Path

from pypdf import PdfReader, PdfWriter
from pypdf.generic import NameObject, NumberObject


ROOT = Path(__file__).resolve().parent.parent
TEMPLATE = ROOT / "BuildReady-Submission-Form.pdf"
OUTPUT_DIR = ROOT / "output" / "forms"

AI_DISCLOSURE = (
    "AI was used for iterative concept visualization and presentation rendering, "
    "including architectural drawings and exterior imagery developed from team-defined "
    "reference geometry and prompts. The submitting team established and reviewed the "
    "layouts, unit program, circulation, stairs, doors, dimensions, narrative, and final "
    "design selections."
)

FORMS = {
    "Porchlight": {
        "category": "2-Family",
        "units": "2",
        "unit_mix": "1 x 1BR / 1BA, approx. 650 SF; 1 x 2BR / 1.5BA, approx. 1,036 SF over Level 2 + attic.",
        "html": ROOT / "boards/2-family/board/porchlight-board.html",
        "output": "BuildReady_2Family_Professional_Porchlight_SubmissionForm_DRAFT.pdf",
    },
    "Stackhouse": {
        "category": "3-Family",
        "units": "3",
        "unit_mix": "Flat A: 2BR / 1BA, approx. 870 SF; Flat B: 2BR / 1BA, approx. 900 SF; Flat C: 1BR / 1BA, approx. 640 SF.",
        "html": ROOT / "boards/3-family/board/stackhouse-board.html",
        "output": "BuildReady_3Family_Professional_Stackhouse_SubmissionForm_DRAFT.pdf",
    },
    "Courtstack": {
        "category": "4-Family",
        "units": "4",
        "unit_mix": "Flats 1 + 2: each 1BR / 1BA, approx. 550 SF; Flats 3 + 4: each 2BR / 1.5BA, approx. 1,036 gross SF over Level 2 + attic.",
        "html": ROOT / "boards/4-family/board/courtstack-board.html",
        "output": "BuildReady_4Family_Professional_Courtstack_SubmissionForm_DRAFT.pdf",
    },
}


def narrative_from_board(path: Path) -> str:
    source = path.read_text(encoding="utf-8")
    match = re.search(r'<div class="narr">(.*?)</div>', source, re.DOTALL)
    if match is None:
        raise ValueError(f"Narrative missing from {path}")
    paragraphs = re.findall(r"<p>(.*?)</p>", match.group(1), re.DOTALL)
    return "\n\n".join(
        re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", paragraph))).strip()
        for paragraph in paragraphs
    )


def wrap_field(value: str, width: int) -> str:
    return "\n\n".join(
        textwrap.fill(
            paragraph,
            width=width,
            break_long_words=False,
            break_on_hyphens=False,
        )
        for paragraph in value.split("\n\n")
    )


def set_multiline_flags(writer: PdfWriter) -> None:
    multiline = {"Concept Narrative", "Unit Mix", "AI Text"}
    for page in writer.pages:
        for annotation_ref in page.get("/Annots", []):
            annotation = annotation_ref.get_object()
            if annotation.get("/T") not in multiline:
                continue
            flags = int(annotation.get("/Ff", 0)) | 4096
            annotation[NameObject("/Ff")] = NumberObject(flags)


def update(writer: PdfWriter, values: dict[str, str], font_size: float) -> None:
    styled_values = {
        name: (value, "/Helv", font_size)
        for name, value in values.items()
    }
    for page in writer.pages:
        writer.update_page_form_field_values(
            page,
            styled_values,
            auto_regenerate=False,
        )


def check_ai_box(writer: PdfWriter) -> None:
    for page in writer.pages:
        writer.update_page_form_field_values(
            page,
            {"AI": "/Yes"},
            auto_regenerate=False,
        )


def build_form(name: str, config: dict) -> Path:
    reader = PdfReader(TEMPLATE)
    writer = PdfWriter()
    writer.clone_document_from_reader(reader)
    set_multiline_flags(writer)

    update(writer, {"Submission Category": config["category"]}, 9)
    update(writer, {"Concept Name": name, "Number of Units": config["units"]}, 9)
    update(writer, {"Concept Narrative": wrap_field(narrative_from_board(config["html"]), 135)}, 5)
    update(writer, {"Unit Mix": wrap_field(config["unit_mix"], 95)}, 7)
    check_ai_box(writer)
    update(writer, {"AI Text": wrap_field(AI_DISCLOSURE, 100)}, 7)

    output = OUTPUT_DIR / config["output"]
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("wb") as stream:
        writer.write(stream)
    return output


def main() -> None:
    for name, config in FORMS.items():
        output = build_form(name, config)
        print(f"wrote {output} ({output.stat().st_size / 1024:.0f} KB)")


if __name__ == "__main__":
    main()
