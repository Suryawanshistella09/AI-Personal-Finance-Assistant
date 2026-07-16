import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, confusion_matrix

df = pd.read_csv("data/preprocessed_finance_dataset.csv")

X = df[["Description", "Amount", "Transaction Type", "Account Name"]]
y = df["Category"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

model = joblib.load("models/expense_model.pkl")

y_pred = model.predict(X_test)

print("=" * 60)
print("MODEL EVALUATION")
print("=" * 60)

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))

print("\nClassification Report:")
print(classification_report(y_test, y_pred, zero_division=0))
