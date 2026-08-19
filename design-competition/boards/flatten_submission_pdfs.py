#!/usr/bin/env python3
"""Flatten final competition boards to one 300-dpi raster page at 40 x 30 inches."""

from __future__ import annotations

import shutil
import subprocess
import tempfile
from pathlib import Path

from PIL import Image
from pypdf import PdfReader


ROOT = Path(__file__).resolve().parent.parent

SUBMISSIONS = [
    (
        ROOT / "output/pdf/BuildReady_2Family_Professional_Porchlight.pdf",
        ROOT / "boards/2-family/out/porchlight-board-vector.pdf",
    ),
    (
        ROOT / "output/pdf/BuildReady_3Family_Professional_Stackhouse.pdf",
        ROOT / "boards/3-family/out/stackhouse-board-vector.pdf",
    ),
    (
        ROOT / "output/pdf/BuildReady_4Family_Professional_Courtstack.pdf",
        ROOT / "boards/4-family/out/courtstack-board-vector.pdf",
    ),
]

EXPECTED_PIXELS = (12_000, 9_000)
EXPECTED_PAGE_POINTS = (2_880.0, 2_160.0)
MAX_BYTES = 25 * 1024 * 1024


def flatten(final_pdf: Path, vector_backup: Path) -> None:
    if not final_pdf.exists():
        raise FileNotFoundError(final_pdf)
    vector_backup.parent.mkdir(parents=True, exist_ok=True)
    if not vector_backup.exists():
        shutil.copy2(final_pdf, vector_backup)

    with tempfile.TemporaryDirectory(prefix="buildready-flatten-") as temp_dir:
        temp = Path(temp_dir)
        render_stem = temp / "page"
        subprocess.run(
            [
                "pdftocairo",
                "-f",
                "1",
                "-l",
                "1",
                "-singlefile",
                "-jpeg",
                "-jpegopt",
                "quality=90,progressive=y,optimize=y",
                "-r",
                "300",
                str(vector_backup),
                str(render_stem),
            ],
            check=True,
        )
        jpeg = render_stem.with_suffix(".jpg")
        with Image.open(jpeg) as image:
            if image.size != EXPECTED_PIXELS:
                raise ValueError(f"{final_pdf.name}: expected {EXPECTED_PIXELS}, got {image.size}")
            image.load()
            output = temp / "flattened.pdf"
            image.convert("RGB").save(
                output,
                "PDF",
                resolution=300.0,
                quality=90,
                optimize=True,
            )
        if output.stat().st_size > MAX_BYTES:
            raise ValueError(
                f"{final_pdf.name}: flattened file is {output.stat().st_size / 1024 / 1024:.1f} MB"
            )
        shutil.copy2(output, final_pdf)

    reader = PdfReader(final_pdf)
    if len(reader.pages) != 1:
        raise ValueError(f"{final_pdf.name}: expected one page")
    box = reader.pages[0].mediabox
    page_points = (round(float(box.width), 1), round(float(box.height), 1))
    if page_points != EXPECTED_PAGE_POINTS:
        raise ValueError(f"{final_pdf.name}: unexpected page size {page_points}")
    if reader.pages[0].extract_text().strip():
        raise ValueError(f"{final_pdf.name}: live text remains after flattening")
    print(
        f"flattened {final_pdf.name}: 12000 x 9000 px, "
        f"{final_pdf.stat().st_size / 1024 / 1024:.1f} MB"
    )


def main() -> None:
    for final_pdf, vector_backup in SUBMISSIONS:
        flatten(final_pdf, vector_backup)


if __name__ == "__main__":
    main()
