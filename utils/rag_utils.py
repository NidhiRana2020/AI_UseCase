# utils/rag_utils.py
from dataclasses import dataclass
from typing import List, Dict, Any, Iterable
import math


@dataclass
class DocumentChunk:
    text: str
    metadata: Dict[str, Any]
    embedding: List[float]


def chunk_text(text: str, chunk_size: int = 800, overlap: int = 200) -> List[str]:
    """
    Simple character-based chunker for RAG.
    """
    if not text:
        return []

    chunks = []
    start = 0
    length = len(text)

    while start < length:
        end = min(start + chunk_size, length)
        chunk = text[start:end]
        chunks.append(chunk)
        if end == length:
            break
        start = end - overlap

    return chunks


def build_vector_index(
    documents: Dict[str, str],
    embedding_model,
) -> List[DocumentChunk]:
    """
    Given {filename: text}, build an in-memory vector index using embeddings.
    """
    index: List[DocumentChunk] = []

    for fname, txt in documents.items():
        chunks = chunk_text(txt)
        if not chunks:
            continue

        # LangChain embeddings embed_documents takes a list of strings
        embeddings = embedding_model.embed_documents(chunks)

        for chunk_text_value, emb in zip(chunks, embeddings):
            index.append(
                DocumentChunk(
                    text=chunk_text_value,
                    metadata={"source": fname},
                    embedding=emb,
                )
            )

    return index


def _cosine_similarity(vec_a: List[float], vec_b: List[float]) -> float:
    """
    Compute cosine similarity between two vectors.
    """
    if not vec_a or not vec_b or len(vec_a) != len(vec_b):
        return 0.0

    dot = 0.0
    norm_a = 0.0
    norm_b = 0.0

    for a, b in zip(vec_a, vec_b):
        dot += a * b
        norm_a += a * a
        norm_b += b * b

    if norm_a == 0.0 or norm_b == 0.0:
        return 0.0

    return dot / (math.sqrt(norm_a) * math.sqrt(norm_b))


def retrieve_relevant_chunks(
    query: str,
    embedding_model,
    index: List[DocumentChunk],
    top_k: int = 4,
) -> List[DocumentChunk]:
    """
    Return top_k chunks from the index most similar to the query.
    """
    if not index:
        return []

    query_embedding = embedding_model.embed_query(query)
    scored = []

    for chunk in index:
        sim = _cosine_similarity(query_embedding, chunk.embedding)
        scored.append((sim, chunk))

    scored.sort(key=lambda x: x[0], reverse=True)
    top = [chunk for _, chunk in scored[:top_k]]
    return top
