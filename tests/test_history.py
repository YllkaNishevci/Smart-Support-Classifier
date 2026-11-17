
import csv
import tempfile
import unittest
from pathlib import Path

from src.history import save_prediction, COLUMNS


class TestHistory(unittest.TestCase):

    # TESTI 1 - Ruajtja e nje parashikimi
    def test_save_prediction(self):
        with tempfile.TemporaryDirectory() as folder:
            history_file = str(Path(folder) / "history.csv")

            classes = [
                "Access Request",
                "Login Issue",
                "Network Issue",
                "Software Issue"
            ]

            probabilities = [0.10, 0.20, 0.60, 0.10]

            save_prediction(
                ticket="My internet is down",
                prediction="Network Issue",
                confidence=60.0,
                probabilities=probabilities,
                classes=classes,
                history_file=history_file
            )

            with open(history_file, newline="", encoding="utf-8") as file:
                rows = list(csv.reader(file))

            self.assertEqual(rows[0], COLUMNS)
            self.assertEqual(len(rows), 2)
            self.assertEqual(rows[1][1], "My internet is down")
            self.assertEqual(rows[1][2], "Network Issue")
            self.assertEqual(float(rows[1][3]), 60.0)
            self.assertEqual(rows[1][4], "False")
            self.assertEqual(float(rows[1][7]), 60.0)

    # TESTI 2 - Ruajtja e disa parashikimeve
    def test_multiple_predictions(self):
        with tempfile.TemporaryDirectory() as folder:
            history_file = str(Path(folder) / "history.csv")

            classes = [
                "Access Request",
                "Login Issue",
                "Network Issue",
                "Software Issue"
            ]

            for i in range(3):
                save_prediction(
                    ticket=f"Test ticket {i}",
                    prediction="Network Issue",
                    confidence=60.0,
                    probabilities=[0.10, 0.20, 0.60, 0.10],
                    classes=classes,
                    history_file=history_file
                )

            with open(history_file, newline="", encoding="utf-8") as file:
                rows = list(csv.reader(file))

            # 1 header + 3 parashikime = 4 rreshta
            self.assertEqual(len(rows), 4)

            # Kontrollo header-in
            self.assertEqual(rows[0], COLUMNS)

            # Header-i duhet te shfaqet vetem nje here
            self.assertEqual(
                sum(row == COLUMNS for row in rows),
                1
            )

            # Kontrollo te tri kerkesat
            self.assertEqual(rows[1][1], "Test ticket 0")
            self.assertEqual(rows[2][1], "Test ticket 1")
            self.assertEqual(rows[3][1], "Test ticket 2")


if __name__ == "__main__":
    unittest.main()
