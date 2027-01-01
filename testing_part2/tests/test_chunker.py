
from rag.document_loader import load_document
from rag.chunker import chunk_documents

documents = load_document(
    "knowledge_base/raw/destinations/group-travel-infosheet-greece-leadership-exploration.pdf"
)

chunks = chunk_documents(
    documents,
    chunk_size=1200,
    overlap=200
)

print(f"Total chunks: {len(chunks)}")

for chunk in chunks:
    print("\n" + "=" * 50)
    print("Metadata:", chunk["metadata"])
    print("Characters:", len(chunk["text"]))
    print("Text:", chunk["text"][:300])
