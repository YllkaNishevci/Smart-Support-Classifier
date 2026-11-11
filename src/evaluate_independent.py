
import pandas as pd
import joblib

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix
)

from src.preprocessing import clean_text

# FAZA 1 - Ngarkimi i modelit te trajnuar
model = joblib.load("models/logistic_regression.pkl")
vectorizer = joblib.load("models/tfidf_vectorizer_lr.pkl")

# FAZA 2 - Leximi i dataset-it te testimit
df = pd.read_csv("data/independent_test.csv")

X = df["Ticket"].apply(clean_text)
y_true = df["Category"]

# FAZA 3 - Transformimi dhe parashikimi
X_tfidf = vectorizer.transform(X)
y_pred = model.predict(X_tfidf)

# FAZA 4 - Llogaritja e metrikave
accuracy = accuracy_score(y_true, y_pred)
precision = precision_score(y_true, y_pred, average="macro", zero_division=0)
recall = recall_score(y_true, y_pred, average="macro", zero_division=0)
f1 = f1_score(y_true, y_pred, average="macro", zero_division=0)

print("\n--- INDEPENDENT TEST RESULTS ---")
print(f"Total tickets: {len(df)}")
print(f"Accuracy: {accuracy:.2%}")
print(f"Precision (Macro): {precision:.2%}")
print(f"Recall (Macro): {recall:.2%}")
print(f"F1-Score (Macro): {f1:.2%}")

print("\n--- CLASSIFICATION REPORT ---")
print(classification_report(y_true, y_pred, zero_division=0))

print("\n--- CONFUSION MATRIX ---")
print(confusion_matrix(y_true, y_pred, labels=model.classes_))

# FAZA 5 - Ruajtja e rezultateve
results = df.copy()
results["Predicted Category"] = y_pred
results["Correct"] = y_true == y_pred

results.to_csv("docs/independent_test_results.csv", index=False)

print("\nRezultatet u ruajten ne docs/independent_test_results.csv")

# FAZA 6 - Analiza e klasifikimeve te gabuara

errors = results[results["Correct"] == False]

print("\n--- MISCLASSIFIED TICKETS ---")

if errors.empty:
    print("Nuk ka klasifikime te gabuara.")
else:
    for _, row in errors.iterrows():
        print(f"\nKerkesa: {row['Ticket']}")
        print(f"Kategoria reale: {row['Category']}")
        print(f"Kategoria e parashikuar: {row['Predicted Category']}")

errors.to_csv("docs/independent_test_errors.csv", index=False)

print("\nAnaliza e gabimeve u ruajt ne docs/independent_test_errors.csv")
