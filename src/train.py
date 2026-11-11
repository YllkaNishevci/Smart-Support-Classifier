
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import MultinomialNB
from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix,
    ConfusionMatrixDisplay
)

from src.preprocessing import clean_text


# FAZA 1 - Leximi dhe pastrimi i dataset-it

data = pd.read_csv("data/tickets.csv")

# Pastrimi i kërkesave teknike
data["clean_text"] = data["text"].apply(clean_text)

# Përcaktimi i teksteve dhe kategorive
X = data["clean_text"]
y = data["category"]


# FAZA 2 - Ndarja e të dhënave

# Ndarja e dataset-it në trajnim dhe testim
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.25,
    random_state=42,
    stratify=y
)

print("Kërkesa për trajnim:", X_train.shape[0])
print("Kërkesa për testim:", X_test.shape[0])

# Kontrollimi i shpërndarjes së kategorive
print("\nShpërndarja e kategorive në trajnim:")
print(y_train.value_counts())


# FAZA 3 - Shndërrimi i tekstit me TF-IDF

# Krijimi i objektit TF-IDF
vectorizer = TfidfVectorizer()

# Mësimi i fjalorit vetëm nga të dhënat e trajnimit
X_train_tfidf = vectorizer.fit_transform(X_train)

# Shndërrimi i të dhënave të testimit
X_test_tfidf = vectorizer.transform(X_test)

print("\nDimensionet e trajnimit:", X_train_tfidf.shape)
print("Dimensionet e testimit:", X_test_tfidf.shape)


# FAZA 4 - Trajnimi i Logistic Regression

# Krijimi i modelit me pesha të balancuara
model = LogisticRegression(
    max_iter=1000,
    class_weight="balanced",
    random_state=42
)

# Trajnimi vetëm me të dhënat e trajnimit
model.fit(X_train_tfidf, y_train)

print("\nModeli Logistic Regression u trajnua me sukses!")


# FAZA 5 - Trajnimi i Naive Bayes

# Krijimi i modelit Naive Bayes
nb_model = MultinomialNB()

# Trajnimi me të njëjtat të dhëna
nb_model.fit(X_train_tfidf, y_train)

print("Modeli Naive Bayes u trajnua me sukses!")


# FAZA 6 - Testimi me një kërkesë të re

new_ticket = "The office WiFi is extremely slow and keeps disconnecting"

# Pastrimi i kërkesës
cleaned_ticket = clean_text(new_ticket)

# Shndërrimi në vlera numerike
ticket_vector = vectorizer.transform([cleaned_ticket])

# Parashikimi me të dy algoritmet
prediction_lr = model.predict(ticket_vector)
prediction_nb = nb_model.predict(ticket_vector)

print("\nKërkesa:", new_ticket)
print("Logistic Regression:", prediction_lr[0])
print("Naive Bayes:", prediction_nb[0])


# FAZA 7 - Vlerësimi i modeleve

# Parashikimet mbi të dhënat e testimit
y_pred = model.predict(X_test_tfidf)
nb_predictions = nb_model.predict(X_test_tfidf)

# Llogaritja e Accuracy
accuracy = accuracy_score(y_test, y_pred)
nb_accuracy = accuracy_score(y_test, nb_predictions)

print("\nKrahasimi i Accuracy:")
print(f"Logistic Regression: {accuracy * 100:.2f}%")
print(f"Naive Bayes: {nb_accuracy * 100:.2f}%")


# FAZA 8 - Analiza e parashikimeve

# Krahasimi i kategorive reale me ato të parashikuara
results = pd.DataFrame({
    "Kategoria reale": y_test.to_numpy(),
    "Kategoria e parashikuar": y_pred
})

# Kontrollimi i parashikimeve
results["Saktë"] = (
    results["Kategoria reale"] ==
    results["Kategoria e parashikuar"]
)

print("\nKrahasimi i parashikimeve - Logistic Regression:")
print(results.to_string(index=False))

print("\nParashikime të sakta:", results["Saktë"].sum())
print("Parashikime të gabuara:", (~results["Saktë"]).sum())


# FAZA 9 - Raportet e klasifikimit

print("\nRaporti i Logistic Regression:")
print(classification_report(
    y_test,
    y_pred,
    zero_division=0
))

print("\nRaporti i Naive Bayes:")
print(classification_report(
    y_test,
    nb_predictions,
    zero_division=0
))


# FAZA 10 - Confusion Matrix për Logistic Regression

# Renditja e kategorive
labels = sorted(y.unique())

# Krijimi i matricës
cm_lr = confusion_matrix(
    y_test,
    y_pred,
    labels=labels
)

# Përgatitja e grafikut
display_lr = ConfusionMatrixDisplay(
    confusion_matrix=cm_lr,
    display_labels=labels
)

display_lr.plot(cmap="Blues")

plt.title("Confusion Matrix - Logistic Regression")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()

