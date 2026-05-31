import requests

class LLM:
    def __init__(self, model="mistral"):
        self.model = model

    def generate(self, query, context_chunks):
        context = "\n".join(context_chunks)
        prompt = f"Answer using this context:\n{context}\n\nQuestion: {query}\nAnswer:"
        resp = requests.post(
            "http://localhost:11434/api/generate",
            json={"model": self.model, "prompt": prompt}
        )
        return resp.json()["response"]