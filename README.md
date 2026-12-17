# Expense Tracker CLI

A simple Python command-line application to record, view, search, and manage daily expenses. Expense records are stored locally in a CSV file.

## Features

- Add an expense with category, description, amount, and date.
- View all saved expenses and the total spending.
- Filter expenses by category.
- Delete an expense using its ID.
- Store data in `expenses.csv` so records remain available after closing the program.
- Validate positive amounts and dates.

## Requirements

- Python 3.8 or later
- No third-party packages required

## How to run

1. Download or clone this repository.
2. Open a terminal in the project folder.
3. Run:

   ```bash
   python expense_tracker.py
   ```

   On some systems, use `python3 expense_tracker.py`.

4. Follow the menu and enter a number from 1 to 6.

## Run the tests

```bash
python -m unittest
```

## Files

- `expense_tracker.py` — main application.
- `expenses.csv` — local data file; the application creates it when the first expense is added.
- `test_expense_tracker.py` — basic automated tests.

## What I learned

Building this project helped me practise Python functions, loops, conditionals, input validation, exception handling, CSV file handling, date validation, and unit testing. It also helped me understand how to divide a program into smaller reusable functions.

## Note

This is an educational project. Expense data is stored locally in a plain CSV file and is not encrypted. Do not use it to store sensitive financial information.
