from pathlib import Path

from pypdf import PdfReader


def load_pdf(path: str | Path) -> list[dict]:
    """One dict per page: text, source file name and page number."""
    reader = PdfReader(path)
    return [
        {"text": page.extract_text() or "", "source": Path(path).name, "page": number}
        for number, page in enumerate(reader.pages, start=1)
    ]
