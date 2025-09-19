from pathlib import Path

# TXT
def extract_text_from_txt(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="ignore")

# DOCX
def extract_text_from_docx(path: Path) -> str:
    from docx import Document
    doc = Document(path)
    return "\n".join([p.text for p in doc.paragraphs if p.text])

# PDF - try pypdf first
def extract_text_from_pdf_pypdf(path: Path) -> str:
    from pypdf import PdfReader
    reader = PdfReader(str(path))
    texts = []
    for page in reader.pages:
        t = page.extract_text()
        if t:
            texts.append(t)
    return "\n".join(texts)

# PDF - fallback using pdfminer
def extract_text_from_pdf_pdfminer(path: Path) -> str:
    from pdfminer.high_level import extract_text
    return extract_text(str(path))

# General function
def extract_text(path: str) -> str:
    p = Path(path)
    suffix = p.suffix.lower()

    if suffix == ".txt":
        return extract_text_from_txt(p)

    if suffix == ".docx":
        return extract_text_from_docx(p)

    if suffix == ".pdf":
        text = extract_text_from_pdf_pypdf(p)
        if len(text.strip()) < 50:  # fallback if very short
            text = extract_text_from_pdf_pdfminer(p)
        return text

    # If unknown type, try plain text
    try:
        return p.read_text(encoding="utf-8", errors="ignore")
    except Exception:
        return ""
