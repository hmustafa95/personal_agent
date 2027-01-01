
from rag.document_loader import load_document
from rag.chunker import chunk_documents
from rag.embeddings import EmbeddingModel

# Load and chunk a document
documents = load_document(
    "knowledge_base/raw/destinations/group-travel-infosheet-greece-leadership-exploration.pdf"
)

chunks = chunk_documents(documents)

# Load embedding model
embedding_model = EmbeddingModel()

# Generate vectors
texts = [chunk["text"] for chunk in chunks]
vectors = embedding_model.embed_texts(texts)

print("Number of chunks:", len(chunks))
print("Number of vectors:", len(vectors))
print("Vector dimensions:", len(vectors[0]))

print("\nFirst vector:")
print(vectors[0][:10])
