
"""Ndërfaqja e terminalit për Smart Support Classifier."""

from src.classifier import (
    predict_ticket,
    get_categories,
    requires_manual_review
)
from src.history import save_prediction


def display_probabilities(probabilities):
    """Shfaq probabilitetet për secilën kategori."""

    print("\nProbabilitetet sipas kategorive:")

    for category, probability in zip(
        get_categories(), probabilities
    ):
        print(f"{category}: {probability * 100:.2f}%")


def test_predictions():
    """Demonstron klasifikimin me katër kërkesa shembull."""

    new_tickets = [
        "I cannot log into my account",
        "The software crashes when I open a file",
        "My internet connection keeps disconnecting",
        "Please grant me access to the shared folder"
    ]

    print("\n--- Parashikimet e Logistic Regression ---")

    for ticket in new_tickets:
        prediction, confidence, probabilities = predict_ticket(ticket)

        print(f"\nKërkesa: {ticket}")
        print(f"Kategoria: {prediction}")
        print(f"Niveli i besueshmërisë: {confidence:.2f}%")

        display_probabilities(probabilities)


def interactive_classifier():
    """Mundëson klasifikimin interaktiv përmes terminalit."""

    print("\n--- Smart Support Classifier ---")
    print("Shkruaj një kërkesë teknike për klasifikim.")
    print("Shkruaj 'exit' për të përfunduar.\n")

    while True:
        try:
            ticket = input("Kërkesa teknike: ").strip()

        except (KeyboardInterrupt, EOFError):
            print("\nProgrami u përfundua.")
            break

        if ticket.lower() == "exit":
            print("Programi u përfundua.")
            break

        if not ticket:
            print("Ju lutem shkruani një kërkesë.\n")
            continue

        try:
            prediction, confidence, probabilities = predict_ticket(
                ticket
            )

        except ValueError as error:
            print(f"{error}\n")
            continue

        print(f"\nKategoria e parashikuar: {prediction}")
        print(f"Niveli i besueshmërisë: {confidence:.2f}%")

        display_probabilities(probabilities)

        if requires_manual_review(confidence):
            print("\nKUJDES: Besueshmëri e ulët!")
            print("Kërkesa duhet të kontrollohet manualisht.\n")

        else:
            print("\nParashikimi ka kaluar pragun e besueshmërisë.\n")

        try:
            save_prediction(
                ticket=ticket,
                prediction=prediction,
                confidence=confidence,
                probabilities=probabilities,
                classes=get_categories()
            )

        except OSError as error:
            print(f"Gabim gjatë ruajtjes së historikut: {error}\n")


if __name__ == "__main__":
    test_predictions()
    interactive_classifier()
