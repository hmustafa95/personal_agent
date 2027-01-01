
from rag.document_loader import load_document
from rag.chunker import chunk_documents
from rag.embeddings import EmbeddingModel
from rag.vector_store import VectorStore
from pathlib import Path

# Initialize components
embedding_model = EmbeddingModel()
vector_store = VectorStore()

# Load documents
for path in Path("knowledge_base/raw").rglob("*"):
    if path.suffix.lower() not in {".pdf", ".docx", ".txt"}:
        continue

    documents = load_document(str(path))
    chunks = chunk_documents(documents)
    if not chunks:
        continue

    embeddings = embedding_model.embed_texts(
        [chunk["text"] for chunk in chunks]
    )
    print(vector_store.add_chunks(chunks, embeddings))

# Test semantic search
question = "What beach holidays are available in Greece?"

query_embedding = embedding_model.embed_text(question)

results = vector_store.search(
    query_embedding,
    n_results=3
)

print("\nSearch results:")

for result in results:
    print("\n" + "=" * 50)
    print("Source:", result["metadata"]["source"])
    print("Page:", result["metadata"].get("page"))
    print("Distance:", round(result["distance"], 4))
    print("Text:", result["text"])
