from fastapi import (
    APIRouter,
    UploadFile,
    File,
    Form
)

from fastapi.responses import (
    StreamingResponse
)

from typing import List

from io import BytesIO

from pypdf import PdfReader

from services.router_service import (
    route_ai
)

from services.openai_service import (
    ask_gpt_stream
)

router = APIRouter()


# NORMAL CHAT RESPONSE

@router.get("/chat")
def chat(
    prompt: str,
    model: str = "gemini"
):

    response = route_ai(
        model,
        prompt
    )

    return {
        "model": model,
        "response": response
    }


# EXTRACT FILE CONTENT

async def extract_file_content(
    file: UploadFile
):

    content = await file.read()

    filename = file.filename.lower()

    # PDF SUPPORT

    if filename.endswith(".pdf"):

        try:

            pdf = PdfReader(
                BytesIO(content)
            )

            text = ""

            for page in pdf.pages:

                extracted = page.extract_text()

                if extracted:

                    text += (
                        extracted + "\n"
                    )

            return text[:15000]

        except Exception:

            return "[Unable to read PDF]"

    # TXT / GENERAL FILES

    try:

        return content.decode(
            "utf-8",
            errors="ignore"
        )[:15000]

    except Exception:

        return "[Unsupported File Type]"


# STREAMING GENERATOR

async def stream_generator(
    prompt: str,
    files: List[UploadFile] = None
):

    file_context = ""

    # PROCESS FILES

    if files:

        for file in files:

            extracted_text = await extract_file_content(
                file
            )

            file_context += f"""

FILE NAME:
{file.filename}

FILE CONTENT:
{extracted_text}

"""

    # FINAL PROMPT

    final_prompt = f"""

USER MESSAGE:
{prompt}

UPLOADED FILE DATA:
{file_context}

"""

    # STREAM AI RESPONSE

    for chunk in ask_gpt_stream(
        final_prompt
    ):

        yield chunk


# STREAMING ENDPOINT WITH FILE SUPPORT

@router.post("/stream-chat")
async def stream_chat(

    prompt: str = Form(""),

    files: List[UploadFile] = File(
        default=[]
    )

):

    return StreamingResponse(

        stream_generator(
            prompt,
            files
        ),

        media_type="text/plain"

    )