
"""Moduli për ruajtjen e historikut të klasifikimeve."""

import csv
from datetime import datetime
from pathlib import Path

from src.classifier import requires_manual_review


BASE_DIR = Path(__file__).resolve().parent.parent
HISTORY_FILE = BASE_DIR / "docs" / "prediction_history.csv"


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


def save_prediction(
    ticket,
    prediction,
    confidence,
    probabilities,
    classes,
    history_file=HISTORY_FILE
):
    """Ruan rezultatin e klasifikimit në fajllin CSV."""

    history_file = Path(history_file)

    # Krijimi i folderit nëse nuk ekziston
    history_file.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    write_header = (
        not history_file.exists()
        or history_file.stat().st_size == 0
    )

    probability_by_category = dict(
        zip(classes, probabilities)
    )

    with history_file.open(
        "a",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.writer(file)

        if write_header:
            writer.writerow(COLUMNS)

        writer.writerow([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            ticket,
            prediction,
            round(confidence, 2),
            requires_manual_review(confidence),
            round(
                probability_by_category.get("Login Issue", 0) * 100,
                2
            ),
            round(
                probability_by_category.get("Software Issue", 0) * 100,
                2
            ),
            round(
                probability_by_category.get("Network Issue", 0) * 100,
                2
            ),
            round(
                probability_by_category.get("Access Request", 0) * 100,
                2
            )
        ])
