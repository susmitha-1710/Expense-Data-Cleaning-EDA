# Expense Data Cleaning and EDA

## Objective
To clean fictional expense data and perform
exploratory data analysis using Python.

## Technologies
- Python
- NumPy
- Pandas
- Matplotlib

## Steps Performed
1. Load expense dataset.
2. Identify missing values.
3. Remove duplicate records.
4. Handle invalid amounts.
5. Perform median imputation.
6. Generate cleaned dataset.
7. Calculate category-wise expenses.
8. Visualize expenses using a bar chart.

## Execution

Install dependencies:

pip install pandas numpy matplotlib

Run:

python expense_analysis.py

Run tests:

python -m unittest -v test_expense_analysis.py

## Observations
- Duplicate records were removed.
- Missing values were handled.
- Invalid expense amounts were corrected.
- Category-wise expense totals were calculated.

## Limitations
- Dataset contains fictional records.
- Median imputation may affect expense totals.
- Small datasets may not represent actual spending patterns.
