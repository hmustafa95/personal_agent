
from rag.embeddings import EmbeddingModel
from rag.vector_store import VectorStore


class Retriever:

    def __init__(self):
        self.embedding_model = EmbeddingModel()
        self.vector_store = VectorStore()

    def retrieve(
        self,
        query: str,
        n_results: int = 5
    ) -> list[dict]:
        """Retrieve the most relevant chunks for a question."""

        if not query.strip():
            return []

        # Convert the user's question into a vector.
        query_embedding = self.embedding_model.embed_text(query)

        # Search the vector database.
        results = self.vector_store.search(
            query_embedding=query_embedding,
            n_results=n_results
        )

        # Convert cosine distance into a similarity score.
        for result in results:
            result["similarity"] = 1 - result["distance"]

        return results

    def build_context(
        self,
        results: list[dict]
    ) -> str:
        """Format retrieved chunks for the LLM."""

        if not results:
            return "No relevant information found in the knowledge base."

        context_parts = []

        for index, result in enumerate(results, start=1):
            metadata = result["metadata"]

            source = metadata.get("source", "Unknown source")
            page = metadata.get("page")

            source_info = f"Source: {source}"

            if page is not None:
                source_info += f", page {page}"

            context_parts.append(
                f"[Passage {index}]\n"
                f"{source_info}\n"
                f"{result['text']}"
            )

        return "\n\n".join(context_parts)

