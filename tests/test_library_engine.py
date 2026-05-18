import unittest
import pandas as pd
import os

from src.library_engine import process_records


class TestLibraryEngine(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.fine_df, cls.summary_df = process_records(
            "data/books.csv",
            "data/borrow_records.csv"
        )

    def test_invalid_book_rejected(self):
        self.assertFalse(
            (self.fine_df["book_id"] == "INVALID").any()
        )

    def test_invalid_date_ignored(self):
        self.assertFalse(
            self.fine_df["borrow_date"].astype(str).str.contains(
                "invalid", case=False
            ).any()
        )

    def test_no_fine_within_due_date(self):
        within_due = self.fine_df[self.fine_df["days_used"] <= 5]
        self.assertTrue((within_due["fine"] == 0).all())

    def test_fine_calculation(self):
        late_records = self.fine_df[self.fine_df["days_used"] > 5]

        for _, row in late_records.iterrows():
            expected = (row["days_used"] - 5) * 20
            self.assertEqual(row["fine"], expected)

    def test_late_return_flag(self):
        late_records = self.fine_df[self.fine_df["fine"] > 0]
        self.assertTrue(
            (late_records["late_return"] == "YES").all()
        )


if __name__ == "__main__":
    unittest.main()