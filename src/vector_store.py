import sqlite3
from pathlib import Path


class VectorStore:

    def __init__(self, db_path: str):
        self.db_path = Path(db_path)

        # Make sure the parent folder (e.g. "database/") actually exists
        # before sqlite3 tries to create the file inside it.
        self.db_path.parent.mkdir(parents=True, exist_ok=True)

        try:
            self.connection = sqlite3.connect(self.db_path)
        except sqlite3.Error as e:
            raise RuntimeError(f"Could not open database at {self.db_path}: {e}") from e

    def create_table(self):
        try:
            cursor = self.connection.cursor()

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS documents (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    text TEXT NOT NULL,
                    source TEXT NOT NULL,
                    embedding TEXT NOT NULL
                );
            """)

            self.connection.commit()
        except sqlite3.Error as e:
            raise RuntimeError(f"Failed to create table: {e}") from e

    def insert_document(self, text: str, source: str, embedding: str):
        try:
            cursor = self.connection.cursor()

            cursor.execute(
                """
                INSERT INTO documents(text, source, embedding)
                VALUES (?, ?, ?)
                """,
                (text, source, embedding)
            )

            self.connection.commit()
        except sqlite3.Error as e:
            raise RuntimeError(f"Failed to insert document: {e}") from e

    def clear_documents(self):
        try:
            cursor = self.connection.cursor()
            cursor.execute("DELETE FROM documents")
            self.connection.commit()
        except sqlite3.Error as e:
            raise RuntimeError(f"Failed to clear documents: {e}") from e

    def get_all_documents(self):
        try:
            cursor = self.connection.cursor()

            cursor.execute("""
                SELECT id, text, source, embedding
                FROM documents
            """)

            return cursor.fetchall()
        except sqlite3.Error as e:
            raise RuntimeError(f"Failed to read documents: {e}") from e

    def close(self):
        """Close the underlying SQLite connection. Safe to call more than once."""
        if self.connection is not None:
            self.connection.close()
            self.connection = None

    # Allow `with VectorStore(...) as store:` so callers don't have to
    # remember to close the connection manually.
    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.close()