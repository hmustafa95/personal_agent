
from rag.document_loader import load_document
from rag.chunker import chunk_documents
from rag.embeddings import EmbeddingModel
from rag.vector_store import VectorStore

# Initialize components
embedding_model = EmbeddingModel()
vector_store = VectorStore()

# Load document
documents = load_document(
    "knowledge_base/raw/destinations/group-travel-infosheet-greece-leadership-exploration.pdf"
)

# Split into chunks
chunks = chunk_documents(documents)

# Generate embeddings
texts = [chunk["text"] for chunk in chunks]
embeddings = embedding_model.embed_texts(texts)

# Store everything in ChromaDB
result = vector_store.add_chunks(chunks, embeddings)

print(result)
print("Total stored chunks:", vector_store.count())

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
