
import fitz


def extract_text_from_pdf(content: bytes) -> str:
    """Extract text from an uploaded PDF."""
    text_parts = []

    with fitz.open(stream=content, filetype="pdf") as document:
        for page in document:
            text_parts.append(page.get_text())

    return "\n".join(text_parts).strip()


def extract_text_from_txt(content: bytes) -> str:
    """Extract text from an uploaded TXT file."""
    return content.decode("utf-8-sig").strip()


def extract_document_text(filename: str, content: bytes) -> str:
    extension = filename.lower().rsplit(".", 1)[-1]

    if extension == "pdf":
        return extract_text_from_pdf(content)

    if extension == "txt":
        return extract_text_from_txt(content)

    raise ValueError("Only PDF and TXT files are supported.")
