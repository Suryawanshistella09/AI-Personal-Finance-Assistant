import pandas as pd

df = pd.read_csv("data/preprocessed_finance_dataset.csv")

income = df[df["Transaction Type"] == "credit"]["Amount"].sum()
expense = df[df["Transaction Type"] == "debit"]["Amount"].sum()
savings = income - expense

category_expense = (
    df[df["Transaction Type"] == "debit"]
    .groupby("Category")["Amount"]
    .sum()
    .sort_values(ascending=False)
)

report = pd.DataFrame({
    "Metric": ["Total Income", "Total Expense", "Savings"],
    "Amount": [income, expense, savings]
})

with pd.ExcelWriter("data/finance_report.xlsx") as writer:
    report.to_excel(writer, sheet_name="Summary", index=False)
    category_expense.to_excel(writer, sheet_name="Category Expenses")

print("Excel report generated successfully!")
print("File saved as: data/finance_report.xlsx")