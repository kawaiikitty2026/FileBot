from pinecone import Pinecone
from ollama import embeddings, chat

# Pinecone setup
pc = Pinecone(api_key="YOUR_PINECONE_API_KEY")
index = pc.Index("filebot")

# User query
query = input("Ask a question: ")

# Create embedding for the query
response = embeddings(
    model="nomic-embed-text",
    prompt=query
)

query_embedding = response["embedding"]

# Search Pinecone
results = index.query(
    vector=query_embedding,
    top_k=3,
    include_metadata=True
)

# Build context
context = "\n\n".join(
    match["metadata"]["text"]
    for match in results["matches"]
)

# Send context to Ollama
response = chat(
    model="llama3",
    messages=[
        {
            "role": "system",
            "content": f"""
Use only the provided context to answer.

Context:
{context}

If the answer is not found in the context, say:
'I could not find that information in the document.'
"""
        },
        {
            "role": "user",
            "content": query
        }
    ]
)

print("\nAnswer:")
print(response["message"]["content"])