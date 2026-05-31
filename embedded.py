import requests

def embed_chunks(chunks, model="nomic-embed-text"):
    embeddings = []

    for chunk in chunks:
        response = requests.post(
            "http://localhost:11434/api/embeddings",
            json={
                "model": model,
                "prompt": chunk
            }
        )

        data = response.json()
        embeddings.append(data["embedding"])

    return embeddings