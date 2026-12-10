import os
import chromadb

DOCS_DIR = "./docs"
DB_DIR = "./chroma_db"

def chunk_text(text, chunk_size=500, overlap=100):
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start += chunk_size - overlap
    return chunks

def main():
    client = chromadb.PersistentClient(path=DB_DIR)
    collection = client.get_or_create_collection(name="local_docs")

    for filename in os.listdir(DOCS_DIR):
        if not filename.endswith((".txt", ".md")):
            continue
        filepath = os.path.join(DOCS_DIR, filename)
        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()

        chunks = chunk_text(content)
        ids = [f"{filename}_chunk_{i}" for i in range(len(chunks))]
        metadatas = [{"source": filename} for _ in chunks]

        collection.upsert(
            ids=ids,
            documents=chunks,
            metadatas=metadatas
        )
        print(f"Indexed {len(chunks)} chunks from {filename}")

if __name__ == "__main__":
    main()
