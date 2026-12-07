import pandas as pd

# Leximi i të dhënave nga fajlli CSV
data = pd.read_csv("data/tickets.csv")

# Shfaqja e pesë rreshtave të parë
print(data.head())

# Numri i kërkesave për secilën kategori
print("\nNumri i kërkesave sipas kategorive:")
print(data["category"].value_counts())

# Importimi i funksionit për pastrimin e tekstit
from src.preprocessing import clean_text

# Testimi i funksionit
test_text = "ERROR! Cannot LOGIN to my Account #123"

print("\nTeksti origjinal:", test_text)
print("Teksti i pastruar:", clean_text(test_text))

# Pastrimi i të gjitha kërkesave teknike
data["clean_text"] = data["text"].apply(clean_text)

# Shfaqja e tekstit origjinal dhe të pastruar
print("\nKërkesat pas pastrimit:")
print(data[["text", "clean_text"]].head())

from sklearn.feature_extraction.text import TfidfVectorizer

# Krijimi i objektit TF-IDF
vectorizer = TfidfVectorizer()

# Shndërrimi i teksteve të pastruara në vlera numerike
X = vectorizer.fit_transform(data["clean_text"])

# Shfaqja e dimensioneve të të dhënave
print("\nDimensionet e TF-IDF:", X.shape)

# Përcaktimi i kategorive që modeli duhet të mësojë
y = data["category"]

# Shfaqja e kategorive
print("\nKategoritë për trajnim:")
print(y)

from sklearn.naive_bayes import MultinomialNB

# Krijimi i modelit Naive Bayes
model = MultinomialNB()

# Trajnimi i modelit me të dhënat tona
model.fit(X, y)

# Konfirmimi i trajnimit
print("\nModeli Naive Bayes u trajnua me sukses!")

# Kërkesë e re për mbështetje teknike
new_ticket = "The office WiFi is extremely slow and keeps disconnecting"

# Pastrimi i tekstit të ri
cleaned_ticket = clean_text(new_ticket)

# Shndërrimi i tekstit në vlera numerike me TF-IDF
ticket_vector = vectorizer.transform([cleaned_ticket])

# Parashikimi i kategorisë nga modeli
prediction = model.predict(ticket_vector)

# Shfaqja e rezultatit
print("\nKërkesa e re:", new_ticket)
print("Kategoria e parashikuar:", prediction[0])

import joblib

# Ruajtja e modelit të trajnuar
joblib.dump(model, "models/naive_bayes_model.pkl")

# Ruajtja e TF-IDF për përpunimin e kërkesave të reja
joblib.dump(vectorizer, "models/tfidf_vectorizer.pkl")

print("\nModeli dhe TF-IDF u ruajtën me sukses!")

# Shfaqja e fjalëve që njeh TF-IDF
print("\nFjalët e njohura nga TF-IDF:")
print(vectorizer.get_feature_names_out())

# Kontrollimi i dataset-it të zgjeruar
print("\n--- Kontrollimi i dataset-it ---")

# Numri total i kërkesave
print("Numri total i kërkesave:", len(data))

# Numri i kërkesave për secilën kategori
print("\nShpërndarja sipas kategorive:")
print(data["category"].value_counts())

# Kontrollimi i vlerave që mungojnë
print("\nVlerat që mungojnë:")
print(data[["text", "category"]].isnull().sum())

# Kontrollimi i kërkesave të dyfishuara
print("\nKërkesa të dyfishuara:")
print(data.duplicated(subset=["text"]).sum())

# Identifikimi i kërkesave të dyfishuara
duplicates = data[data.duplicated(subset=["text"], keep=False)]

print("\n--- Kërkesat e dyfishuara ---")
print(duplicates[["text", "category"]].to_string(index=False))

# FAZA 13 - Largimi i kërkesave të dyfishuara

print("\n--- Pastrimi i dataset-it ---")

# Largimi i kërkesave të dyfishuara
data = data.drop_duplicates(subset=["text"], keep="first")

# Ruajtja e dataset-it të pastruar
data[["text", "category"]].to_csv("data/tickets.csv", index=False)

# Kontrollimi i rezultateve
print("Numri total i kërkesave:", len(data))

print("\nShpërndarja sipas kategorive:")
print(data["category"].value_counts())

print("\nKërkesa të dyfishuara:")
print(data.duplicated(subset=["text"]).sum())