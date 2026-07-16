# 💰 AI-Powered Virtual Personal Finance Assistant using Machine Learning

## 📌 Project Overview

The **AI-Powered Virtual Personal Finance Assistant** is a Machine Learning-based application that helps users manage their personal finances efficiently. The system analyzes transaction data, predicts expense categories, provides budget recommendations, performs savings analysis, and offers financial insights through an interactive dashboard and chatbot.

This project aims to improve financial awareness by helping users monitor their spending habits and make better financial decisions.

---

## 🎯 Objectives

- Analyze user spending patterns.
- Automatically classify expenses using Machine Learning.
- Generate personalized budget recommendations.
- Provide savings analysis and financial health status.
- Predict expense categories for manual transactions.
- Offer financial insights through an interactive chatbot.
- Display financial reports using a Streamlit dashboard.

---

## 🚀 Features

- ✅ User Login & Registration
- ✅ Interactive Dashboard
- ✅ Manual Transaction Entry
- ✅ Automatic Expense Category Prediction (Machine Learning)
- ✅ Budget Recommendation
- ✅ Savings Analysis
- ✅ Expense Analysis
- ✅ Monthly Spending Analysis
- ✅ Interactive Finance Chatbot
- ✅ Financial Report Generation
- ✅ Data Visualization using Charts

---

# 🧠 Machine Learning

## Algorithm Used

- Random Forest Classifier

## Other Models Evaluated

- Logistic Regression
- Multinomial Naive Bayes

## Best Model

Random Forest achieved the highest accuracy and was selected for expense category prediction.

---

# 🛠 Technologies Used

### Programming Language

- Python

### Libraries

- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Plotly
- Joblib
- OpenPyXL

### Development Tools

- VS Code
- GitHub

---

# 📂 Project Structure

```
FinanceAssistant/
│
├── data/
│   ├── Personal_Finance_Dataset.csv
│   ├── preprocessed_finance_dataset.csv
│   ├── finance_report.xlsx
│   └── users.json
│
├── models/
│   └── expense_model.pkl
│
├── src/
│   ├── dashboard.py
│   ├── user_auth.py
│   ├── manual_entry.py
│   ├── expense_classifier.py
│   ├── expense_analysis.py
│   ├── budget_recommendation.py
│   ├── savings_analysis.py
│   ├── chatbot.py
│   ├── report_generator.py
│   ├── predict_transaction.py
│   ├── preprocess_data.py
│   ├── feature_engineering.py
│   ├── model_evaluation.py
│   ├── load_data.py
│   └── main.py
│
├── requirements.txt
└── README.md
```

---

# 📊 Project Workflow

```
Dataset
      │
      ▼
Data Preprocessing
      │
      ▼
Exploratory Data Analysis (EDA)
      │
      ▼
Feature Engineering
      │
      ▼
Train Machine Learning Models
      │
      ▼
Model Evaluation
      │
      ▼
Random Forest Model Selected
      │
      ▼
Expense Category Prediction
      │
      ▼
Dashboard
      │
      ▼
Manual Transaction Entry
      │
      ▼
Budget Recommendation
      │
      ▼
Savings Analysis
      │
      ▼
Finance Chatbot
```

---

# 📈 Dashboard Modules

- Dashboard
- User Authentication
- Manual Entry
- Expense Prediction
- Expense Analysis
- Budget Recommendation
- Savings Analysis
- Finance Chatbot
- Reports

---

# 🤖 Machine Learning Workflow

User enters transaction

↓

Random Forest Model

↓

Predict Expense Category

↓

Save Transaction

↓

Update Dashboard

↓

Generate Budget Recommendation

↓

Savings Analysis

---

# 📌 Budget Recommendation

The system recommends a budget based on the user's monthly income.

Example:

Income:

```
₹30,000
```

Recommended Budget:

| Category | Amount |
|----------|---------|
| Food | ₹9,000 |
| Transport | ₹4,500 |
| Savings | ₹6,000 |
| Shopping | ₹3,000 |
| Entertainment | ₹2,000 |
| Utilities | ₹2,500 |
| Others | ₹3,000 |

---

# 💹 Savings Analysis

The system calculates:

- Total Income
- Total Expenses
- Total Savings
- Savings Percentage
- Financial Health Score

---

# 💬 Finance Chatbot

The chatbot can answer questions like:

- What is my total income?
- What is my total expense?
- Show my savings.
- Which category has highest spending?
- Give budget recommendation.
- How much did I spend on groceries?
- Show financial health.

---

# 📊 Visualizations

- Bar Chart
- Pie Chart
- Monthly Spending Chart
- Expense Distribution
- Financial Summary Cards

---

# 📷 Screenshots

Add screenshots here.

Example:

```
screenshots/
    dashboard.png
    login.png
    chatbot.png
    manual_entry.png
```

---

# ▶️ Installation

Clone the repository:

```bash
git clone https://github.com/Suryawanshistella09/AI-Personal-Finance-Assistant.git
```

Move into the project directory:

```bash
cd AI-Personal-Finance-Assistant
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the dashboard:

```bash
streamlit run src/dashboard.py
```

---

# 📌 Future Enhancements

- Banking API Integration
- AI Chatbot using Large Language Models
- Email Notifications
- Mobile Application
- Investment Recommendations
- Cloud Database Integration
- Secure Authentication

---

# 📄 License

This project is developed for academic and educational purposes.

---

# 👨‍💻 Author

**Steevan Suryawanshi**

B.Tech - Information Technology

ACE Engineering College

GitHub:
https://github.com/Suryawanshistella09

---

## ⭐ If you found this project useful, please consider giving it a Star on GitHub.
