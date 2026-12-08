
import re
import unicodedata
from collections import Counter


def clean_text(text: str) -> str:
    """Clean extracted document text."""

    if not text or not text.strip():
        return ""

    text = unicodedata.normalize("NFKC", text)
    text = re.sub(r"[^\w\s.,;:!?'-]", " ", text)
    text = re.sub(r"\s+", " ", text)

    return text.strip()


def normalize_text(text: str) -> str:
    """Normalize text."""

    if not text or not text.strip():
        return ""

    text = unicodedata.normalize("NFKC", text)
    text = text.lower()
    text = re.sub(r"\s+", " ", text)

    return text.strip()


def segment_sentences(text: str) -> list:
    """Split text into sentences."""

    if not text or not text.strip():
        return []

    sentences = re.split(r"(?<=[.!?])\s+", text.strip())

    return [sentence for sentence in sentences if sentence]


def segment_words(text: str) -> list:
    """Split text into words."""

    if not text or not text.strip():
        return []

    return re.findall(r"\b\w+\b", text)


# Common words that are not very informative
STOP_WORDS = {
    "le", "la", "les", "un", "une", "des", "de", "du",
    "et", "ou", "en", "dans", "pour", "par", "avec",
    "sur", "est", "sont", "au", "aux", "ce", "ces",
    "qui", "que", "je", "tu", "il", "elle", "nous",
    "vous", "ils", "elles", "mon", "ma", "mes",
    "the", "a", "an", "and", "or", "of", "in", "to",
    "is", "are", "with", "for", "on", "this", "that"
}


# Important expressions according to document type
DOCUMENT_KEYWORDS = {
    "CV": [
        "formation", "experience", "competences",
        "informatique", "developpement", "stage",
        "diplome", "python", "java", "sql",
        "langues", "projet", "education"
    ],

    "Facture": [
        "facture", "montant", "total", "tva",
        "prix", "paiement", "client", "date",
        "numero", "ht", "ttc"
    ],

    "Contrat": [
        "contrat", "parties", "engagement",
        "signature", "obligations", "duree",
        "article", "accord", "employeur",
        "employe", "conditions"
    ],

    "Autre": []
}


def identify_important_elements(
    text: str,
    document_type: str = "Autre"
) -> dict:
    """
    Identify important words and expressions
    according to the document type.
    """

    normalized = normalize_text(text)

    if not normalized:
        return {
            "document_type": document_type,
            "important_keywords": [],
            "matched_expressions": []
        }

    words = segment_words(normalized)

    # Remove common words
    useful_words = [
        word for word in words
        if word not in STOP_WORDS and len(word) > 2
    ]

    # Count word frequency
    word_counts = Counter(useful_words)

    # Select the most frequent words
    important_keywords = [
        word for word, count in word_counts.most_common(10)
    ]

    # Find expressions related to document type
    expected_keywords = DOCUMENT_KEYWORDS.get(
        document_type,
        DOCUMENT_KEYWORDS["Autre"]
    )

    matched_expressions = [
        keyword for keyword in expected_keywords
        if keyword in normalized
    ]

    return {
        "document_type": document_type,
        "important_keywords": important_keywords,
        "matched_expressions": matched_expressions
    }
