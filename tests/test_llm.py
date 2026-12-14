from src.rag.rag_pipeline import search_knowledge_base
from src.llm.llm_client import generate_answer
from pathlib import Path

question = input("Enter your question: ")


# Retrieve relevant knowledge
context, documents = search_knowledge_base(
    question
)


# Generate answer
answer = generate_answer(
    question,
    context
)


print("\nAI Support Engineer:\n")
print(answer)

for i, document in enumerate(documents, start=1):
    source_name = Path(document['source']).name
    print(f"{i}. {source_name}")


print("\nSources:\n")

