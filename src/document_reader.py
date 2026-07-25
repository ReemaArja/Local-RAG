from pathlib import Path

import fitz
from docx import Document


def read_document(file_path: str) -> str:

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    suffix = path.suffix.lower()

    if suffix in [".md", ".txt"]:

        try:
            return path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as e:
            raise RuntimeError(f"Could not read text file {file_path}: {e}") from e

    elif suffix == ".docx":

        try:
            doc = Document(path)

            paragraphs = [
                p.text.strip()
                for p in doc.paragraphs
                if p.text.strip()
            ]

            return "\n".join(paragraphs)
        except Exception as e:
            raise RuntimeError(f"Could not read Word document {file_path}: {e}") from e

    elif suffix == ".pdf":

        text = []

        try:
            with fitz.open(path) as pdf:

                for page in pdf:
                    page_text = page.get_text()

                    if page_text.strip():
                        text.append(page_text)
        except Exception as e:
            raise RuntimeError(f"Could not read PDF {file_path}: {e}") from e

        return "\n".join(text)

    else:
        raise ValueError(f"Unsupported file type: {suffix}")