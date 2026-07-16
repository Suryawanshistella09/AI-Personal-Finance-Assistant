import pandas as pd
import streamlit as st
import joblib
import json
import os
import hashlib
import plotly.express as px
from datetime import date

# =============================
# PAGE CONFIG
# =============================
st.set_page_config(
    page_title="AI-Powered Virtual Personal Finance Assistant",
    page_icon="💰",
    layout="wide"
)

# =============================
# CSS
# =============================
st.markdown("""
<style>
.stApp {
    background-color: #071426;
    color: white;
}
[data-testid="stSidebar"] {
    background-color: #061b3a;
}
.card {
    background: #0d213d;
    padding: 20px;
    border-radius: 15px;
    border: 1px solid #1f3b5c;
    box-shadow: 0px 4px 12px rgba(0,0,0,0.3);
}
.metric-title {
    color: #b8c7dc;
    font-size: 16px;
}
.metric-value {
    font-size: 28px;
    font-weight: bold;
}
.green { color: #22c55e; }
.red { color: #ef4444; }
.blue { color: #3b82f6; }
.orange { color: #f59e0b; }
</style>
""", unsafe_allow_html=True)

# =============================
# AUTHENTICATION
# =============================
USER_FILE = "data/users.json"

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def load_users():
    if not os.path.exists(USER_FILE):
        return {}
    with open(USER_FILE, "r") as file:
        return json.load(file)

def save_users(users):
    with open(USER_FILE, "w") as file:
        json.dump(users, file, indent=4)

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "username" not in st.session_state:
    st.session_state.username = ""

if not st.session_state.logged_in:
    st.title("🔐 AI-Powered Virtual Personal Finance Assistant")
    st.subheader("Login / Register")

    option = st.radio("Choose Option", ["Login", "Register"])
    users = load_users()

    if option == "Register":
        username = st.text_input("Create Username")
        password = st.text_input("Create Password", type="password")

        if st.button("Register"):
            if username == "" or password == "":
                st.warning("Please enter username and password.")
            elif username in users:
                st.error("Username already exists.")
            else:
                users[username] = hash_password(password)
                save_users(users)
                st.success("Registration successful. Please login.")

    else:
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")

        if st.button("Login"):
            if username in users and users[username] == hash_password(password):
                st.session_state.logged_in = True
                st.session_state.username = username
                st.rerun()
            else:
                st.error("Invalid username or password.")

    st.stop()

# =============================
# LOAD DATA + MODEL
# =============================
DATA_FILE = "data/preprocessed_finance_dataset.csv"
MODEL_FILE = "models/expense_model.pkl"

df = pd.read_csv(DATA_FILE)
model = joblib.load(MODEL_FILE)

expense_df = df[df["Transaction Type"] == "debit"]
income_df = df[df["Transaction Type"] == "credit"]

total_income = income_df["Amount"].sum()
total_expense = expense_df["Amount"].sum()
total_savings = total_income - total_expense
total_transactions = len(df)

category_expense = (
    expense_df.groupby("Category")["Amount"]
    .sum()
    .sort_values(ascending=False)
)

# =============================
# SIDEBAR
# =============================
st.sidebar.title("💰 Finance Assistant")
st.sidebar.write(f"Welcome, **{st.session_state.username}**")

menu = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Manual Entry",
        "Budget Recommendation",
        "Savings Analysis",
        "Expense Prediction",
        "Finance Chatbot",
        "Transactions",
        "Reports"
    ]
)

if st.sidebar.button("Logout"):
    st.session_state.logged_in = False
    st.session_state.username = ""
    st.rerun()

# =============================
# DASHBOARD
# =============================
if menu == "Dashboard":
    st.title("💰 AI-Powered Virtual Personal Finance Assistant")
    st.caption("Analyze spending, generate budgets, save more, and get financial insights.")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown(f"""
        <div class="card">
            <div class="metric-title">Total Income</div>
            <div class="metric-value green">₹{total_income:,.2f}</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class="card">
            <div class="metric-title">Total Expenses</div>
            <div class="metric-value red">₹{total_expense:,.2f}</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div class="card">
            <div class="metric-title">Total Savings</div>
            <div class="metric-value blue">₹{total_savings:,.2f}</div>
        </div>
        """, unsafe_allow_html=True)

    with col4:
        st.markdown(f"""
        <div class="card">
            <div class="metric-title">Transactions</div>
            <div class="metric-value orange">{total_transactions}</div>
        </div>
        """, unsafe_allow_html=True)

    st.divider()

    left, right = st.columns(2)

    with left:
        st.subheader("📊 Expense Distribution")
        top_categories = category_expense.head(8)

        fig_pie = px.pie(
            names=top_categories.index,
            values=top_categories.values,
            hole=0.55
        )
        fig_pie.update_layout(
            paper_bgcolor="#071426",
            plot_bgcolor="#071426",
            font_color="white"
        )
        st.plotly_chart(fig_pie, use_container_width=True)

    with right:
        st.subheader("📅 Monthly Expense Overview")
        monthly_expense = expense_df.groupby("Month_Name")["Amount"].sum().reset_index()

        fig_bar = px.bar(
            monthly_expense,
            x="Month_Name",
            y="Amount"
        )
        fig_bar.update_layout(
            paper_bgcolor="#071426",
            plot_bgcolor="#071426",
            font_color="white"
        )
        st.plotly_chart(fig_bar, use_container_width=True)

    st.subheader("🧾 Recent Transactions")
    st.dataframe(
        df[["Date", "Description", "Amount", "Transaction Type", "Category", "Account Name"]].tail(10),
        use_container_width=True
    )

