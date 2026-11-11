
import joblib
import csv
import os
from datetime import datetime
from src.preprocessing import clean_text


# FAZA 1 - Ngarkimi i modelit dhe TF-IDF
model = joblib.load("models/logistic_regression_improved.pkl")
vectorizer = joblib.load("models/tfidf_vectorizer_improved.pkl")


# FAZA 2 - Klasifikimi dhe niveli i besueshmerise
def predict_ticket(ticket):
    cleaned_ticket = clean_text(ticket)
    ticket_vector = vectorizer.transform([cleaned_ticket])

    prediction = model.predict(ticket_vector)[0]
    probabilities = model.predict_proba(ticket_vector)[0]

    # Shfaqja e probabiliteteve per secilen kategori
    print("\nProbabilitetet sipas kategorive:")

    for category, probability in zip(model.classes_, probabilities):
        print(f"{category}: {probability * 100:.2f}%")

    confidence = max(probabilities) * 100

    return prediction, confidence


# FAZA 3 - Testimi me kerkesa te reja
new_tickets = [
    "I cannot log into my account",
    "The software crashes when I open a file",
    "My internet connection keeps disconnecting",
    "Please grant me access to the shared folder"
]

print("\n--- Parashikimet e Logistic Regression ---")

for ticket in new_tickets:
    prediction, confidence = predict_ticket(ticket)

    print(f"\nKerkesa: {ticket}")
    print(f"Kategoria: {prediction}")
    print(f"Niveli i besueshmerise: {confidence:.2f}%")


# FAZA 4 - Klasifikimi interaktiv
print("\n--- Smart Support Classifier ---")
print("Shkruaj nje kerkese teknike per klasifikim.")
print("Shkruaj 'exit' per te perfunduar.\n")

while True:
    ticket = input("Kerkesa teknike: ").strip()

    if ticket.lower() == "exit":
        print("Programi u perfundua.")
        break

    if not ticket:
        print("Ju lutem shkruani nje kerkese.\n")
        continue

    prediction, confidence = predict_ticket(ticket)

    print(f"Kategoria e parashikuar: {prediction}")
    print(f"Niveli i besueshmerise: {confidence:.2f}%\n")

    # FAZA 5 - Paralajmerimi per besueshmeri te ulet
    if confidence < 50:
        print("KUJDES: Besueshmeri e ulet!")
        print("Kjo kerkese duhet te kontrollohet manualisht.\n")
    else:
        print("Parashikimi ka kaluar pragun e besueshmerise.\n")

    # FAZA 6 - Ruajtja e historikut te klasifikimeve
    history_file = "docs/prediction_history.csv"

    file_exists = os.path.exists(history_file)

    cleaned_ticket = clean_text(ticket)
    ticket_vector = vectorizer.transform([cleaned_ticket])
    probabilities = model.predict_proba(ticket_vector)[0]

    probability_by_category = dict(zip(model.classes_, probabilities))

    with open(history_file, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow([
                "Timestamp",
                "Ticket",
                "Predicted Category",
                "Confidence",
                "Manual Review",
                "Login Issue Probability",
                "Software Issue Probability",
                "Network Issue Probability",
                "Access Request Probability"
            ])

        writer.writerow([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            ticket,
            prediction,
            round(confidence, 2),
            confidence < 50,
            round(probability_by_category.get("Login Issue", 0) * 100, 2),
            round(probability_by_category.get("Software Issue", 0) * 100, 2),
            round(probability_by_category.get("Network Issue", 0) * 100, 2),
            round(probability_by_category.get("Access Request", 0) * 100, 2)
        ])
