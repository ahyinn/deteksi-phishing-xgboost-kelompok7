import unittest

import pandas as pd

from src.common import clean_dataset


class CleanDatasetTest(unittest.TestCase):
    def test_removes_duplicate_urls_and_filename(self):
        df = pd.DataFrame({
            "URL": ["a", "a", "b"],
            "FILENAME": ["x", "y", "z"],
            "label": [0, 1, 1],
            "feature": [10, 20, 30],
        })

        cleaned = clean_dataset(df)

        self.assertEqual(cleaned["URL"].tolist(), ["a", "b"])
        self.assertEqual(cleaned["label"].tolist(), [0, 1])
        self.assertNotIn("FILENAME", cleaned.columns)

    def test_rejects_missing_values(self):
        df = pd.DataFrame({
            "URL": ["a"],
            "FILENAME": ["x"],
            "label": [None],
            "feature": [10],
        })

        with self.assertRaisesRegex(ValueError, "nilai kosong"):
            clean_dataset(df)


if __name__ == "__main__":
    unittest.main()
