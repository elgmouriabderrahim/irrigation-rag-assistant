from pypdf import PdfWriter

from app.core.config import settings
from app.services.chunker import chunk_pages
from app.services.cleaner import clean_pages, clean_text
from app.services.pdf_loader import load_pdf


def test_pdf_extraction(tmp_path):
    writer = PdfWriter()
    writer.add_blank_page(width=200, height=200)
    path = tmp_path / "blank.pdf"
    writer.write(path)
    assert load_pdf(path) == [{"text": "", "source": "blank.pdf", "page": 1}]


def test_cleaning():
    assert clean_text("irri-\ngation   water\x00\n\n\n ok ") == "irrigation water\nok"


def test_empty_pages_removed():
    assert clean_pages([{"text": "  \n ", "source": "a", "page": 1}]) == []


def test_chunking_and_metadata():
    chunks = chunk_pages([{"text": "water " * 500, "source": "a.pdf", "page": 3}])
    assert len(chunks) > 1
    assert all(len(c.page_content) <= settings.chunk_size for c in chunks)
    assert chunks[1].metadata == {"source": "a.pdf", "page": 3, "chunk": 1}
