import csv
import os
from datetime import datetime

COLUMNS = [
    "Timestamp",
    "Ticket",
    "Predicted Category",
    "Confidence",
    "Manual Review",
    "Login Issue Probability",
    "Software Issue Probability",
    "Network Issue Probability",
    "Access Request Probability"
]


def save_prediction(ticket, prediction, confidence,
                    probabilities, classes,
                    history_file="docs/prediction_history.csv"):

    file_exists = os.path.exists(history_file)
    probability_by_category = dict(zip(classes, probabilities))

    with open(history_file, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        if not file_exists or os.path.getsize(history_file) == 0:
            writer.writerow(COLUMNS)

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