# =============================
# MANUAL ENTRY + ML CATEGORY PREDICTION
# =============================
elif menu == "Manual Entry":
    st.title("➕ Manual Transaction Entry")
    st.write("Add a new transaction. The system can predict the category using the trained ML model.")

    with st.form("manual_entry_form"):
        entry_date = st.date_input("Transaction Date", value=date.today())
        description = st.text_input("Description", placeholder="Example: amazon, netflix, salary")
        amount = st.number_input("Amount", min_value=0.0)
        transaction_type = st.selectbox("Transaction Type", ["debit", "credit"])
        account_name = st.selectbox("Account Name", sorted(df["Account Name"].unique()))

        predict_category = st.checkbox("Predict category using ML model", value=True)

        if predict_category:
            category = "Auto Predict"
        else:
            category = st.selectbox("Select Category", sorted(df["Category"].unique()))

        submitted = st.form_submit_button("Add Transaction")

        if submitted:
            if description.strip() == "" or amount <= 0:
                st.warning("Please enter valid description and amount.")
            else:
                if predict_category:
                    new_data = pd.DataFrame({
                        "Description": [description.lower().strip()],
                        "Amount": [amount],
                        "Transaction Type": [transaction_type],
                        "Account Name": [account_name]
                    })

                    category = model.predict(new_data)[0]

                new_row = {
                    "Date": entry_date,
                    "Description": description.lower().strip(),
                    "Amount": amount,
                    "Transaction Type": transaction_type,
                    "Category": category,
                    "Account Name": account_name,
                    "Month": entry_date.strftime("%Y-%m"),
                    "Year": entry_date.year,
                    "Month_Number": entry_date.month,
                    "Month_Name": entry_date.strftime("%B")
                }

                updated_df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
                updated_df.to_csv(DATA_FILE, index=False)

                st.success("Transaction added successfully!")
                st.write(f"Predicted / Selected Category: **{category}**")
                st.dataframe(pd.DataFrame([new_row]), use_container_width=True)
                st.info("Refresh the page to update dashboard totals and charts.")

# =============================
# BUDGET RECOMMENDATION
# =============================
elif menu == "Budget Recommendation":
    st.title("💡 Personalized Budget Recommendation")

    user_income = st.number_input(
        "Enter Monthly Income",
        min_value=0.0,
        value=30000.0
    )

    savings_goal = st.slider(
        "Target Savings Percentage",
        min_value=5,
        max_value=50,
        value=20,
        step=5
    )

    target_savings = user_income * savings_goal / 100
    available_budget = user_income - target_savings

    st.subheader("Recommended Budget Plan")

    budget_rules = {
        "Food & Dining": 0.30,
        "Transport / Gas & Fuel": 0.15,
        "Mortgage & Rent": 0.25,
        "Shopping": 0.10,
        "Utilities": 0.10,
        "Entertainment": 0.05,
        "Other": 0.05
    }

    budget_data = []

    for category, percent in budget_rules.items():
        budget_data.append({
            "Category": category,
            "Recommended Budget": available_budget * percent
        })

    budget_df = pd.DataFrame(budget_data)

    st.dataframe(budget_df, use_container_width=True)

    st.success(f"Target Savings: ₹{target_savings:,.2f}")

    st.subheader("Spending Control Advice")

    highest_category = category_expense.index[0]
    highest_amount = category_expense.iloc[0]

    st.warning(
        f"Your highest spending category is **{highest_category}** "
        f"with ₹{highest_amount:,.2f}. Try reducing this category to improve savings."
    )

# =============================
# SAVINGS ANALYSIS
# =============================
elif menu == "Savings Analysis":
    st.title("🎯 Personalized Savings Analysis")

    saving_rate = (total_savings / total_income) * 100 if total_income > 0 else 0

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Income", f"₹{total_income:,.2f}")
    col2.metric("Total Expense", f"₹{total_expense:,.2f}")
    col3.metric("Current Savings", f"₹{total_savings:,.2f}")

    user_goal = st.slider(
        "Select Your Target Savings Rate (%)",
        min_value=5,
        max_value=50,
        value=30,
        step=5
    )

    st.metric("Current Savings Rate", f"{saving_rate:.2f}%")
    st.progress(min(int(saving_rate), 100))

    highest_category = category_expense.index[0]
    highest_amount = category_expense.iloc[0]

    if saving_rate >= user_goal:
        st.success("🎉 You achieved your savings goal!")
        st.write("Continue your current saving habits and consider long-term investments.")
        health_score = 10
    else:
        gap = user_goal - saving_rate
        extra_savings_needed = (gap / 100) * total_income

        st.warning("⚠ Savings Goal Not Achieved")
        st.write(f"You need to save **₹{extra_savings_needed:,.2f}** more.")
        st.write(f"Reduce spending in **{highest_category}** to improve savings.")
        health_score = 8 if saving_rate >= 20 else 6 if saving_rate >= 10 else 4

    st.metric("Financial Health Score", f"{health_score}/10")

