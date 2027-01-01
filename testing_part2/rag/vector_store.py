
import chromadb


class VectorStore:

    def __init__(
        self,
        persist_directory: str = "chroma_db",
        collection_name: str = "travel_knowledge"
    ):
        self.client = chromadb.PersistentClient(
            path=persist_directory
        )

        self.collection = self.client.get_or_create_collection(
            name=collection_name,
            metadata={"hnsw:space": "cosine"}
        )

    def add_chunks(
        self,
        chunks: list[dict],
        embeddings: list[list[float]]
    ) -> str:
        """Store chunks and embeddings, replacing the same source."""

        if len(chunks) != len(embeddings):
            raise ValueError("Chunks and embeddings must have the same length.")

        if not chunks:
            return "No chunks to store."

        sources = {
            chunk["metadata"]["source"]
            for chunk in chunks
        }

        if len(sources) != 1:
            raise ValueError(
                "Process one source document at a time."
            )

        source = sources.pop()

        ids = []
        documents = []
        metadatas = []

        for chunk in chunks:
            metadata = chunk["metadata"]

            chunk_id = (
                f"{source}::"
                f"{metadata.get('page') or 0}::"
                f"{metadata['chunk_index']}"
            )

            # ChromaDB doesn't accept None as metadata values.
            clean_metadata = {
                key: value
                for key, value in metadata.items()
                if value is not None
            }

            ids.append(chunk_id)
            documents.append(chunk["text"])
            metadatas.append(clean_metadata)

        # Remove the old version of this document.
        self.collection.delete(
            where={"source": source}
        )

        # Insert the new chunks and their embeddings.
        self.collection.upsert(
            ids=ids,
            embeddings=embeddings,
            documents=documents,
            metadatas=metadatas
        )

        return f"Stored {len(chunks)} chunks from {source}."

    def search(
        self,
        query_embedding: list[float],
        n_results: int = 5
    ) -> list[dict]:
        """Find the most relevant chunks for a query."""

        total_chunks = self.collection.count()

        if total_chunks == 0:
            return []

        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=min(n_results, total_chunks),
            include=[
                "documents",
                "metadatas",
                "distances"
            ]
        )

        matches = []

        for i in range(len(results["documents"][0])):
            matches.append({
                "text": results["documents"][0][i],
                "metadata": results["metadatas"][0][i],
                "distance": results["distances"][0][i]
            })

        return matches

    def count(self) -> int:
        """Return the number of stored chunks."""
        return self.collection.count()
