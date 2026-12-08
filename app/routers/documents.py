from fastapi import (
    APIRouter,
    UploadFile,
    File,
    HTTPException,
    Depends
)

from pathlib import Path
from uuid import UUID

from sqlalchemy.orm import Session

from database import get_db

from app.models import Document, DocumentAnalysis

from app.services.storage_service import save_document
from app.services.ocr_service import extract_text
from app.services.classification_service import classify_document
from app.services.information_extraction_service import (
    extract_structured_information
)
from app.services.summarization_service import generate_summary

from app.services.nlp_service import (
    clean_text,
    normalize_text,
    segment_sentences,
    segment_words,
    identify_important_elements
)


router = APIRouter(
    prefix="/api/v1/documents",
    tags=["Documents"]
)


# Allowed file extensions
ALLOWED_EXTENSIONS = {
    ".pdf",
    ".png",
    ".jpg",
    ".jpeg"
}


# Allowed MIME types
ALLOWED_CONTENT_TYPES = {
    "application/pdf",
    "image/png",
    "image/jpeg"
}


# Maximum file size: 5 MB
MAX_FILE_SIZE = 5 * 1024 * 1024


# File signatures
FILE_SIGNATURES = {
    ".pdf": [b"%PDF-"],
    ".png": [b"\x89PNG\r\n\x1a\n"],
    ".jpg": [b"\xff\xd8\xff"],
    ".jpeg": [b"\xff\xd8\xff"]
}


# Validate uploaded documents
def validate_document(filename, content_type, content):

    if not filename:
        raise HTTPException(
            status_code=400,
            detail="Filename is missing"
        )

    extension = Path(filename).suffix.lower()

    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Unsupported file extension"
        )

    expected_types = {
        ".pdf": "application/pdf",
        ".png": "image/png",
        ".jpg": "image/jpeg",
        ".jpeg": "image/jpeg"
    }

    if content_type not in ALLOWED_CONTENT_TYPES:
        raise HTTPException(
            status_code=400,
            detail="Unsupported file type"
        )

    if content_type != expected_types[extension]:
        raise HTTPException(
            status_code=400,
            detail="File extension and content type do not match"
        )

    if not content:
        raise HTTPException(
            status_code=400,
            detail="The uploaded file is empty"
        )

    if len(content) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=413,
            detail="File size exceeds the maximum limit of 5 MB"
        )

    valid_signature = any(
        content.startswith(signature)
        for signature in FILE_SIGNATURES[extension]
    )

    if not valid_signature:
        raise HTTPException(
            status_code=400,
            detail="File content does not match its extension"
        )

    return extension


# TASK 07 + TASK 09: Upload and store document
@router.post("/upload")
async def upload_document(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):

    try:
        content = await file.read(MAX_FILE_SIZE + 1)

        validate_document(
            file.filename,
            file.content_type,
            content
        )

        document = save_document(
            db=db,
            original_filename=file.filename,
            content=content,
            content_type=file.content_type
        )

        return {
            "message": "Document imported successfully",
            "document_id": str(document.id),
            "filename": document.original_filename,
            "size": document.file_size,
            "content_type": document.content_type,
            "created_at": document.created_at
        }

    except HTTPException:
        raise

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="An error occurred while importing the document"
        )

    finally:
        await file.close()


# TASK 08: Extract text using OCR
@router.post("/extract-text")
async def extract_document_text(
    file: UploadFile = File(...)
):

    try:
        content = await file.read(MAX_FILE_SIZE + 1)

        validate_document(
            file.filename,
            file.content_type,
            content
        )

        extracted_text = extract_text(
            content,
            file.filename
        )

        return {
            "message": "Text extracted successfully",
            "filename": file.filename,
            "extracted_text": extracted_text
        }

    except HTTPException:
        raise

    except ValueError as error:
        raise HTTPException(
            status_code=422,
            detail=str(error)
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="An error occurred during text extraction"
        )

    finally:
        await file.close()


# TASK 10: Classify document automatically
@router.post("/classify")
async def classify_uploaded_document(
    file: UploadFile = File(...)
):

    try:
        content = await file.read(MAX_FILE_SIZE + 1)

        validate_document(
            file.filename,
            file.content_type,
            content
        )

        extracted_text = extract_text(
            content,
            file.filename
        )

        result = classify_document(extracted_text)

        return {
            "message": "Document classified successfully",
            "filename": file.filename,
            "category": result["category"],
            "confidence": result["confidence"]
        }

    except HTTPException:
        raise

    except ValueError as error:
        raise HTTPException(
            status_code=422,
            detail=str(error)
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="An error occurred during document classification"
        )

    finally:
        await file.close()
        # TASK 11: Analyze document content using NLP
