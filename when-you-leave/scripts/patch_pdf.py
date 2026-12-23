#!/usr/bin/env python3
"""Apply clinical copy fixes to the fillable PDF. Keeps existing form fields."""

from pathlib import Path

import pymupdf
from pypdf import PdfReader, PdfWriter
from pypdf.generic import BooleanObject, NameObject

SRC = Path(
    "/home/ubuntu/.cursor/projects/agent-repos-happycare/uploads/"
    "What_Happens_When_You_Leave_81b8.pdf"
)
OUT = Path("/opt/cursor/artifacts/What_Happens_When_You_Leave.pdf")
LOCAL_OUT = Path(__file__).resolve().parents[1] / "private" / "What_Happens_When_You_Leave.pdf"

FONT = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
FONT_BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
INK = (0x23 / 255, 0x15 / 255, 0x19 / 255)


def replace_span(page, needle, new, fontfile, size, color=INK):
    hits = page.search_for(needle)
    if not hits:
        raise SystemExit(f"not found on page {page.number + 1}: {needle!r}")
    for rect in hits:
        page.add_redact_annot(rect, fill=(1, 1, 1))
    page.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE)
    for rect in hits:
        page.insert_text(
            (rect.x0, rect.y1 - 1.15),
            new,
            fontfile=fontfile,
            fontsize=size,
            color=color,
        )


def main():
    if not SRC.exists():
        raise SystemExit(f"missing source PDF: {SRC}")

    doc = pymupdf.open(SRC)

    replace_span(
        doc[1],
        "Pages 6 to 8. If your dog panics, do not leave them alone",
        "Page 6. If your dog panics, do not leave them alone",
        FONT,
        11,
    )
    doc[4].insert_text(
        (48, 128),
        "Count whining under Bark or howl.",
        fontfile=FONT,
        fontsize=11,
        color=INK,
    )
    doc[5].insert_text(
        (48, 706),
        "If 4 is from injury or an escape attempt, stop logging and call your vet now.",
        fontfile=FONT,
        fontsize=10,
        color=INK,
    )
    replace_span(
        doc[6],
        "Aimed at toys, trash, or food",
        "Aimed at toys, trash, or food, not the door",
        FONT,
        10.5,
    )
    doc[10].insert_text(
        (48, 684),
        "A pet poison hotline can also help if you cannot reach a clinic.",
        fontfile=FONT,
        fontsize=10.5,
        color=INK,
    )
    replace_span(
        doc[12],
        "Bain M. Separation Anxiety in Dogs. Today's Veterinary Practice, May/June 2025.",
        "Bain M. Algorithmic Approach: Separation Anxiety in Dogs. Today's Veterinary Practice, May/June 2025.",
        FONT,
        10,
    )
    replace_span(
        doc[12],
        "toolkit: canine separation anxiety. aaha.org",
        "toolkit sample case: canine separation anxiety. aaha.org",
        FONT,
        11,
    )

    LOCAL_OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    tmp = LOCAL_OUT.with_suffix(".tmp.pdf")
    doc.save(tmp, deflate=True, garbage=4)
    doc.close()

    reader = PdfReader(str(tmp))
    writer = PdfWriter()
    writer.append(reader)
    if "/AcroForm" in writer._root_object:
        writer._root_object["/AcroForm"][NameObject("/NeedAppearances")] = BooleanObject(True)
    for dest in (LOCAL_OUT, OUT):
        with dest.open("wb") as fh:
            writer.write(fh)
    tmp.unlink()
    print(f"wrote {LOCAL_OUT}")
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
