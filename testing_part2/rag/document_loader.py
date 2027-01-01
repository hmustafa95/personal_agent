from pathlib import Path

import fitz
from docx import Document


def load_pdf(file_path):
    """Extract text from a PDF, keeping page information."""

    documents = []

    with fitz.open(file_path) as pdf:

        for page_number, page in enumerate(pdf, start=1):

            text = page.get_text("text").strip()

            if not text:
                continue

            documents.append({
                "text": text,
                "metadata": {
                    "source": str(Path(file_path).as_posix()),
                    "file_type": "pdf",
                    "page": page_number
                }
            })

    return documents


def load_docx(file_path):
    """Extract text from a Word document."""

    doc = Document(file_path)

    text = "\n".join(
        paragraph.text
        for paragraph in doc.paragraphs
        if paragraph.text.strip()
    )

    if not text.strip():
        return []

    return [{
        "text": text,
        "metadata": {
            "source": str(Path(file_path).as_posix()),
            "file_type": "docx",
            "page": None
        }
    }]


def load_txt(file_path):
    """Extract text from a plain text file."""

    with open(file_path, "r", encoding="utf-8") as file:
        text = file.read().strip()

    if not text:
        return []

    return [{
        "text": text,
        "metadata": {
            "source": str(Path(file_path).as_posix()),
            "file_type": "txt",
            "page": None
        }
    }]


def load_document(file_path):
    """Load a document based on its file extension."""

    extension = Path(file_path).suffix.lower()

    if extension == ".pdf":
        return load_pdf(file_path)

    elif extension == ".docx":
        return load_docx(file_path)

    elif extension == ".txt":
        return load_txt(file_path)

    else:
        raise ValueError(f"Unsupported file format: {extension}")
