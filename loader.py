import pdfplumber
from docx import Document
from io import BytesIO


def load_document(uploaded_file) -> str:
    filename = uploaded_file.name.lower()
    data = uploaded_file.read()

    if filename.endswith(".pdf"):
        return _read_pdf(data)

    if filename.endswith(".docx"):
        return _read_docx(data)

    if filename.endswith(".txt"):
        return data.decode("utf-8", errors="ignore")

    raise ValueError("Unsupported file type. Please upload PDF, DOCX, or TXT.")


def _read_pdf(data: bytes) -> str:
    text_parts = []

    with pdfplumber.open(BytesIO(data)) as pdf:
        for page in pdf.pages:
            text_parts.append(page.extract_text() or "")

    return "\n\n".join(text_parts).strip()


def _read_docx(data: bytes) -> str:
    document = Document(BytesIO(data))
    return "\n".join([p.text for p in document.paragraphs]).strip()
