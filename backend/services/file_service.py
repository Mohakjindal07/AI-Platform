from pypdf import PdfReader
from docx import Document


# READ PDF

def extract_pdf_text(file_path: str):

    text = ""

    reader = PdfReader(file_path)

    for page in reader.pages:

        text += page.extract_text()

    return text


# READ DOCX

def extract_docx_text(file_path: str):

    doc = Document(file_path)

    text = ""

    for para in doc.paragraphs:

        text += para.text + "\n"

    return text


# TXT FILE

def extract_txt_text(file_path: str):

    with open(
        file_path,
        "r",
        encoding="utf-8"
    ) as file:

        return file.read()