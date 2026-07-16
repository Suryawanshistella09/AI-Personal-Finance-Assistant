import pandas as pd
from datetime import datetime

file_path = "data/preprocessed_finance_dataset.csv"

df = pd.read_csv(file_path)

description = input("Enter Description: ")
amount = float(input("Enter Amount: "))
transaction_type = input("Enter Transaction Type debit/credit: ")
category = input("Enter Category: ")
account_name = input("Enter Account Name: ")

date = datetime.today()

new_row = {
    "Date": date,
    "Description": description.lower().strip(),
    "Amount": amount,
    "Transaction Type": transaction_type.lower().strip(),
    "Category": category.strip(),
    "Account Name": account_name.strip(),
    "Month": date.strftime("%Y-%m"),
    "Year": date.year,
    "Month_Number": date.month,
    "Month_Name": date.strftime("%B")
}

df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)

df.to_csv(file_path, index=False)

print("Transaction added successfully!")