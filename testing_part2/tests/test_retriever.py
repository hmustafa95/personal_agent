
from rag.retriever import Retriever

retriever = Retriever()

question = "Will there be a visit to Santorini?"

results = retriever.retrieve(
    query=question,
    n_results=5
)

print("Retrieved passages:", len(results))

for result in results:
    print("\n" + "=" * 50)
    print("Source:", result["metadata"].get("source"))
    print("Page:", result["metadata"].get("page"))
    print("Similarity:", round(result["similarity"], 4))
    print("Text:", result["text"])

print("\n\nCONTEXT FOR THE LLM")
print("=" * 50)

context = retriever.build_context(results)
print(context)
