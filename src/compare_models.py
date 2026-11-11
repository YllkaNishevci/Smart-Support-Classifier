
import pandas as pd
import joblib

from sklearn.metrics import accuracy_score, f1_score
from src.preprocessing import clean_text

# FAZA 1 - Leximi i testit origjinal
df = pd.read_csv("data/test_original.csv")

X = df["text"].apply(clean_text)
y = df["category"]

# FAZA 2 - Ngarkimi i modelit origjinal
original_model = joblib.load(
    "models/logistic_regression.pkl"
)

original_vectorizer = joblib.load(
    "models/tfidf_vectorizer_lr.pkl"
)

# FAZA 3 - Ngarkimi i modelit te permiresuar
improved_model = joblib.load(
    "models/logistic_regression_improved.pkl"
)

improved_vectorizer = joblib.load(
    "models/tfidf_vectorizer_improved.pkl"
)

# FAZA 4 - Parashikimet
original_predictions = original_model.predict(
    original_vectorizer.transform(X)
)

improved_predictions = improved_model.predict(
    improved_vectorizer.transform(X)
)

# FAZA 5 - Llogaritja e rezultateve
original_accuracy = accuracy_score(y, original_predictions)
improved_accuracy = accuracy_score(y, improved_predictions)

original_f1 = f1_score(
    y, original_predictions, average="macro"
)

improved_f1 = f1_score(
    y, improved_predictions, average="macro"
)

# FAZA 6 - Krahasimi
print("\n--- KRAHASIMI I MODELEVE ---")

print(f"Numri i kerkesave ne test: {len(df)}")

print("\nModeli origjinal:")
print(f"Accuracy: {original_accuracy:.2%}")
print(f"Macro F1: {original_f1:.2%}")

print("\nModeli i permiresuar:")
print(f"Accuracy: {improved_accuracy:.2%}")
print(f"Macro F1: {improved_f1:.2%}")

print(
    f"\nNdryshimi ne Accuracy: "
    f"{(improved_accuracy - original_accuracy) * 100:+.2f} pike perqindjeje"
)

# FAZA 7 - Ruajtja e krahasimit
results = pd.DataFrame({
    "Ticket": df["text"],
    "Actual Category": y,
    "Original Prediction": original_predictions,
    "Improved Prediction": improved_predictions
})

results.to_csv(
    "docs/model_comparison.csv",
    index=False
)

print("\nRezultatet u ruajten ne docs/model_comparison.csv")
