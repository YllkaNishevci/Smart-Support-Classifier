
import pandas as pd
import joblib

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

from src.preprocessing import clean_text

# FAZA 1 - Leximi i dataset-it te trajnimit
df = pd.read_csv("data/train_extended.csv")

X = df["text"].apply(clean_text)
y = df["category"]

# FAZA 2 - Krijimi i TF-IDF
vectorizer = TfidfVectorizer()

X_tfidf = vectorizer.fit_transform(X)

# FAZA 3 - Trajnimi i Logistic Regression
model = LogisticRegression(
    max_iter=1000,
    class_weight="balanced",
    random_state=42
)

model.fit(X_tfidf, y)

# FAZA 4 - Ruajtja e modelit
joblib.dump(
    model,
    "models/logistic_regression_improved.pkl"
)

joblib.dump(
    vectorizer,
    "models/tfidf_vectorizer_improved.pkl"
)

# FAZA 5 - Statistikat
vocabulary = vectorizer.get_feature_names_out()

print("\n--- MODELI I PERMIRESUAR ---")
print(f"Kerkesa per trajnim: {len(df)}")
print(f"Numri i karakteristikave TF-IDF: {len(vocabulary)}")

print("\nKontrollimi i termave teknike:")

for term in ["dns", "dhcp", "vpn"]:
    print(f"{term}: {term in vocabulary}")

print("\nModeli u trajnua dhe u ruajt me sukses!")
