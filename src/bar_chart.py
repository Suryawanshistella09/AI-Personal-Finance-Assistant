import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("data/Personal_Finance_Dataset.csv")

# Filter only expenses
expense_df = df[df["Type"] == "Expense"]

# Category-wise expense totals
category_expense = expense_df.groupby("Category")["Amount"].sum()

# Create chart
category_expense.plot(kind="bar")

plt.title("Category Wise Expenses")
plt.xlabel("Category")
plt.ylabel("Amount")

plt.tight_layout()
plt.show()