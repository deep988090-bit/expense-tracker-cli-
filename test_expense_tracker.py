"""Basic tests for the Expense Tracker. Run: python -m unittest"""
import tempfile
import unittest
from pathlib import Path

from expense_tracker import add_expense, calculate_total, delete_expense, load_expenses


class ExpenseTrackerTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.csv_path = Path(self.temp_dir.name) / "test_expenses.csv"

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_add_and_load_expense(self):
        record = add_expense("food", "Lunch", 120, "2026-12-17", self.csv_path)
        saved = load_expenses(self.csv_path)
        self.assertEqual(record["id"], "1")
        self.assertEqual(saved[0]["category"], "Food")
        self.assertEqual(float(saved[0]["amount"]), 120.0)

    def test_calculate_total(self):
        add_expense("Food", "Lunch", 120, "2026-12-17", self.csv_path)
        add_expense("Travel", "Bus", 30, "2026-12-17", self.csv_path)
        self.assertEqual(calculate_total(load_expenses(self.csv_path)), 150.0)

    def test_reject_non_positive_amount(self):
        with self.assertRaises(ValueError):
            add_expense("Food", "Lunch", 0, "2026-12-17", self.csv_path)

    def test_delete_expense(self):
        add_expense("Food", "Lunch", 120, "2026-12-17", self.csv_path)
        self.assertTrue(delete_expense("1", self.csv_path))
        self.assertEqual(load_expenses(self.csv_path), [])


if __name__ == "__main__":
    unittest.main()
