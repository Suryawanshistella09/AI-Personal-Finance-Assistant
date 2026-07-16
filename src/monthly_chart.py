import pandas as pd
import matplotlib.pyplot as plt
df=pd.read_csv("data/Personal_Finance_Dataset.csv")
df["Date"]=pd.to_datetime(df["Date"])
df["Month"]=df["Date"].dt.month
expense_df=df[df["Type"]=="Expense"]
monthly_expense=expense_df.groupby("Month")["Amount"].sum()
plt.figure(figsize=(10,6))
plt.plot(monthly_expense.index,monthly_expense.values,marker="o")
plt.title("Monthly Expense Trend")
plt.xlabel("Month")
plt.ylabel(" Expense Amount")
plt.grid(True)
plt.show()