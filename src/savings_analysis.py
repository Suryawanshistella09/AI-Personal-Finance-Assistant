import pandas as pd
df = pd.read_csv("data/Personal_Finance_Dataset.csv")
income_df=df[df["Type"]=="Income"]
expense_df=df[df["Type"]=="Expense"]
total_income=income_df["Amount"].sum()
total_expense=expense_df["Amount"].sum()
savings=total_income-total_expense
print("===== Savings Analysis =====")
print(f"Total Income: ₹{total_income:,.2f}")
print(f"Total Expense: ₹{total_expense:,.2f}")
print(f"Savings: ₹{savings:,.2f}")
if savings>0:
    print("You are saving money. Keep it up!")
else:
    print("You are spending more than you earn. Consider adjusting your spending habits.")