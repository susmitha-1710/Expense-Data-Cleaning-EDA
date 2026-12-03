import unittest
import pandas as pd

from expense_analysis import (
    clean_expenses,
    calculate_category_totals
)


class ExpenseAnalysisTests(unittest.TestCase):

    def setUp(self):
        self.data = pd.DataFrame([
            ["2026-02-01", "Food", "Lunch", 100, "Cafe"],
            ["2026-02-01", "Food", "Lunch", 100, "Cafe"],
            ["2026-02-02", None, "Bus", None, "Station"],
            ["2026-02-03", "Health", "Medicine", -20, "Pharmacy"]
        ], columns=[
            "Date", "Category", "Description",
            "Amount", "Merchant"
        ])

    def test_duplicate_removal(self):
        result = clean_expenses(self.data)
        self.assertEqual(len(result), 3)

    def test_missing_values(self):
        result = clean_expenses(self.data)
        self.assertEqual(
            result.loc[1, "Category"],
            "Uncategorized"
        )

    def test_category_totals(self):
        result = clean_expenses(self.data)
        totals = calculate_category_totals(result)

        self.assertAlmostEqual(
            totals["Total_Expense"].sum(),
            result["Amount"].sum()
        )

    def test_empty_dataset(self):
        empty = pd.DataFrame(columns=[
            "Date", "Category", "Description",
            "Amount", "Merchant"
        ])

        result = clean_expenses(empty)
        self.assertEqual(len(result), 0)

    def test_invalid_amounts(self):
        data = self.data.iloc[[0]].copy()
        data["Amount"] = "invalid"

        result = clean_expenses(data)

        self.assertEqual(result.loc[0, "Amount"], 0)

if __name__ == "__main__":
    unittest.main()
