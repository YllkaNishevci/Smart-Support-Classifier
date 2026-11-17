
import joblib

from src.preprocessing import clean_text
from src.history import save_prediction


# FAZA 1 - Ngarkimi i modelit dhe TF-IDF
model = joblib.load("models/logistic_regression_improved.pkl")
vectorizer = joblib.load("models/tfidf_vectorizer_improved.pkl")


# FAZA 2 - Klasifikimi dhe niveli i besueshmerise
def predict_ticket(ticket):
    cleaned_ticket = clean_text(ticket)

    if not cleaned_ticket.strip():
        raise ValueError("Kerkesa nuk permban tekst te vlefshem.")

    ticket_vector = vectorizer.transform([cleaned_ticket])

    probabilities = model.predict_proba(ticket_vector)[0]
    prediction = model.classes_[probabilities.argmax()]
    confidence = max(probabilities) * 100

    print("\nProbabilitetet sipas kategorive:")

    for category, probability in zip(model.classes_, probabilities):
        print(f"{category}: {probability * 100:.2f}%")

    return prediction, confidence, probabilities


# FAZA 3 - Testimi me kerkesa te reja
def test_predictions():
    new_tickets = [
        "I cannot log into my account",
        "The software crashes when I open a file",
        "My internet connection keeps disconnecting",
        "Please grant me access to the shared folder"
    ]

    print("\n--- Parashikimet e Logistic Regression ---")

    for ticket in new_tickets:
        prediction, confidence, probabilities = predict_ticket(ticket)

        print(f"\nKerkesa: {ticket}")
        print(f"Kategoria: {prediction}")
        print(f"Niveli i besueshmerise: {confidence:.2f}%")


# FAZA 4 - Klasifikimi interaktiv
def interactive_classifier():
    print("\n--- Smart Support Classifier ---")
    print("Shkruaj nje kerkese teknike per klasifikim.")
    print("Shkruaj 'exit' per te perfunduar.\n")

    while True:
        try:
            ticket = input("Kerkesa teknike: ").strip()

        except (KeyboardInterrupt, EOFError):
            print("\nProgrami u perfundua.")
            break

        if ticket.lower() == "exit":
            print("Programi u perfundua.")
            break

        # Kontrollimi i kerkeses bosh
        if not ticket:
            print("Ju lutem shkruani nje kerkese.\n")
            continue

        # Kontrollimi i tekstit pas pastrimit
        if not clean_text(ticket).strip():
            print("Kerkesa nuk permban tekst te vlefshem.\n")
            continue

        # FAZA 5 - Parashikimi
        prediction, confidence, probabilities = predict_ticket(ticket)

        print(f"Kategoria e parashikuar: {prediction}")
        print(f"Niveli i besueshmerise: {confidence:.2f}%\n")

        # FAZA 6 - Kontrollimi i besueshmerise
        if confidence < 50:
            print("KUJDES: Besueshmeri e ulet!")
            print("Kjo kerkese duhet te kontrollohet manualisht.\n")
        else:
            print("Parashikimi ka kaluar pragun e besueshmerise.\n")

        # FAZA 7 - Ruajtja e historikut
        try:
            save_prediction(
                ticket=ticket,
                prediction=prediction,
                confidence=confidence,
                probabilities=probabilities,
                classes=model.classes_
            )

        except OSError as error:
            print(f"Gabim gjate ruajtjes se historikut: {error}\n")


# FAZA 8 - Ekzekutimi kryesor
if __name__ == "__main__":
    test_predictions()
    interactive_classifier()
