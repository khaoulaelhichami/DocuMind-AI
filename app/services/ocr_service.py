
from pathlib import Path
from io import BytesIO

import pymupdf
import pytesseract
from PIL import Image


OCR_LANGUAGES = "ara+fra+eng"


def extract_text_from_pdf(file_bytes: bytes) -> str:
    """Extract text from all PDF pages, using OCR for scanned pages."""

    document = pymupdf.open(
        stream=file_bytes,
        filetype="pdf"
    )

    extracted_pages = []

    try:
        for page_number, page in enumerate(document, start=1):

            # Extract text directly from the PDF
            text = page.get_text("text").strip()

            # Use OCR if the page contains no extractable text
            if not text:
                pixmap = page.get_pixmap(
                    matrix=pymupdf.Matrix(2, 2),
                    alpha=False
                )

                image = Image.open(
                    BytesIO(pixmap.tobytes("png"))
                )

                text = pytesseract.image_to_string(
                    image,
                    lang=OCR_LANGUAGES
                ).strip()

            if text:
                extracted_pages.append(
                    f"--- Page {page_number} ---\n{text}"
                )

    finally:
        document.close()

    result = "\n\n".join(extracted_pages).strip()

    if not result:
        raise ValueError(
            "No text could be extracted from the PDF"
        )

    return result


def extract_text_from_image(file_bytes: bytes) -> str:
    """Extract text from an image using Tesseract OCR."""

    try:
        image = Image.open(BytesIO(file_bytes))
        image.load()

        text = pytesseract.image_to_string(
            image,
            lang=OCR_LANGUAGES
        ).strip()

    except Exception as error:
        raise ValueError(
            "Unable to process the uploaded image"
        ) from error

    if not text:
        raise ValueError(
            "No text could be detected in the image"
        )

    return text


def extract_text(file_bytes: bytes, filename: str) -> str:
    """Extract text according to the uploaded file format."""

    extension = Path(filename).suffix.lower()

    if extension == ".pdf":
        return extract_text_from_pdf(file_bytes)

    if extension in {".png", ".jpg", ".jpeg"}:
        return extract_text_from_image(file_bytes)

    raise ValueError("Unsupported file format")
