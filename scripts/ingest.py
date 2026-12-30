from pathlib import Path

from app.services.chunker import chunk_pages
from app.services.cleaner import clean_pages
from app.services.pdf_loader import load_pdf
from app.services.vector_store import add_chunks, get_vector_store


def main():
    files = sorted(Path("data/pdfs").glob("*.pdf"))
    if not files:
        raise SystemExit("No PDF found in data/pdfs/")
    store = get_vector_store()
    for path in files:
        chunks = chunk_pages(clean_pages(load_pdf(path)))
        print(f"{path.name}: {add_chunks(store, chunks)} chunks")


if __name__ == "__main__":
    main()
