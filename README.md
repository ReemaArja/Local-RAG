# Local RAG

![Python](https://img.shields.io/badge/Python-3.11-blue)
![RAG](https://img.shields.io/badge/RAG-Local-success)
![LLM](https://img.shields.io/badge/LLM-Phi--3.5-orange)
![License](https://img.shields.io/badge/License-MIT-green)

# Local RAG

A lightweight **Retrieval-Augmented Generation (RAG)** system built with Python that allows users to ask questions about their own documents using a local Large Language Model (LLM).

The project indexes PDF, DOCX, Markdown, and TXT files, retrieves the most relevant document chunks using semantic search, and generates answers grounded in the retrieved context.

---

## Features

- Semantic search using Sentence Transformers
- Cosine similarity retrieval
- Local LLM integration (Microsoft Foundry Local)
- Supports:
  - PDF
  - DOCX
  - TXT
  - Markdown
- Automatic document chunking
- SQLite vector storage
- Clean and modular architecture
- Fully offline after model setup

---

## Project Architecture

```
Document
     │
     ▼
Document Reader
     │
     ▼
Chunking
     │
     ▼
Embedding Model
(all-MiniLM-L6-v2)
     │
     ▼
SQLite Vector Store
     │
     ▼
Retriever
(Cosine Similarity)
     │
     ▼
Prompt Builder
     │
     ▼
Local LLM
(Phi-3.5 Mini)
     │
     ▼
Answer
```

---

## Technologies

- Python
- Sentence Transformers
- NumPy
- SQLite
- PyMuPDF
- python-docx
- OpenAI SDK
- Microsoft Foundry Local
- Phi-3.5 Mini

---

## Project Structure

```
Local-RAG/
│
├── database/
│   └── rag.db
│
├── docs/
│
├── src/
│   ├── chatbot.py
│   ├── chunker.py
│   ├── config.py
│   ├── document_reader.py
│   ├── embeddings.py
│   ├── ingest.py
│   ├── main.py
│   ├── prompt_builder.py
│   ├── retriever.py
│   └── vector_store.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/ReemaArja/Local-RAG.git
cd Local-RAG
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Start your local LLM server (Microsoft Foundry Local), then run:

```bash
python src/main.py
```

---

## Workflow

1. Select a document.
2. Extract the document text.
3. Split the document into chunks.
4. Generate embeddings.
5. Store embeddings in SQLite.
6. Retrieve the most relevant chunks using cosine similarity.
7. Build a prompt.
8. Generate the final answer using the local LLM.

---

## Example

**Question**

```
Tell me about the internship at Lotus AI Solutions.
```

**Answer**

```
Reema Arja worked as an Artificial Intelligence Intern at Lotus AI Solutions
from December 2025 to February 2026, where she developed predictive models
using KNIME and Python, processed large datasets, and evaluated machine
learning models.
```

---

## Future Improvements

- FAISS vector database support
- Metadata filtering
- Hybrid search
- Token-based chunking
- Cross-encoder reranking
- Multi-document retrieval
- Source citation
- Web interface (Streamlit)

---

## Author

**Reema Arja**

Artificial Intelligence Engineering Student

GitHub:
https://github.com/ReemaArja

LinkedIn:
https://www.linkedin.com/in/reema-arja-358705251/
---

