import pandas as pd

df = pd.read_csv("data/preprocessed_finance_dataset.csv")

print("=" * 50)
print("EXPLORATORY DATA ANALYSIS")
print("=" * 50)

print("\nTotal Transactions:", len(df))
print("Dataset Shape:", df.shape)

print("\nTransaction Types:")
print(df["Transaction Type"].value_counts())

print("\nCategories:")
print(df["Category"].value_counts())

print("\nAccount Names:")
print(df["Account Name"].value_counts())

print("\nTotal Amount:", df["Amount"].sum())
print("Average Amount:", df["Amount"].mean())
print("Maximum Amount:", df["Amount"].max())
print("Minimum Amount:", df["Amount"].min())

print("\nCategory-wise Amount:")
print(df.groupby("Category")["Amount"].sum().sort_values(ascending=False))

print("\nTransaction Type-wise Amount:")
print(df.groupby("Transaction Type")["Amount"].sum())

print("\nMonth-wise Amount:")
print(df.groupby("Month_Name")["Amount"].sum())

print("\nTop 10 Highest Transactions:")
print(
    df[["Date", "Description", "Amount", "Transaction Type", "Category"]]
    .sort_values(by="Amount", ascending=False)
    .head(10)
)

print("\n✅ EDA Completed Successfully!")