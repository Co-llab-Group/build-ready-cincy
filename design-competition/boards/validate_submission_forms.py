#!/usr/bin/env python3
"""Validate project-prefilled BuildReady submission form drafts."""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

from pypdf import PdfReader


ROOT = Path(__file__).resolve().parent.parent
FORMS = {
    "Porchlight": (
        ROOT / "output/forms/BuildReady_2Family_Professional_Porchlight_SubmissionForm_DRAFT.pdf",
        "2-Family",
        "2",
    ),
    "Stackhouse": (
        ROOT / "output/forms/BuildReady_3Family_Professional_Stackhouse_SubmissionForm_DRAFT.pdf",
        "3-Family",
        "3",
    ),
    "Courtstack": (
        ROOT / "output/forms/BuildReady_4Family_Professional_Courtstack_SubmissionForm_DRAFT.pdf",
        "4-Family",
        "4",
    ),
}


def check(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)
    print(f"PASS {message}")


def validate(name: str, path: Path, category: str, unit_count: str) -> None:
    check(path.exists(), f"{name}: form draft exists")
    info = subprocess.run(
        ["pdfinfo", str(path)],
        check=True,
        text=True,
        capture_output=True,
    ).stdout
    check(re.search(r"^Pages:\s+2$", info, re.MULTILINE) is not None, f"{name}: form has two pages")
    check(re.search(r"^Form:\s+AcroForm$", info, re.MULTILINE) is not None, f"{name}: form remains interactive")

    fields = PdfReader(path).get_fields() or {}
    expected = {
        "Submission Category": category,
        "Concept Name": name,
        "Number of Units": unit_count,
        "AI": "/Yes",
    }
    for field, value in expected.items():
        check(fields[field].get("/V") == value, f"{name}: {field} is {value}")

    narrative = str(fields["Concept Narrative"].get("/V", ""))
    narrative_words = re.findall(r"\b[\w'-]+\b", narrative)
    check(1 <= len(narrative_words) <= 300, f"{name}: narrative is {len(narrative_words)} words")
    check(bool(str(fields["Unit Mix"].get("/V", "")).strip()), f"{name}: unit mix is filled")
    check(bool(str(fields["AI Text"].get("/V", "")).strip()), f"{name}: AI declaration is filled")

    for field in ("Contact First Name", "Contact Last Name", "Contact Email", "Team Members", "Location"):
        check(not str(fields[field].get("/V", "")).strip(), f"{name}: participant field remains for user: {field}")
    for field in ("Original Work", "Rights to submitted materials", "Terms and Conditions"):
        check(fields[field].get("/V") not in {"/Yes", "/On"}, f"{name}: legal affirmation remains unchecked: {field}")


def main() -> int:
    try:
        for name, (path, category, units) in FORMS.items():
            validate(name, path, category, units)
    except (AssertionError, OSError, subprocess.CalledProcessError) as exc:
        print(f"FAIL {exc}", file=sys.stderr)
        return 1
    print("PASS All three submission form drafts are project-prefilled and awaiting user-controlled fields")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
