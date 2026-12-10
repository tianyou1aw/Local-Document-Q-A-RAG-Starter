import os
import chromadb
from pypdf import PdfReader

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

def read_file(filepath):
    if filepath.endswith(".pdf"):
        reader = PdfReader(filepath)
        return "\n".join(page.extract_text() or "" for page in reader.pages)
    with open(filepath, "r", encoding="utf-8") as f:
        return f.read()

def main():
    client = chromadb.PersistentClient(path=DB_DIR)
    collection = client.get_or_create_collection(name="local_docs")

    for filename in os.listdir(DOCS_DIR):
        if not filename.endswith((".txt", ".md", ".pdf")):
            continue
        filepath = os.path.join(DOCS_DIR, filename)
        content = read_file(filepath)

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

