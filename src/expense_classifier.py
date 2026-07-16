import pandas as pd
import joblib
from pathlib import Path

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import OneHotEncoder, MinMaxScaler

from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import MultinomialNB
from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score


# Load dataset
df = pd.read_csv("data/preprocessed_finance_dataset.csv")

# Input features
X = df[["Description", "Amount", "Transaction Type", "Account Name"]]

# Target
y = df["Category"]

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
)

# Preprocessing
preprocessor = ColumnTransformer(
    transformers=[
        ("description", TfidfVectorizer(), "Description"),
        ("amount", MinMaxScaler(), ["Amount"]),
        ("transaction_type", OneHotEncoder(handle_unknown="ignore"), ["Transaction Type"]),
        ("account_name", OneHotEncoder(handle_unknown="ignore"), ["Account Name"])
    ]
)

# Algorithms
models = {
    "Logistic Regression": LogisticRegression(max_iter=1000),
    "Multinomial Naive Bayes": MultinomialNB(),
    "Random Forest": RandomForestClassifier(random_state=42)
}

best_model = None
best_accuracy = 0
best_model_name = ""

print("=" * 60)
print("MODEL TRAINING AND COMPARISON")
print("=" * 60)

for name, algorithm in models.items():

    model = Pipeline(
        steps=[
            ("preprocessor", preprocessor),
            ("classifier", algorithm)
        ]
    )

    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)

    accuracy = accuracy_score(y_test, y_pred)
    precision = precision_score(y_test, y_pred, average="weighted", zero_division=0)
    recall = recall_score(y_test, y_pred, average="weighted", zero_division=0)
    f1 = f1_score(y_test, y_pred, average="weighted", zero_division=0)

    print("\nAlgorithm:", name)
    print("Accuracy :", round(accuracy, 4))
    print("Precision:", round(precision, 4))
    print("Recall   :", round(recall, 4))
    print("F1 Score :", round(f1, 4))

    if accuracy > best_accuracy:
        best_accuracy = accuracy
        best_model = model
        best_model_name = name

# Save best model
Path("models").mkdir(exist_ok=True)
joblib.dump(best_model, "models/expense_model.pkl")

print("\n" + "=" * 60)
print("Best Model:", best_model_name)
print("Best Accuracy:", round(best_accuracy, 4))
print("Model saved as: models/expense_model.pkl")
print("=" * 60)