# Ruajtja e grafikut
plt.savefig(
    "docs/confusion_matrix_logistic_regression.png",
    dpi=300
)

plt.show()


# FAZA 11 - Confusion Matrix për Naive Bayes

# Krijimi i matricës
cm_nb = confusion_matrix(
    y_test,
    nb_predictions,
    labels=labels
)

# Përgatitja e grafikut
display_nb = ConfusionMatrixDisplay(
    confusion_matrix=cm_nb,
    display_labels=labels
)

display_nb.plot(cmap="Blues")

plt.title("Confusion Matrix - Naive Bayes")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()

# Ruajtja e grafikut
plt.savefig(
    "docs/confusion_matrix_naive_bayes.png",
    dpi=300
)

plt.show()


# FAZA 12 - Krahasimi i metrikave

# Krijimi i tabelës krahasuese
comparison = pd.DataFrame({
    "Modeli": ["Logistic Regression", "Naive Bayes"],

    "Accuracy": [
        accuracy,
        nb_accuracy
    ],

    "Macro Precision": [
        precision_score(
            y_test, y_pred,
            average="macro",
            zero_division=0
        ),
        precision_score(
            y_test, nb_predictions,
            average="macro",
            zero_division=0
        )
    ],

    "Macro Recall": [
        recall_score(
            y_test, y_pred,
            average="macro",
            zero_division=0
        ),
        recall_score(
            y_test, nb_predictions,
            average="macro",
            zero_division=0
        )
    ],

    "Macro F1-Score": [
        f1_score(
            y_test, y_pred,
            average="macro",
            zero_division=0
        ),
        f1_score(
            y_test, nb_predictions,
            average="macro",
            zero_division=0
        )
    ]
})

# Shfaqja e tabelës krahasuese
print("\nTabela krahasuese e algoritmeve:")
print(comparison.to_string(index=False))

# Ruajtja e rezultateve në CSV
comparison.to_csv(
    "docs/model_comparison.csv",
    index=False
)

print("\nRezultatet krahasuese u ruajtën me sukses!")

# FAZA 13 - Analiza e klasifikimeve të gabuara

error_analysis = pd.DataFrame({
    "Teksti origjinal": data.loc[y_test.index, "text"].values,
    "Kategoria reale": y_test.values,
    "Parashikimi": y_pred
})

errors = error_analysis[
    error_analysis["Kategoria reale"] != error_analysis["Parashikimi"]
]

print("\n--- Analiza e gabimeve ---")
print(errors.to_string(index=False))

# FAZA 14 - Cross-Validation

from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.pipeline import make_pipeline

print("\n--- Cross-Validation (5-Fold) ---")

cv = StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)

# Logistic Regression
lr_pipeline = make_pipeline(
    TfidfVectorizer(),
    LogisticRegression(
        max_iter=1000,
        class_weight="balanced",
        random_state=42
    )
)

lr_scores = cross_val_score(
    lr_pipeline,
    X_train,
    y_train,
    cv=cv,
    scoring="accuracy"
)

# Naive Bayes
nb_pipeline = make_pipeline(
    TfidfVectorizer(),
    MultinomialNB()
)

nb_scores = cross_val_score(
    nb_pipeline,
    X_train,
    y_train,
    cv=cv,
    scoring="accuracy"
)

print("Logistic Regression:", lr_scores)
print("Mesatarja LR:", lr_scores.mean())

print("Naive Bayes:", nb_scores)
print("Mesatarja NB:", nb_scores.mean())

# FAZA 15 - Ruajtja e rezultateve të Cross-Validation

cv_results = pd.DataFrame({
    "Fold": [1, 2, 3, 4, 5],
    "Logistic Regression": lr_scores,
    "Naive Bayes": nb_scores
})

cv_results.to_csv(
    "docs/cross_validation_results.csv",
    index=False
)

print("\nRezultatet e Cross-Validation u ruajtën me sukses!")

# FAZA 16 - Testimi me kërkesa të reja

new_tickets = [
    "My account requires a verification code that never arrives",
    "The application stops working when I upload documents",
    "Our office internet connection has frequent packet loss",
    "Please give me permission to open the finance dashboard"
]

print("\n--- Testimi me kërkesa të reja ---")

for ticket in new_tickets:
    cleaned = clean_text(ticket)
    ticket_vector = vectorizer.transform([cleaned])

    prediction = model.predict(ticket_vector)[0]

    print(f"\nKërkesa: {ticket}")
    print(f"Kategoria e parashikuar: {prediction}")

    # FAZA 17 - Ruajtja e modelit Logistic Regression

import joblib
import os

# Krijimi i folderit models nëse nuk ekziston
os.makedirs("models", exist_ok=True)

# Ruajtja e modelit
joblib.dump(model, "models/logistic_regression.pkl")

# Ruajtja e TF-IDF
joblib.dump(vectorizer, "models/tfidf_vectorizer_lr.pkl")

print("\nModeli Logistic Regression dhe TF-IDF u ruajtën me sukses!")