@router.post("/analyze")
async def analyze_document(
    file: UploadFile = File(...)
):

    try:
        content = await file.read(MAX_FILE_SIZE + 1)

        validate_document(
            file.filename,
            file.content_type,
            content
        )

        extracted_text = extract_text(
            content,
            file.filename
        )

        if not extracted_text or not extracted_text.strip():
            raise HTTPException(
                status_code=422,
                detail="No text could be extracted from the document"
            )

        classification = classify_document(extracted_text)
        document_type = classification["category"]

        cleaned = clean_text(extracted_text)
        normalized = normalize_text(cleaned)

        sentences = segment_sentences(normalized)
        words = segment_words(normalized)

        important_elements = identify_important_elements(
            normalized,
            document_type
        )

        return {
            "message": "Document analyzed successfully",
            "filename": file.filename,
            "document_type": document_type,
            "cleaned_text": cleaned,
            "normalized_text": normalized,
            "sentences": sentences,
            "words": words,
            "important_elements": important_elements
        }

    except HTTPException:
        raise

    except ValueError as error:
        raise HTTPException(
            status_code=422,
            detail=str(error)
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="An error occurred during NLP analysis"
        )

    finally:
        await file.close()


# TASK 12: Extract structured information
@router.post("/extract-information")
async def extract_document_information(
    file: UploadFile = File(...)
):

    try:
        content = await file.read(MAX_FILE_SIZE + 1)

        validate_document(
            file.filename,
            file.content_type,
            content
        )

        extracted_text = extract_text(
            content,
            file.filename
        )

        if not extracted_text or not extracted_text.strip():
            raise HTTPException(
                status_code=422,
                detail="No text could be extracted from the document"
            )

        classification = classify_document(extracted_text)
        document_type = classification["category"]

        result = extract_structured_information(
            extracted_text,
            document_type
        )

        return {
            "message": "Information extracted successfully",
            "filename": file.filename,
            "category": document_type,
            "extracted_information": result["extracted_information"]
        }

    except HTTPException:
        raise

    except ValueError as error:
        raise HTTPException(
            status_code=422,
            detail=str(error)
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="An error occurred during information extraction"
        )

    finally:
        await file.close()


# TASK 13: Generate document summary
@router.post("/summarize")
async def summarize_document(
    file: UploadFile = File(...)
):

    try:
        content = await file.read(MAX_FILE_SIZE + 1)

        validate_document(
            file.filename,
            file.content_type,
            content
        )

        extracted_text = extract_text(
            content,
            file.filename
        )

        summary = generate_summary(extracted_text)

        return {
            "message": "Summary generated successfully",
            "filename": file.filename,
            "summary": summary
        }

    except HTTPException:
        raise

    except ValueError as error:
        raise HTTPException(
            status_code=422,
            detail=str(error)
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="An error occurred during summarization"
        )

    finally:
        await file.close()


# TASK 09: Retrieve all documents
@router.get("/")
def get_documents(
    db: Session = Depends(get_db)
):

    documents = (
        db.query(Document)
        .order_by(Document.created_at.desc())
        .all()
    )

    return [
        {
            "document_id": str(document.id),
            "filename": document.original_filename,
            "content_type": document.content_type,
            "size": document.file_size,
            "created_at": document.created_at
        }
        for document in documents
    ]
