
import re


# Fields to extract according to document type
DOCUMENT_FIELDS = {

    "CV": [
        "first_name",
        "last_name",
        "email",
        "dates"
    ],

    "Facture": [
        "email",
        "dates",
        "amounts"
    ],

    "Contrat": [
        "first_name",
        "last_name",
        "email",
        "dates",
        "amounts"
    ],

    "Autre": [
        "email",
        "dates"
    ]
}


def get_document_fields(document_type: str) -> list:
    """
    Return the fields to extract according to document type.
    """

    return DOCUMENT_FIELDS.get(
        document_type,
        DOCUMENT_FIELDS["Autre"]
    )


def extract_names(text: str) -> dict:
    """
    Extract first name and last name from document text.
    """

    result = {
        "first_name": None,
        "last_name": None
    }

    if not text or not text.strip():
        return result

    # Extract first name
    first_name_match = re.search(
        r"\b(?:prénom|prenom)\b\s*[:\-]\s*([A-Za-zÀ-ÿ'-]+)",
        text,
        re.IGNORECASE
    )

    # Extract last name
    last_name_match = re.search(
        r"\bnom\b\s*[:\-]\s*([A-Za-zÀ-ÿ'-]+)",
        text,
        re.IGNORECASE
    )

    if first_name_match:
        result["first_name"] = first_name_match.group(1)

    if last_name_match:
        result["last_name"] = last_name_match.group(1)

    # If no labeled fields are found, search for two uppercase words
    if not result["first_name"] and not result["last_name"]:

        candidates = re.findall(
            r"\b([A-ZÀ-ÖØ-Þ][A-ZÀ-ÖØ-Þ'-]{1,})\s+"
            r"([A-ZÀ-ÖØ-Þ][A-ZÀ-ÖØ-Þ'-]{1,})\b",
            text[:1500]
        )

        ignored_words = {
            "FORMATION",
            "COMPETENCES",
            "COMPÉTENCES",
            "EXPERIENCE",
            "EXPÉRIENCE",
            "EDUCATION",
            "LANGUES",
            "PROJETS",
            "INFORMATIQUE"
        }

        for first, last in candidates:

            if first not in ignored_words and last not in ignored_words:

                result["first_name"] = first.capitalize()
                result["last_name"] = last.capitalize()

                break

    return result

def extract_emails(text: str) -> list:
    """
    Extract email addresses from document text.
    """

    if not text or not text.strip():
        return []

    emails = re.findall(
        r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b",
        text
    )

    return list(set(emails))


def extract_dates(text: str) -> list:
    """
    Extract dates from document text.
    Supports DD/MM/YYYY, DD-MM-YYYY and YYYY-MM-DD.
    """

    if not text or not text.strip():
        return []

    date_pattern = (
        r"\b(?:"
        r"\d{2}/\d{2}/\d{4}|"
        r"\d{2}-\d{2}-\d{4}|"
        r"\d{4}-\d{2}-\d{2}"
        r")\b"
    )

    dates = re.findall(date_pattern, text)

    return list(dict.fromkeys(dates))

def extract_amounts(text: str) -> list:
    """
    Extract financial amounts from document text.
    Supports DH, MAD, EUR and common currency symbols.
    """

    if not text or not text.strip():
        return []

    amount_pattern = (
        r"(?<!\w)"
        r"(?:"
        r"\d+(?:[ ,.]\d{3})*(?:[.,]\d{1,2})?"
        r"\s*(?:DH|DHS|MAD|EUR|€|USD|\$)"
        r"|"
        r"(?:DH|DHS|MAD|EUR|€|USD|\$)\s*"
        r"\d+(?:[ ,.]\d{3})*(?:[.,]\d{1,2})?"
        r")"
        r"(?!\w)"
    )

    amounts = re.findall(
        amount_pattern,
        text,
        re.IGNORECASE
    )

    return list(dict.fromkeys(amounts))

def extract_structured_information(
    text: str,
    document_type: str
) -> dict:
    """
    Extract structured information according to document type.
    Return the result as a JSON-compatible dictionary.
    """

    fields = get_document_fields(document_type)

    result = {
        "document_type": document_type,
        "extracted_information": {}
    }

    # Extract names
    if "first_name" in fields or "last_name" in fields:
        names = extract_names(text)

        if "first_name" in fields:
            result["extracted_information"]["first_name"] = names["first_name"]

        if "last_name" in fields:
            result["extracted_information"]["last_name"] = names["last_name"]

    # Extract emails
    if "email" in fields:
        emails = extract_emails(text)

        result["extracted_information"]["emails"] = emails

    # Extract dates
    if "dates" in fields:
        dates = extract_dates(text)

        result["extracted_information"]["dates"] = dates

    # Extract financial amounts
    if "amounts" in fields:
        amounts = extract_amounts(text)

        result["extracted_information"]["amounts"] = amounts

    return result

