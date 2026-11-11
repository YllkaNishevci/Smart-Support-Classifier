
import joblib

# FAZA 1 - Ngarkimi i TF-IDF
vectorizer = joblib.load("models/tfidf_vectorizer_lr.pkl")

# FAZA 2 - Marrja e fjalorit
vocabulary = vectorizer.vocabulary_

# FAZA 3 - Kontrollimi i termave teknike
technical_terms = [
    "dns",
    "dhcp",
    "vpn",
    "network",
    "internet",
    "connection",
    "password",
    "login"
]

print("\n--- ANALIZA E FJALORIT TF-IDF ---")

for term in technical_terms:
    if term in vocabulary:
        print(f"{term}: Gjendet ne fjalor")
    else:
        print(f"{term}: Nuk gjendet ne fjalor")

print(f"\nNumri total i fjaleve: {len(vocabulary)}")
