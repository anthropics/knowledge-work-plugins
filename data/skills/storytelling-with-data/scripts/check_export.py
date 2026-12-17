"""Check a PNG or PDF before delivery. Requires Pillow for PNG or PyMuPDF for PDF."""
from argparse import ArgumentParser
import json
from pathlib import Path
import sys
import unicodedata


def clean(text):
    return " ".join(unicodedata.normalize("NFKC", text).split()).casefold()


def check(path, size=None, pages=None, expected=()):
    errors, dimensions, texts = [], [], []
    if path.suffix.lower() == ".png":
        from PIL import Image
        with Image.open(path) as im:
            if im.format != "PNG":
                raise ValueError("Expected PNG content")
            im.load()
            dimensions.append(list(im.size))
            rgba = im.convert("RGBA")
            background = Image.new("RGBA", im.size, "white")
            if all(lo == hi for lo, hi in Image.alpha_composite(background, rgba).getextrema()):
                errors.append("Uniform image on white")
        if expected:
            errors.append("PNG text needs manual inspection")
    elif path.suffix.lower() == ".pdf":
        import fitz
        with fitz.open(path) as doc:
            if not doc.is_pdf or doc.needs_pass or not doc.page_count:
                raise ValueError("Expected a readable, nonempty PDF")
            for page in doc:
                dimensions.append([round(page.rect.width, 2), round(page.rect.height, 2)])
                text = page.get_text()
                texts.append(text)
                if not text.strip() or "\ufffd" in text:
                    errors.append(f"Page {page.number+1} has missing or unreadable text")
                page.get_pixmap(matrix=fitz.Matrix(.5, .5))
        for phrase in expected:
            if not any(clean(phrase) in clean(t) for t in texts):
                errors.append("Missing text: " + phrase)
    else:
        raise ValueError("Use a PNG or PDF")
    if pages is not None and len(dimensions) != pages:
        errors.append("Unexpected page count")
    if size and any(list(size) != dim for dim in dimensions):
        errors.append("Unexpected size")
    return {"file": path.name, "dimensions": dimensions, "errors": errors, "ok": not errors}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--size", type=float, nargs=2, help="width height in PNG pixels or PDF points")
    parser.add_argument("--pages", type=int)
    parser.add_argument("--expect", action="append", default=[], help="repeat for each expected PDF phrase")
    args = parser.parse_args()
    try:
        result = check(args.file, args.size, args.pages, args.expect)
    except Exception as exc:
        result = {"ok": False, "errors": [str(exc)]}
    print(json.dumps(result, ensure_ascii=False))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
