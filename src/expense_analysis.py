import pandas as pd

# Load dataset
df = pd.read_csv("data/Personal_Finance_Dataset.csv")

# Separate income and expenses
expense_df = df[df["Type"] == "Expense"]
income_df = df[df["Type"] == "Income"]

# Total Income
print("Total Income:")
print(income_df["Amount"].sum())

# Total Expenses
print("\nTotal Expenses:")
print(expense_df["Amount"].sum())

# Category-wise Expenses
print("\nCategory Wise Expenses:")
print(expense_df.groupby("Category")["Amount"].sum())

# Highest Spending Category
print("\nHighest Spending Category:")
print(expense_df.groupby("Category")["Amount"].sum().idxmax())

# Lowest Spending Category
print("\nLowest Spending Category:")
print(expense_df.groupby("Category")["Amount"].sum().idxmin())