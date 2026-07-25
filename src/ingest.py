import json
from pathlib import Path

from tqdm import tqdm

from config import DATABASE_PATH
from vector_store import VectorStore
from embeddings import embedding_model
from document_reader import read_document
from chunker import chunk_text

# غيّريها إلى True إذا أردت رؤية الـ Chunks
DEBUG = False


def ingest(file_path: str):

    store = VectorStore(str(DATABASE_PATH))

    try:
        store.create_table()
        store.clear_documents()

        print("\nReading document...")
        text = read_document(file_path)

        print("Creating chunks...")
        chunks = chunk_text(text)

        source = Path(file_path).name

        print(f"\nDocument: {source}")
        print(f"Created {len(chunks)} chunks.\n")

        if not chunks:
            print("No text could be extracted from this document. Nothing to index.")
            return

        if DEBUG:
            preview = min(3, len(chunks))

            for i in range(preview):
                print("=" * 60)
                print(f"Chunk {i + 1}")
                print("=" * 60)
                print(chunks[i][:300])
                print()

        print("Creating embeddings...")

        # embed_batch() replaces the direct embedding_model.model.encode(...)
        # call that used to duplicate embed()'s kwargs here.
        embeddings = embedding_model.embed_batch(chunks)

        print("Saving to database...")

        for chunk, embedding in tqdm(
            zip(chunks, embeddings),
            total=len(chunks),
            desc="Indexing"
        ):
            store.insert_document(
                text=chunk,
                source=source,
                embedding=json.dumps(embedding.tolist())
            )

        print("\nDocument indexed successfully.")

    except (FileNotFoundError, ValueError) as e:
        # Raised by read_document() for a missing file or unsupported extension.
        print(f"\nCould not ingest document: {e}")
        raise

    except RuntimeError as e:
        # Raised by VectorStore for any database-level failure.
        print(f"\nDatabase error during ingestion: {e}")
        raise

    finally:
        store.close()