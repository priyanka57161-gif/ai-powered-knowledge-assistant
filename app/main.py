from pathlib import Path
from uuid import uuid4

from fastapi import FastAPI, UploadFile, File, HTTPException

from app.document_processor import (
    extract_text_from_pdf,
    split_text_into_chunks
)
from app.qa_engine import QAEngine


app = FastAPI(
    title="AI Knowledge Base Assistant",
    description="RAG-based document question answering API using Gemini AI",
    version="2.0.0"
)

UPLOAD_DIR = Path("data/uploads")
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

MAX_FILE_SIZE = 10 * 1024 * 1024

qa_engine = None


def get_qa_engine():
    global qa_engine

    if qa_engine is None:
        qa_engine = QAEngine()

    return qa_engine


@app.get("/")
def home():
    return {
        "message": "AI Knowledge Base Assistant API is running",
        "status": "success",
        "version": "2.0.0"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


@app.post("/upload")
def upload_document(file: UploadFile = File(...)):

    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are supported"
        )

    content = file.file.read(MAX_FILE_SIZE + 1)

    if not content:
        raise HTTPException(
            status_code=400,
            detail="Uploaded PDF is empty"
        )

    if len(content) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=413,
            detail="File size must not exceed 10 MB"
        )

    if not content.startswith(b"%PDF-"):
        raise HTTPException(
            status_code=400,
            detail="Invalid PDF file"
        )

    safe_filename = Path(file.filename).name
    file_path = UPLOAD_DIR / f"{uuid4().hex}.pdf"

    try:
        file_path.write_bytes(content)

        extracted_text = extract_text_from_pdf(str(file_path))

        if not extracted_text or not extracted_text.strip():
            raise HTTPException(
                status_code=400,
                detail="No readable text found in PDF"
            )

        chunks = split_text_into_chunks(extracted_text)

        if not chunks:
            raise HTTPException(
                status_code=400,
                detail="Unable to create document chunks"
            )

        document_id = uuid4().hex

        stored_chunks = get_qa_engine().add_document(
            chunks,
            document_id
        )

        return {
            "filename": safe_filename,
            "document_id": document_id,
            "total_characters": len(extracted_text),
            "total_chunks": stored_chunks,
            "status": "processed and stored successfully"
        }

    except HTTPException:
        raise

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail="Document processing failed"
        ) from error

    finally:
        if file_path.exists():
            file_path.unlink()


@app.get("/ask")
def ask_question(question: str):

    try:
        return get_qa_engine().answer_question(question)

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        ) from error

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail="Question processing failed"
        ) from error
