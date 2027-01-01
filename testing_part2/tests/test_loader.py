from rag.document_loader import load_document

documents = load_document(
    "knowledge_base/raw/destinations/group-travel-infosheet-greece-leadership-exploration.pdf"
)

for document in documents:

    print("\nMetadata:")
    print(document["metadata"])

    print("\nExtracted text:")
    print(document["text"][:500])