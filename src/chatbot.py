import pandas as pd

df = pd.read_csv("data/preprocessed_finance_dataset.csv")

expense_df = df[df["Transaction Type"] == "debit"]
income_df = df[df["Transaction Type"] == "credit"]

total_income = income_df["Amount"].sum()
total_expense = expense_df["Amount"].sum()
savings = total_income - total_expense

print("=" * 60)
print("AI POWERED VIRTUAL PERSONAL FINANCE ASSISTANT")
print("=" * 60)

while True:
    query = input("\nYou: ").lower().strip()

    if query in ["exit", "quit", "bye"]:
        print("Bot: Thank you for using Personal Finance Assistant!")
        break

    elif "income" in query:
        print(f"Bot: Your total income is ₹{total_income:.2f}")

    elif "expense" in query or "spent" in query:
        if "highest" in query or "most" in query:
            category_expense = expense_df.groupby("Category")["Amount"].sum()
            top_category = category_expense.idxmax()
            top_amount = category_expense.max()
            print(f"Bot: Your highest spending category is {top_category} with ₹{top_amount:.2f}")
        else:
            print(f"Bot: Your total expense is ₹{total_expense:.2f}")

    elif "saving" in query or "savings" in query:
        print(f"Bot: Your savings are ₹{savings:.2f}")
        if savings > 0:
            print("Bot: Financial Status: Good. You are saving money.")
        else:
            print("Bot: Warning. Your expenses are higher than income.")

    elif "budget" in query or "recommend" in query:
        category_expense = expense_df.groupby("Category")["Amount"].sum().sort_values(ascending=False)
        top_category = category_expense.index[0]
        top_amount = category_expense.iloc[0]
        percent = (top_amount / total_expense) * 100

        print(f"Bot: Your highest spending is in {top_category}: ₹{top_amount:.2f}")
        print(f"Bot: This is {percent:.2f}% of your total expenses.")
        print(f"Bot: Recommendation: Try to reduce spending in this category by 10%.")

    elif "category" in query:
        print("Bot: Available categories are:")
        for cat in sorted(df["Category"].unique()):
            print("-", cat)

    else:
        matched = False

        for category in df["Category"].unique():
            if category.lower() in query:
                amount = expense_df[expense_df["Category"] == category]["Amount"].sum()
                print(f"Bot: You spent ₹{amount:.2f} on {category}.")
                matched = True
                break

        if not matched:
            print("Bot: I can answer about income, expense, savings, budget, highest spending, and category-wise spending.")