"""Crop original instruction PDFs while retaining text and complete frames.

Optional maintenance tool; not required for compiling the template.
Requires pdfplumber and pypdf. Original full-page PDFs are not bundled.
"""

import argparse
from pathlib import Path

import pdfplumber
from pypdf import PdfReader, PdfWriter
from pypdf.generic import RectangleObject


def prepare_header(source: Path, destination: Path) -> None:
    with pdfplumber.open(source) as document:
        page = document.pages[0]
        # Exclude the running header above the instruction block and blank body.
        words = [word for word in page.extract_words() if 50 < word["top"] < 200]
        edges = [edge for edge in page.edges if 50 < edge["top"] < 200]
        if not words or not edges:
            raise ValueError(f"Missing instruction text or frame: {source}")
        objects = words + edges
        left = min(obj["x0"] for obj in objects) - 2
        right = max(obj["x1"] for obj in objects) + 2
        top = min(obj["top"] for obj in objects) - 2
        bottom = max(obj["bottom"] for obj in objects) + 2
        bounds = (left, page.height - bottom, right, page.height - top)

    result_page = PdfReader(source).pages[0]
    result_page.mediabox = RectangleObject(bounds)
    result_page.cropbox = RectangleObject(bounds)
    writer = PdfWriter()
    writer.add_page(result_page)
    writer.add_metadata({"/Title": f"English Wakate instruction header: {source.stem}"})
    writer.write(destination)
    print(f"{destination.name}: retained full frame; bounds={bounds}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source_dir", type=Path)
    parser.add_argument("output_dir", type=Path)
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    for number in range(1, 4):
        name = f"wakate_header_0{number}.pdf"
        prepare_header(args.source_dir / name, args.output_dir / name)


if __name__ == "__main__":
    main()
