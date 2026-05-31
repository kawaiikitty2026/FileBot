from pdfReader import read_pdf
from chunker import chunk_text
from embedded import embed_chunks
from pinecone import Pinecone

pdf_path = r"resource\Artificial Intelligence Overview.pdf"

text = read_pdf(pdf_path)

chunks = chunk_text(text)
print(f"Created {len(chunks)} chunks")

embeddings = embed_chunks(chunks)
print(f"Generated {len(embeddings)} embeddings")

pc = Pinecone(api_key="YOUR_PINECONE_API_KEY")
index = pc.Index("filebot")

vectors = []

for i, embedding in enumerate(embeddings):
    vectors.append({
        "id": f"chunk-{i}",
        "values": embedding,
        "metadata": {
            "text": chunks[i]
        }
    })

index.upsert(vectors=vectors)

print(f"Uploaded {len(vectors)} vectors to Pinecone")