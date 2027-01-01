
from collections import defaultdict


def split_text(text: str, chunk_size: int = 1200, overlap: int = 200) -> list[str]:
    """Split text into overlapping chunks, preferring natural boundaries."""

    if chunk_size <= 0 or overlap < 0 or overlap >= chunk_size:
        raise ValueError("chunk_size must be positive and overlap must be smaller than chunk_size")

    text = text.strip()
    chunks = []
    start = 0

    while start < len(text):
        end = min(start + chunk_size, len(text))

        if end < len(text):
            # Prefer a paragraph boundary, then a sentence, then a space.
            minimum_end = start + int(chunk_size * 0.6)

            boundary = text.rfind("\n", minimum_end, end)

            if boundary == -1:
                boundary = max(
                    text.rfind(". ", minimum_end, end),
                    text.rfind("? ", minimum_end, end),
                    text.rfind("! ", minimum_end, end),
                )

            if boundary == -1:
                boundary = text.rfind(" ", minimum_end, end)

            if boundary != -1:
                end = boundary + 1

        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        if end >= len(text):
            break

        # Move backwards to preserve context in the next chunk.
        start = max(end - overlap, start + 1)

    return chunks


def chunk_documents(
    documents: list[dict],
    chunk_size: int = 1200,
    overlap: int = 200
) -> list[dict]:
    """Chunk extracted documents while preserving their metadata."""

    chunks = []
    chunk_counters = defaultdict(int)

    for document in documents:
        text = document["text"]
        metadata = document["metadata"]

        text_chunks = split_text(text, chunk_size, overlap)

        for chunk_text in text_chunks:
            source = metadata["source"]

            chunk_metadata = metadata.copy()
            chunk_metadata["chunk_index"] = chunk_counters[source]

            chunks.append({
                "text": chunk_text,
                "metadata": chunk_metadata
            })

            chunk_counters[source] += 1

    return chunks
