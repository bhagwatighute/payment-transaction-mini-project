# Automated Data Quality Tests

import sys
import unittest
from pathlib import Path
import pandas as pd

# Project paths
root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root / "src"))

from cleaning import clean_transactions
from validation import validate_transactions

# Load dataset
df = pd.read_csv(
    root / "data" / "processed" / "processed_transactions.csv"
)


class TestDataQuality(unittest.TestCase):

    def test_cleaning_preserves_rows(self):
        cleaned = clean_transactions(df)
        self.assertEqual(len(cleaned), len(df))

    def test_timestamp_conversion(self):
        cleaned = clean_transactions(df)
        self.assertTrue(
            pd.api.types.is_datetime64_any_dtype(
                cleaned["transaction_timestamp"]
            )
        )

    def test_validation_report(self):
        report = validate_transactions(df)
        self.assertEqual(len(report), 17)

    def test_duplicate_check(self):
        report = validate_transactions(df)
        result = report.loc[
            report["validation_check"] == "Duplicate Transaction IDs",
            "affected_records"
        ].iloc[0]
        self.assertEqual(result, 30)


if __name__ == "__main__":
    unittest.main()