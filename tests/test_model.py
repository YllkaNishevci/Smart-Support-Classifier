
import unittest
import joblib

from src.preprocessing import clean_text
from src.predict import predict_ticket


class TestModel(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.model = joblib.load(
            "models/logistic_regression_improved.pkl"
        )

        cls.vectorizer = joblib.load(
            "models/tfidf_vectorizer_improved.pkl"
        )

    # TESTI 1 - Kontrollimi i parashikimit
    def test_model_prediction(self):
        ticket = clean_text(
            "My internet connection is down"
        )

        vector = self.vectorizer.transform([ticket])
        prediction = self.model.predict(vector)[0]

        self.assertIn(prediction, self.model.classes_)

    # TESTI 2 - Shuma e probabiliteteve
    def test_probabilities_sum(self):
        ticket = clean_text(
            "I cannot access my account"
        )

        vector = self.vectorizer.transform([ticket])
        probabilities = self.model.predict_proba(vector)[0]

        self.assertAlmostEqual(
            sum(probabilities),
            1.0,
            places=5
        )

    # TESTI 3 - Kontrollimi i kater kategorive
    def test_four_categories(self):
        self.assertEqual(
            len(self.model.classes_),
            4
        )

    # TESTI 4 - Konsistenca e parashikimeve
    def test_prediction_consistency(self):
        ticket = clean_text(
            "My internet connection keeps disconnecting"
        )

        vector = self.vectorizer.transform([ticket])

        prediction1 = self.model.predict(vector)[0]
        prediction2 = self.model.predict(vector)[0]

        probabilities1 = self.model.predict_proba(vector)[0]
        probabilities2 = self.model.predict_proba(vector)[0]

        self.assertEqual(prediction1, prediction2)

        for p1, p2 in zip(probabilities1, probabilities2):
            self.assertAlmostEqual(
                p1,
                p2,
                places=6
            )

    # TESTI 5 - Kerkesa e pavlefshme
    def test_invalid_ticket(self):
        with self.assertRaises(ValueError):
            predict_ticket("!!!")


if __name__ == "__main__":
    unittest.main()
