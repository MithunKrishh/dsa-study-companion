"""Document loading, chunking, embedding, and retrieval for the DSA companion."""
from pathlib import Path
from typing import List

from langchain_core.documents import Document
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from pypdf import PdfReader

KNOWLEDGE_BASE = Path(__file__).parent / "knowledge_base"
EMBED_MODEL = "gemini-embedding-001"
CHUNK_SIZE = 900
CHUNK_OVERLAP = 140
TOP_K = 4
FALLBACK = "I don't have that information in the documents."


def _read_pdf(path: Path) -> str:
    reader = PdfReader(str(path))
    return "\n".join(page.extract_text() or "" for page in reader.pages)


def load_documents(folder: Path = KNOWLEDGE_BASE) -> List[Document]:
    """Load Markdown, text, and text-based PDF files from knowledge_base/."""
    documents: List[Document] = []
    for path in sorted(folder.glob("**/*")):
        if not path.is_file():
            continue
        suffix = path.suffix.lower()
        try:
            if suffix in {".md", ".txt"}:
                content = path.read_text(encoding="utf-8")
            elif suffix == ".pdf":
                content = _read_pdf(path)
            else:
                continue
        except Exception as exc:
            raise RuntimeError(f"Could not read {path.name}: {exc}") from exc

        if content.strip():
            documents.append(
                Document(
                    page_content=content,
                    metadata={"source": path.name, "file_path": str(path)},
                )
            )
    return documents


def build_vector_store(api_key: str) -> InMemoryVectorStore:
    """Build an in-memory vector index from the project's knowledge-base files."""
    raw_docs = load_documents()
    if len(raw_docs) < 3:
        raise ValueError(
            "Add at least three readable .md, .txt, or text-based .pdf files to knowledge_base/."
        )
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        add_start_index=True,
    )
    chunks = splitter.split_documents(raw_docs)
    for index, chunk in enumerate(chunks, start=1):
        chunk.metadata["chunk_id"] = index

    embeddings = GoogleGenerativeAIEmbeddings(
        model=EMBED_MODEL,
        google_api_key=api_key,
    )
    store = InMemoryVectorStore(embeddings)
    store.add_documents(chunks)
    return store


def retrieve_context(store: InMemoryVectorStore, question: str, k: int = TOP_K):
    """Return retrieved passages and compact source labels."""
    docs = store.similarity_search(question, k=k)
    sources = []
    context_parts = []
    for index, doc in enumerate(docs, start=1):
        source = doc.metadata.get("source", "unknown")
        chunk_id = doc.metadata.get("chunk_id", "?")
        sources.append(
            {"id": index, "source": source, "chunk": chunk_id}
        )
        context_parts.append(
            f"[{index}] Source: {source} (chunk {chunk_id})\n{doc.page_content}"
        )
    return "\n\n---\n\n".join(context_parts), sources