# TASK 15: Process stored document and save all results
@router.post("/{document_id}/process")
def process_stored_document(
    document_id: UUID,
    db: Session = Depends(get_db)
):

    try:
        # Step 1: Retrieve stored document
        document = db.query(Document).filter(
            Document.id == document_id
        ).first()

        if not document:
            raise HTTPException(
                status_code=404,
                detail="Document not found"
            )

        # Step 2: Check stored file
        file_path = Path(document.file_path)

        if not file_path.exists():
            raise HTTPException(
                status_code=404,
                detail="Stored document file not found"
            )

        # Step 3: Read file
        content = file_path.read_bytes()

        # Step 4: Extract text using OCR
        extracted_text = extract_text(
            content,
            document.original_filename
        )

        if not extracted_text or not extracted_text.strip():
            raise HTTPException(
                status_code=422,
                detail="No text could be extracted"
            )

        # Step 5: Classification
        classification = classify_document(extracted_text)
        document_type = classification["category"]

        # Step 6: Information extraction
        extraction = extract_structured_information(
            extracted_text,
            document_type
        )

        extracted_information = extraction["extracted_information"]

        # Step 7: Generate summary
        summary = generate_summary(extracted_text)

        # Step 8: NLP analysis
        cleaned = clean_text(extracted_text)
        normalized = normalize_text(cleaned)

        sentences = segment_sentences(normalized)
        words = segment_words(normalized)

        important_elements = identify_important_elements(
            normalized,
            document_type
        )

        nlp_results = {
            "classification_confidence": classification["confidence"],
            "cleaned_text": cleaned,
            "normalized_text": normalized,
            "sentences": sentences,
            "words": words,
            "important_elements": important_elements
        }

        # Step 9: Find existing analysis
        analysis = db.query(DocumentAnalysis).filter(
            DocumentAnalysis.document_id == document_id
        ).first()

        # Step 10: Create or update analysis
        if not analysis:
            analysis = DocumentAnalysis(
                document_id=document_id
            )
            db.add(analysis)

        analysis.category = document_type
        analysis.extracted_information = extracted_information
        analysis.summary = summary
        analysis.nlp_results = nlp_results

        # Step 11: Save in database
        db.commit()
        db.refresh(analysis)

        return {
            "message": "Document processed successfully",
            "document_id": str(document_id),
            "filename": document.original_filename,
            "category": document_type,
            "confidence": classification["confidence"],
            "extracted_information": extracted_information,
            "summary": summary,
            "nlp_results": nlp_results
        }

    except HTTPException:
        db.rollback()
        raise

    except ValueError as error:
        db.rollback()

        raise HTTPException(
            status_code=422,
            detail=str(error)
        )

    except Exception:
        db.rollback()

        raise HTTPException(
            status_code=500,
            detail="An error occurred while processing the document"
        )


# TASK 15: Retrieve saved document analysis
@router.get("/{document_id}/analysis")
def get_document_analysis(
    document_id: UUID,
    db: Session = Depends(get_db)
):

    document = db.query(Document).filter(
        Document.id == document_id
    ).first()

    if not document:
        raise HTTPException(
            status_code=404,
            detail="Document not found"
        )

    analysis = db.query(DocumentAnalysis).filter(
        DocumentAnalysis.document_id == document_id
    ).first()

    if not analysis:
        return {
            "document_id": str(document_id),
            "filename": document.original_filename,
            "analysis_available": False,
            "message": "No analysis available for this document"
        }

    return {
        "document_id": str(document_id),
        "filename": document.original_filename,
        "analysis_available": True,
        "category": analysis.category,
        "extracted_information": analysis.extracted_information,
        "summary": analysis.summary,
        "nlp_results": analysis.nlp_results,
        "updated_at": analysis.updated_at
    }


# TASK 15: Retrieve document details
@router.get("/{document_id}")
def get_document_details(
    document_id: UUID,
    db: Session = Depends(get_db)
):

    document = db.query(Document).filter(
        Document.id == document_id
    ).first()

    if not document:
        raise HTTPException(
            status_code=404,
            detail="Document not found"
        )

    return {
        "document_id": str(document.id),
        "filename": document.original_filename,
        "content_type": document.content_type,
        "size": document.file_size,
        "created_at": document.created_at
    }


# TASK 09: Delete a document
@router.delete("/{document_id}")
def delete_document(
    document_id: UUID,
    db: Session = Depends(get_db)
):

    document = db.query(Document).filter(
        Document.id == document_id
    ).first()

    if not document:
        raise HTTPException(
            status_code=404,
            detail="Document not found"
        )

    file_path = Path(document.file_path)

    try:
        # Delete saved analysis first
        analysis = db.query(DocumentAnalysis).filter(
            DocumentAnalysis.document_id == document_id
        ).first()

        if analysis:
            db.delete(analysis)

        # Delete physical file
        if file_path.exists():
            file_path.unlink()

        # Delete document record
        db.delete(document)
        db.commit()

        return {
            "message": "Document deleted successfully",
            "document_id": str(document_id)
        }

    except Exception:
        db.rollback()

        raise HTTPException(
            status_code=500,
            detail="An error occurred while deleting the document"
        )