
from pathlib import Path

import joblib
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report


# Project paths
BASE_DIR = Path(__file__).resolve().parents[2]

DATASET_PATH = BASE_DIR / "datasets" / "documents.csv"
MODEL_PATH = Path(__file__).resolve().parent / "document_classifier.joblib"


# Load dataset
data = pd.read_csv(DATASET_PATH, encoding="utf-8-sig")

# Check required columns
if not {"text", "category"}.issubset(data.columns):
    raise ValueError(
        "Dataset must contain 'text' and 'category' columns"
    )

# Remove empty rows
data = data.dropna(subset=["text", "category"])

# Prepare input and output
X = data["text"].astype(str)
y = data["category"].astype(str)

# Define expected categories (18 categories, without Portfolio)
expected_categories = {
    "CV",
    "Facture",
    "Contrat",
    "Autre",
    "Attestation",
    "Rapport",
    "Présentation",
    "Compte rendu",
    "Devis",
    "Bon de commande",
    "Bon de livraison",
    "Bulletin de paie",
    "Demande de congé",
    "Note de frais",
    "Planning",
    "Procès-verbal",
    "Appel d'offres",
    "Document fiscal"
}

if set(y.unique()) != expected_categories:
    raise ValueError(
        "Dataset must contain exactly the 18 expected document categories"
    )

# Split dataset into training and testing data
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.25,
    random_state=42,
    stratify=y
)

# Create classification pipeline
model = Pipeline([
    (
        "tfidf",
        TfidfVectorizer(
            lowercase=True,
            ngram_range=(1, 2)
        )
    ),
    (
        "classifier",
        LogisticRegression(
            max_iter=1000,
            class_weight="balanced"
        )
    )
])

# Train model
model.fit(X_train, y_train)

# Evaluate model
y_pred = model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)

print("========== MODEL EVALUATION ==========")
print("Dataset size:", len(data))
print("Training samples:", len(X_train))
print("Testing samples:", len(X_test))
print("Number of categories:", len(expected_categories))
print("Accuracy:", round(accuracy * 100, 2), "%")

print("\nClassification Report:")
print(
    classification_report(
        y_test,
        y_pred,
        zero_division=0
    )
)

# Save trained model
joblib.dump(model, MODEL_PATH)

print("\nModel saved successfully!")
print("Model path:", MODEL_PATH)
