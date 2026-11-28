import re
from pathlib import Path

import pymupdf
from docx import Document


def extract_pdf_text(file_path):
    """Extract text from a PDF file."""
    with pymupdf.open(file_path) as pdf:
        return "\n".join(page.get_text() for page in pdf)


def extract_docx_text(file_path):
    """Extract text from a DOCX file."""
    document = Document(file_path)
    return "\n".join(paragraph.text for paragraph in document.paragraphs)


def extract_text(file_path):
    """Extract text from a PDF or DOCX resume."""
    file_path = Path(file_path)

    if not file_path.is_file():
        raise FileNotFoundError(f"File not found: {file_path}")

    extension = file_path.suffix.lower()

    if extension == ".pdf":
        return extract_pdf_text(file_path)

    if extension == ".docx":
        return extract_docx_text(file_path)

    raise ValueError("Unsupported file type. Please use a PDF or DOCX file.")


def clean_text(text):
    """Remove extra spaces and blank lines from extracted text."""
    cleaned_lines = []

    for line in text.splitlines():
        line = re.sub(r"[ \t]+", " ", line).strip()

        if line:
            cleaned_lines.append(line)

    return "\n".join(cleaned_lines)