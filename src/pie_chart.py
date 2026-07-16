import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("data/Personal_Finance_Dataset.csv")

# Filter expenses
expense_df = df[df["Type"] == "Expense"]

# Category-wise expense totals
category_expense = expense_df.groupby("Category")["Amount"].sum()

# Pie chart
plt.figure(figsize=(8,8))
plt.pie(
    category_expense,
    labels=category_expense.index,
    autopct="%1.1f%%"
)

plt.title("Expense Distribution by Category")
plt.show()