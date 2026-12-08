
import re
from collections import Counter


STOP_WORDS = {
    "le", "la", "les", "un", "une", "des", "du", "de",
    "et", "ou", "en", "dans", "pour", "par", "avec",
    "sur", "au", "aux", "ce", "ces", "est", "sont",
    "a", "à", "the", "and", "or", "is", "are", "of",
    "in", "on", "for", "with", "to", "from", "this",
    "that", "an", "as", "be", "was", "were"
}


IMPORTANT_PATTERNS = [
    r'\b(?:total\s*(?:ttc|ht|tva)?|montant\s*(?:total)?|net\s*à\s*payer)\b',
    r'\b(?:facture|invoice|contrat|cv|dipl[oô]me|exp[eé]rience)\b',
    r'\b(?:date|num[eé]ro|n[°o])\b',
    r'\b(?:student|étudiant|étudiante|engineering|ingénieur|formation|education|degree|diploma)\b',
    r'\b(?:python|java|sql|programming|programming skills|database|web development|artificial intelligence|machine learning)\b',
    r'\b(?:skills|compétences|experience|expérience|projects|projets|worked|studies|études)\b'
]

def split_sentences(text: str) -> list:
    """Split text into sentences and OCR lines."""

    parts = re.split(
        r'(?<=[.!?])\s+|\n+',
        text.strip()
    )

    return [
        part.strip()
        for part in parts
        if len(part.split()) >= 2
    ]


def calculate_word_frequencies(text: str) -> Counter:
    """Calculate the frequency of important words."""

    words = re.findall(
        r'\b[a-zA-ZÀ-ÿ]{3,}\b',
        text.lower()
    )

    return Counter(
        word for word in words
        if word not in STOP_WORDS
    )


def generate_summary(text: str) -> str:
    """Generate an extractive summary from document text."""

    if not text or not text.strip():
        raise ValueError("Document text is empty")

    if len(text.split()) < 30:
        raise ValueError(
            "Document text is insufficient for summarization"
        )

    sentences = split_sentences(text)

    if len(sentences) < 2:
        raise ValueError(
            "Not enough sentences to generate a summary"
        )

    word_frequencies = calculate_word_frequencies(text)

    if not word_frequencies:
        raise ValueError(
            "No meaningful information found in document"
        )

    sentence_scores = {}

    for index, sentence in enumerate(sentences):
        sentence_words = re.findall(
            r'\b[a-zA-ZÀ-ÿ]{3,}\b',
            sentence.lower()
        )

        score = sum(
            word_frequencies[word]
            for word in sentence_words
            if word in word_frequencies
        )

        score /= max(len(sentence_words), 1)

        # Give extra importance to key document information
        for pattern in IMPORTANT_PATTERNS:
            if re.search(pattern, sentence, re.IGNORECASE):
                score += 2

        # Give importance to sentences containing amounts or dates
        if re.search(r'\d', sentence):
            score += 1

        sentence_scores[index] = score

    sentence_count = len(sentences)

    if sentence_count <= 3:
        summary_length = 1
    elif sentence_count <= 7:
        summary_length = 2
    elif sentence_count <= 12:
        summary_length = 3
    elif sentence_count <= 20:
        summary_length = 4
    else:
        summary_length = min(5, max(3, sentence_count // 5))

    selected_indices = sorted(
        sentence_scores,
        key=sentence_scores.get,
        reverse=True
    )[:summary_length]

    selected_indices.sort()

    return " ".join(
        sentences[index]
        for index in selected_indices
    )
