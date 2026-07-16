import pandas as pd

df = pd.read_csv("data/Personal_Finance_Dataset.csv")

# Convert Date column to datetime
df["Date"] = pd.to_datetime(df["Date"])

# Extract Month and Year
df["Month"] = df["Date"].dt.month
df["Year"] = df["Date"].dt.year

# Filter expenses only
expense_df = df[df["Type"] == "Expense"]

# Monthly total expenses
monthly_expense = expense_df.groupby("Month")["Amount"].sum()

print("Monthly Expense Summary:")
print(monthly_expense)

print("\nHighest Spending Month:")
print(monthly_expense.idxmax())

print("\nLowest Spending Month:")
print(monthly_expense.idxmin())