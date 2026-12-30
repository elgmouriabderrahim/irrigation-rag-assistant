from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter

from app.core.config import settings


def chunk_pages(pages: list[dict]) -> list[Document]:
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=settings.chunk_size, chunk_overlap=settings.chunk_overlap
    )
    chunks = []
    for page in pages:
        for index, text in enumerate(splitter.split_text(page["text"])):
            metadata = {"source": page["source"], "page": page["page"], "chunk": index}
            chunk_id = f"{page['source']}-p{page['page']}-c{index}"
            chunks.append(Document(page_content=text, metadata=metadata, id=chunk_id))
    return chunks
