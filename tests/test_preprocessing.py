import unittest
from src.preprocessing import clean_text


class TestPreprocessing(unittest.TestCase):

    def test_lowercase(self):
        self.assertEqual(clean_text("HELLO WORLD"), "hello world")

    def test_special_characters(self):
        self.assertEqual(clean_text("ERROR!!!"), "error")

    def test_empty_text(self):
        self.assertEqual(clean_text(""), "")


if __name__ == "__main__":
    unittest.main()