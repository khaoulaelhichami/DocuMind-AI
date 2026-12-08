
from pathlib import Path

import joblib


# Model path
BASE_DIR = Path(__file__).resolve().parents[1]

MODEL_PATH = BASE_DIR / "ml" / "document_classifier.joblib"


# Load trained model
if not MODEL_PATH.exists():
    raise FileNotFoundError(
        "Trained classification model not found"
    )

model = joblib.load(MODEL_PATH)


def classify_document(text: str) -> dict:
    """
    Classify a document based on its extracted text.
    Return predicted category and confidence score.
    """

    if not text or not text.strip():
        raise ValueError(
            "Document text cannot be empty"
        )

    # Predict category
    prediction = model.predict([text])[0]

    # Calculate confidence
    probabilities = model.predict_proba([text])[0]

    confidence = float(max(probabilities))

    return {
        "category": prediction,
        "confidence": round(confidence * 100, 2)
    }
