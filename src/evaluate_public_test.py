
import pandas as pd
import joblib

from sklearn.metrics import (
    accuracy_score,
    f1_score,
    classification_report
)

from src.preprocessing import clean_text

# FAZA 1 - Ngarkimi i modelit te permiresuar
model = joblib.load(
    "models/logistic_regression_improved.pkl"
)

vectorizer = joblib.load(
    "models/tfidf_vectorizer_improved.pkl"
)

# FAZA 2 - Leximi i dataset-it publik
df = pd.read_csv("data/final_test.csv")

# FAZA 3 - Pergatitja e tekstit
texts = df["text"].fillna("").apply(clean_text)
y_true = df["category"]

# FAZA 4 - Transformimi me TF-IDF ekzistues
X_test = vectorizer.transform(texts)

# FAZA 5 - Parashikimi
y_pred = model.predict(X_test)

# FAZA 6 - Llogaritja e rezultateve
accuracy = accuracy_score(y_true, y_pred)
macro_f1 = f1_score(
    y_true,
    y_pred,
    average="macro",
    zero_division=0
)

print("\n--- TESTIMI ME DATASET PUBLIK ---")
print(f"Kerkesa gjithsej: {len(df)}")
print(f"Accuracy: {accuracy * 100:.2f}%")
print(f"Macro F1: {macro_f1 * 100:.2f}%")

print("\nClassification Report:")
print(
    classification_report(
        y_true,
        y_pred,
        zero_division=0
    )
)

# FAZA 7 - Ruajtja e parashikimeve
results = df.copy()
results["predicted_category"] = y_pred
results["correct"] = y_true == y_pred

results.to_csv(
    "docs/public_test_results.csv",
    index=False
)

print("\nRezultatet u ruajten ne docs/public_test_results.csv")
