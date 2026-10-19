import joblib

# Ngarkimi i modelit të trajnuar
model = joblib.load("models/naive_bayes_model.pkl")

# Ngarkimi i TF-IDF
vectorizer = joblib.load("models/tfidf_vectorizer.pkl")

# Konfirmimi i ngarkimit
print("Modeli dhe TF-IDF u ngarkuan me sukses!")

from src.preprocessing import clean_text

# Funksioni për klasifikimin e kërkesave teknike
def predict_ticket(text):
    # Pastrimi i tekstit
    cleaned_text = clean_text(text)

    # Shndërrimi i tekstit në vlera numerike
    text_vector = vectorizer.transform([cleaned_text])

    # Parashikimi i kategorisë
    prediction = model.predict(text_vector)

    return prediction[0]


# Testimi i funksionit
new_ticket = "The application crashes when I open it"

print("\nKërkesa:", new_ticket)
print("Kategoria e parashikuar:", predict_ticket(new_ticket))