# =============================
# EXPENSE PREDICTION
# =============================
elif menu == "Expense Prediction":
    st.title("🤖 AI Expense Category Prediction")

    description = st.text_input("Transaction Description", placeholder="Example: amazon, netflix, starbucks")
    amount = st.number_input("Amount", min_value=0.0)
    transaction_type = st.selectbox("Transaction Type", ["debit", "credit"])
    account_name = st.selectbox("Account Name", sorted(df["Account Name"].unique()))

    if st.button("Predict Category"):
        new_data = pd.DataFrame({
            "Description": [description.lower().strip()],
            "Amount": [amount],
            "Transaction Type": [transaction_type],
            "Account Name": [account_name]
        })

        prediction = model.predict(new_data)
        st.success(f"Predicted Category: {prediction[0]}")

# =============================
# CHATBOT
# =============================
elif menu == "Finance Chatbot":
    st.title("💬 AI Finance Chatbot")
    st.write("Ask questions in your own words about income, expenses, savings, budget, and category spending.")

    user_query = st.text_input(
        "Ask your finance question",
        placeholder="Example: How much should I save money?"
    )

    if st.button("Ask"):
        question = user_query.lower().strip()

        saving_rate = (total_savings / total_income) * 100 if total_income > 0 else 0
        recommended_saving = total_income * 0.20

        highest_category = category_expense.index[0]
        highest_amount = category_expense.iloc[0]

        income_words = ["income", "salary", "earning", "earnings", "credit", "money received"]
        expense_words = ["expense", "expenses", "spent", "spending", "cost", "debit", "money spent"]
        saving_words = ["save", "saving", "savings", "save money", "should save", "how much save", "improve savings", "increase savings"]
        budget_words = ["budget", "plan", "recommend", "control spending", "spending control", "monthly plan", "expense plan"]
        highest_words = ["highest", "most", "maximum", "top", "biggest"]

        if any(word in question for word in income_words):
            st.success(f"Your total income is ₹{total_income:,.2f}")

        elif any(word in question for word in highest_words):
            st.success(f"Your highest spending category is **{highest_category}** with ₹{highest_amount:,.2f}")
            st.warning(f"Try reducing spending in **{highest_category}** to improve savings.")

        elif any(word in question for word in expense_words):
            st.success(f"Your total expense is ₹{total_expense:,.2f}")

        elif any(word in question for word in saving_words):
            st.success(f"Recommended monthly savings: ₹{recommended_saving:,.2f}")
            st.info(f"Your current savings: ₹{total_savings:,.2f}")
            st.info(f"Your current savings rate: {saving_rate:.2f}%")

            if total_savings >= recommended_saving:
                st.success("Good! You are saving enough money.")
            else:
                extra = recommended_saving - total_savings
                st.warning(f"You should save ₹{extra:,.2f} more.")
                st.write(f"Reduce spending in **{highest_category}** to reach your savings goal.")

        elif any(word in question for word in budget_words):
            st.success("Budget Recommendation")
            st.write(f"Highest spending category: **{highest_category}**")
            st.write(f"Amount spent: ₹{highest_amount:,.2f}")
            st.warning(f"Reduce spending in **{highest_category}** and try to save at least 20% of your income.")

        else:
            matched = False

            for category in df["Category"].unique():
                if category.lower() in question:
                    amount = expense_df[expense_df["Category"] == category]["Amount"].sum()
                    st.success(f"You spent ₹{amount:,.2f} on **{category}**.")
                    matched = True
                    break

            if not matched:
                st.info("""
You can ask:
- What is my total income?
- How much did I spend?
- How much should I save money?
- Which category has highest expense?
- Give me budget recommendation
- How much did I spend on Shopping?
- How much did I spend on Groceries?
""")
# =============================
# TRANSACTIONS
# =============================
elif menu == "Transactions":
    st.title("🧾 All Transactions")
    st.dataframe(df, use_container_width=True)

# =============================
# REPORTS
# =============================
elif menu == "Reports":
    st.title("📄 Reports")
    st.write("Generate Excel report using:")
    st.code("python src/report_generator.py")
    st.success("Report file: data/finance_report.xlsx")

st.caption("AI-Powered Virtual Personal Finance Assistant | Machine Learning Project")