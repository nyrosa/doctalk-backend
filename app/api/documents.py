
import os
import tempfile

import uuid 
from app.services.vector_store import vector_store
from app.services.embedding_service import embedding_service

from fastapi import APIRouter, UploadFile, File, HTTPException

from app.services.document_processor import extract_text_from_pdf
from app.services.text_chunker import split_text

router = APIRouter(
    prefix="/api/v1/documents",
    tags=["Documents"]
)


@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):

    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are supported."
        )

    content = await file.read()

    if not content.startswith(b"%PDF-"):
        raise HTTPException(
            status_code=400,
            detail="Invalid PDF file."
        )

    if len(content) > 10 * 1024 * 1024:
        raise HTTPException(
            status_code=413,
            detail="PDF must be 10 MB or smaller."
        )

    temp_path = None

    try:
        with tempfile.NamedTemporaryFile(
            suffix=".pdf",
            delete=False
        ) as temp_file:
            temp_file.write(content)
            temp_path = temp_file.name

        extracted_text = extract_text_from_pdf(temp_path)

        if not extracted_text.strip():
            raise HTTPException(
                status_code=422,
                detail="No readable text found in this PDF."
            )

        chunks = split_text(
            extracted_text,
            chunk_size=500,
            chunk_overlap=100
        )

        embeddings = embedding_service.generate_embeddings(chunks)

        document_id = str(uuid.uuid4())

        stored_chunks = vector_store.add_documents(
            chunks=chunks,
            embeddings=embeddings,
            document_id=document_id,
            filename=file.filename
        )

        return {
            "document_id": document_id,
            "filename": file.filename,
            "message": "Document uploaded and stored successfully!",
            "text_length": len(extracted_text),
            "total_chunks": len(chunks),
            "embedding_dimensions": len(embeddings[0]),
            "stored_chunks": stored_chunks
        }

    except HTTPException:
        raise

    except Exception:
        raise HTTPException(
            status_code=422,
            detail="Could not process this PDF."
        )

    finally:
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)

            
