import pandas as pd

# Load new dataset
df = pd.read_csv("data/Personal_Finance_Dataset.csv")

print("=" * 50)
print("PREPROCESSING STARTED")
print("=" * 50)

print("\nOriginal Shape:", df.shape)

# Check duplicates
print("\nDuplicate Rows Before:", df.duplicated().sum())
df = df.drop_duplicates()
print("Duplicate Rows After:", df.duplicated().sum())

# Check missing values before cleaning
print("\nMissing Values Before:")
print(df.isnull().sum())

# Fill missing values
df["Date"] = df["Date"].fillna("unknown")
df["Description"] = df["Description"].fillna("unknown")
df["Amount"] = df["Amount"].fillna(0)
df["Transaction Type"] = df["Transaction Type"].fillna("unknown")
df["Category"] = df["Category"].fillna("unknown")
df["Account Name"] = df["Account Name"].fillna("unknown")
df["Month"] = df["Month"].fillna("unknown")

# Convert Date column
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

# Remove invalid date rows
df = df.dropna(subset=["Date"])

# Clean text columns
df["Description"] = df["Description"].astype(str).str.lower().str.strip()
df["Transaction Type"] = df["Transaction Type"].astype(str).str.lower().str.strip()
df["Category"] = df["Category"].astype(str).str.strip()
df["Account Name"] = df["Account Name"].astype(str).str.strip()

# Convert Amount to numeric
df["Amount"] = pd.to_numeric(df["Amount"], errors="coerce")
df["Amount"] = df["Amount"].fillna(0)

# Create new date features
df["Year"] = df["Date"].dt.year
df["Month_Number"] = df["Date"].dt.month
df["Month_Name"] = df["Date"].dt.month_name()

# Final checks
print("\nCleaned Shape:", df.shape)

print("\nMissing Values After:")
print(df.isnull().sum())

print("\nData Types:")
print(df.dtypes)

print("\nFirst 5 Rows:")
print(df.head())

# Save preprocessed dataset
df.to_csv("data/preprocessed_finance_dataset.csv", index=False)

print("\n✅ Preprocessing Completed Successfully!")
print("File saved as: data/preprocessed_finance_dataset.csv")