import re
import unicodedata


def clean_text(text: str) -> str:
    text = unicodedata.normalize("NFKC", text)  # fixes ligatures and odd spaces
    text = re.sub(r"(\w)-\n(\w)", r"\1\2", text)  # re-joins words cut at line ends
    text = "".join(c for c in text if c.isprintable() or c in "\n\t")
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\s*\n\s*", "\n", text)
    return text.strip()


def clean_pages(pages: list[dict]) -> list[dict]:
    """Clean every page and drop the empty ones."""
    cleaned = [{**page, "text": clean_text(page["text"])} for page in pages]
    return [page for page in cleaned if page["text"]]
