import os

from fastapi import (
    APIRouter,
    UploadFile,
    File
)

from services.file_service import (
    extract_pdf_text,
    extract_docx_text,
    extract_txt_text
)

router = APIRouter()


UPLOAD_DIR = "uploads"

os.makedirs(
    UPLOAD_DIR,
    exist_ok=True
)


@router.post("/upload")

async def upload_file(
    file: UploadFile = File(...)
):

    file_path = os.path.join(
        UPLOAD_DIR,
        file.filename
    )

    # SAVE FILE

    with open(file_path, "wb") as f:

        f.write(await file.read())

    # DETECT FILE TYPE

    extracted_text = ""

    if file.filename.endswith(".pdf"):

        extracted_text = extract_pdf_text(
            file_path
        )

    elif file.filename.endswith(".docx"):

        extracted_text = extract_docx_text(
            file_path
        )

    elif file.filename.endswith(".txt"):

        extracted_text = extract_txt_text(
            file_path
        )

    return {
        "filename": file.filename,
        "content": extracted_text[:15000]
    }