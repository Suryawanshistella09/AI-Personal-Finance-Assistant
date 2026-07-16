import pandas as pd
import joblib

# Load saved best model
model = joblib.load("models/expense_model.pkl")

print("=" * 50)
print("TRANSACTION CATEGORY PREDICTION")
print("=" * 50)

description = input("Enter Description: ")
amount = float(input("Enter Amount: "))
transaction_type = input("Enter Transaction Type (debit/credit): ")
account_name = input("Enter Account Name: ")

new_transaction = pd.DataFrame({
    "Description": [description.lower().strip()],
    "Amount": [amount],
    "Transaction Type": [transaction_type.lower().strip()],
    "Account Name": [account_name.strip()]
})

prediction = model.predict(new_transaction)

print("\nPredicted Category:", prediction[0])