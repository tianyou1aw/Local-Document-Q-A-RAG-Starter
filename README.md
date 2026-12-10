# Local Document Q&A (RAG Starter)

A minimal, 100% pure-Python Retrieval-Augmented Generation (RAG) starter using ChromaDB and Hugging Face Transformers with no external apps or API keys required.

## Quickstart
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Index the sample document (or drop your own `.txt` / `.md` files into `docs/`):
   ```bash
   python ingest.py
   ```
3. Ask questions:
   ```bash
   python query.py
   ```
