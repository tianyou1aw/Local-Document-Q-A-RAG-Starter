import chromadb
from transformers import pipeline

DB_DIR = "./chroma_db"
MODEL_ID = "Qwen/Qwen2.5-0.5B-Instruct"

print("Loading local model (downloads automatically on first run)...")
generator = pipeline("text-generation", model=MODEL_ID, device_map="auto")

def ask(question):
    client = chromadb.PersistentClient(path=DB_DIR)
    collection = client.get_collection(name="local_docs")

    results = collection.query(query_texts=[question], n_results=3)

    context = "\n\n---\n\n".join(results["documents"][0])
    sources = {meta["source"] for meta in results["metadatas"][0]}

    messages = [
        {"role": "system", "content": "Answer the user's question using ONLY the provided context."},
        {"role": "user", "content": f"Context:\n{context}\n\nQuestion: {question}"}
    ]

    output = generator(messages, max_new_tokens=256)
    answer = output[0]["generated_text"][-1]["content"]

    print(f"\nAnswer:\n{answer}")
    print(f"\nSources: {', '.join(sources)}")

if __name__ == "__main__":
    while True:
        q = input("\nAsk a question (or 'exit'): ")
        if q.lower() in ("exit", "quit"):
            break
        ask(q)
