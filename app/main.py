from pathlib import Path
from fastapi import FastAPI, UploadFile, File, HTTPException
from app.document_processor import (
    extract_text_from_pdf,
    split_text_into_chunks
)

app = FastAPI(
    title="AI Knowledge Base Assistant",
    description="AI-powered PDF document processing API",
    version="1.0.0"
)

UPLOAD_DIR = Path("data/uploads")
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)


@app.get("/")
def home():
    return {
        "message": "AI Knowledge Base Assistant API is running",
        "status": "success"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.post("/upload")
async def upload_document(file: UploadFile = File(...)):

    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are supported"
        )

    content = await file.read()

    if not content:
        raise HTTPException(
            status_code=400,
            detail="Uploaded PDF is empty"
        )

    if not content.startswith(b"%PDF-"):
        raise HTTPException(
            status_code=400,
            detail="Invalid PDF file"
        )

    if len(content) > 10 * 1024 * 1024:
        raise HTTPException(
            status_code=413,
            detail="File size must not exceed 10 MB"
        )

    safe_filename = Path(file.filename).name
    file_path = UPLOAD_DIR / safe_filename

    try:
        file_path.write_bytes(content)

        extracted_text = extract_text_from_pdf(str(file_path))

        if not extracted_text:
            raise HTTPException(
                status_code=400,
                detail="No readable text found in PDF"
            )

        chunks = split_text_into_chunks(extracted_text)

        return {
            "filename": safe_filename,
            "total_characters": len(extracted_text),
            "total_chunks": len(chunks),
            "status": "processed successfully"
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
