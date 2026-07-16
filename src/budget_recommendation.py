import pandas as pd

df = pd.read_csv("data/preprocessed_finance_dataset.csv")

print("=" * 60)
print("BUDGET RECOMMENDATION")
print("=" * 60)

# Use only debit transactions as expenses
expense_df = df[df["Transaction Type"] == "debit"]

total_expense = expense_df["Amount"].sum()

category_expense = (
    expense_df.groupby("Category")["Amount"]
    .sum()
    .sort_values(ascending=False)
)

print("\nTotal Expense:", round(total_expense, 2))

print("\nCategory-wise Expense:")
print(category_expense)

print("\nRecommendations:")

for category, amount in category_expense.items():
    percentage = (amount / total_expense) * 100

    if percentage >= 20:
        print(f"- High spending in {category}: {percentage:.2f}% of total expenses. Try to reduce it.")
    elif percentage >= 10:
        print(f"- Moderate spending in {category}: {percentage:.2f}% of total expenses. Monitor this category.")
    else:
        print(f"- {category}: {percentage:.2f}% of total expenses. Spending is under control.")

# Savings calculation
income = df[df["Transaction Type"] == "credit"]["Amount"].sum()
savings = income - total_expense

print("\nTotal Income:", round(income, 2))
print("Total Expense:", round(total_expense, 2))
print("Estimated Savings:", round(savings, 2))

if savings > 0:
    print("\nFinancial Status: Good. You are saving money.")
else:
    print("\nFinancial Status: Warning. Expenses are higher than income.")