
"""Moduli qendror për klasifikimin e kërkesave teknike."""

from pathlib import Path
from functools import lru_cache

import joblib

from src.preprocessing import clean_text


# Shtigjet e fajllave të modelit dhe TF-IDF
BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / "models" / "logistic_regression_improved.pkl"
VECTORIZER_PATH = BASE_DIR / "models" / "tfidf_vectorizer_improved.pkl"

# Pragu për kontrollim manual
CONFIDENCE_THRESHOLD = 50.0


@lru_cache(maxsize=1)
def load_model():
    """Ngarkon modelin e trajnuar dhe vektorizuesin TF-IDF."""

    model = joblib.load(MODEL_PATH)
    vectorizer = joblib.load(VECTORIZER_PATH)

    return model, vectorizer


def predict_ticket(ticket):
    """Klasifikon kërkesën dhe kthen kategorinë dhe probabilitetet."""

    if not isinstance(ticket, str):
        raise ValueError("Kërkesa duhet të jetë tekst.")

    cleaned_ticket = clean_text(ticket)

    if not cleaned_ticket.strip():
        raise ValueError("Kërkesa nuk përmban tekst të vlefshëm.")

    model, vectorizer = load_model()

    ticket_vector = vectorizer.transform([cleaned_ticket])

    probabilities = model.predict_proba(ticket_vector)[0]

    prediction = model.classes_[probabilities.argmax()]

    confidence = float(max(probabilities) * 100)

    return prediction, confidence, probabilities


def get_categories():
    """Kthen kategoritë e njohura nga modeli."""

    model, _ = load_model()

    return model.classes_


def requires_manual_review(confidence):
    """Kontrollon nëse kërkohet shqyrtim manual."""

    return confidence < CONFIDENCE_THRESHOLD
