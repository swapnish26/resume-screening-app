import docx
import PyPDF2

def extract_from_docx(path):
    doc = docx.Document(path)
    return "\n".join([para.text for para in doc.paragraphs])

def extract_from_pdf(path):
    with open(path, "rb") as f:
        reader = PyPDF2.PdfReader(f)
        text = ""
        for page in reader.pages:
            text += page.extract_text() or ""
        return text

def extract_text(path):
    if path.endswith(".pdf"):
        return extract_from_pdf(path)
    elif path.endswith(".docx"):
        return extract_from_docx(path)
    else:
        return ""
