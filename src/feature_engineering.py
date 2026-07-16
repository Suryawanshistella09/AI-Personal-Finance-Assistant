import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import OneHotEncoder, StandardScaler, LabelEncoder

# Load Dataset
df = pd.read_csv("data/preprocessed_finance_dataset.csv")

print("=" * 60)
print("FEATURE ENGINEERING")
print("=" * 60)

# -----------------------------
# Description (Text)
# -----------------------------

tfidf = TfidfVectorizer()

description_features = tfidf.fit_transform(df["Description"])

print("\nDescription TF-IDF Shape:")
print(description_features.shape)

# -----------------------------
# Transaction Type Encoding
# -----------------------------

transaction_encoder = OneHotEncoder(sparse_output=False)

transaction_features = transaction_encoder.fit_transform(
    df[["Transaction Type"]]
)

print("\nTransaction Type Categories:")
print(transaction_encoder.categories_)

# -----------------------------
# Account Name Encoding
# -----------------------------

account_encoder = OneHotEncoder(sparse_output=False)

account_features = account_encoder.fit_transform(
    df[["Account Name"]]
)

print("\nAccount Name Categories:")
print(account_encoder.categories_)

# -----------------------------
# Amount Scaling
# -----------------------------

scaler = StandardScaler()

amount_scaled = scaler.fit_transform(df[["Amount"]])

print("\nAmount Shape:")
print(amount_scaled.shape)

# -----------------------------
# Category Encoding (Target)
# -----------------------------

label_encoder = LabelEncoder()

category_encoded = label_encoder.fit_transform(df["Category"])

print("\nCategory Mapping:")

for index, category in enumerate(label_encoder.classes_):
    print(f"{index} --> {category}")

print("\nFirst 10 Encoded Labels:")
print(category_encoded[:10])

print("\n✅ Feature Engineering Completed Successfully!")