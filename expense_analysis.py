import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Step 1: Load the original dataset
df = pd.read_csv("expenses.csv")

print("Original Dataset:")
print(df)

print("\nDataset Information:")
print(df.info())

# Step 2: Remove duplicate records
df = df.drop_duplicates()

# Step 3: Handle missing categorical values
df["Category"] = df["Category"].fillna("Uncategorized")
df["Description"] = df["Description"].fillna("No description")
df["Merchant"] = df["Merchant"].fillna("Unknown merchant")

# Step 4: Convert Amount into numeric format
df["Amount"] = pd.to_numeric(
    df["Amount"], errors="coerce"
)

# Step 5: Handle negative amounts
df.loc[df["Amount"] < 0, "Amount"] = np.nan

# Step 6: Handle missing expense amounts
if df["Amount"].notna().any():
    median_amount = df["Amount"].median()
    df["Amount"] = df["Amount"].fillna(median_amount)
else:
    df["Amount"] = df["Amount"].fillna(0)

# Step 7: Handle missing dates
df["Date"] = df["Date"].fillna("Unknown date")

# Step 8: Save cleaned dataset
df.to_csv("clean.csv", index=False)

print("\nCleaned Dataset:")
print(df)

# Step 9: Exploratory Data Analysis
print("\nStatistical Summary:")
print(df["Amount"].describe())

# Step 10: Category-wise expense calculation
category_expenses = df.groupby("Category")["Amount"].sum()

print("\nCategory-wise Expense Totals:")
print(category_expenses)

# Save category totals
category_expenses.to_csv("category_totals.csv")

# Step 11: Create bar chart
plt.figure(figsize=(10, 6))

bars = plt.bar(
    category_expenses.index,
    category_expenses.values
)

plt.bar_label(bars, fmt="%.2f")

plt.xlabel("Expense Category")
plt.ylabel("Total Expense")
plt.title("Category-wise Expense Analysis")

plt.xticks(rotation=30)
plt.grid(axis="y", alpha=0.3)

plt.tight_layout()

plt.savefig("category_expenses.png")

plt.show()

print("\nAnalysis completed successfully!")
