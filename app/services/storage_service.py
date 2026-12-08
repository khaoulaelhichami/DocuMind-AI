
import uuid
from pathlib import Path

from sqlalchemy.orm import Session

from app.models import Document


# Project storage directory
BASE_DIR = Path(__file__).resolve().parents[2]
STORAGE_DIR = BASE_DIR / "storage" / "documents"


def save_document(
    db: Session,
    original_filename: str,
    content: bytes,
    content_type: str
):
    # Validate original filename
    safe_filename = Path(original_filename).name

    if not safe_filename:
        raise ValueError("Invalid filename")

    # Create storage directory if it does not exist
    STORAGE_DIR.mkdir(parents=True, exist_ok=True)

    # Generate unique document ID
    document_id = uuid.uuid4()

    # Keep the original file extension
    extension = Path(safe_filename).suffix.lower()

    # Generate unique stored filename
    stored_filename = f"{document_id}{extension}"

    # Define file path
    file_path = STORAGE_DIR / stored_filename

    try:
        # Create file without overwriting an existing file
        with file_path.open("xb") as stored_file:
            stored_file.write(content)

        # Create document metadata
        document = Document(
            id=document_id,
            original_filename=safe_filename,
            stored_filename=stored_filename,
            file_path=str(file_path),
            content_type=content_type,
            file_size=len(content)
        )

        # Save metadata in PostgreSQL
        db.add(document)
        db.commit()
        db.refresh(document)

        return document

    except Exception:
        db.rollback()

        # Remove file if database operation fails
        if file_path.exists():
            file_path.unlink()

        raise
