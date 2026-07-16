import subprocess

def run_file(file_name):
    subprocess.run(["python", f"src/{file_name}"])

while True:
    print("\n" + "=" * 60)
    print("AI-POWERED VIRTUAL PERSONAL FINANCE ASSISTANT")
    print("=" * 60)

    print("1. Load Data")
    print("2. Preprocess Data")
    print("3. Exploratory Data Analysis")
    print("4. Feature Engineering")
    print("5. Train ML Model")
    print("6. Model Evaluation")
    print("7. Predict Transaction Category")
    print("8. Budget Recommendation")
    print("9. Finance Chatbot")
    print("10. Generate Excel Report")
    print("11. Manual Transaction Entry")
    print("12. User Authentication")
    print("13. Launch Dashboard")
    print("14. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        run_file("load_data.py")

    elif choice == "2":
        run_file("preprocess_data.py")

    elif choice == "3":
        run_file("eda.py")

    elif choice == "4":
        run_file("feature_engineering.py")

    elif choice == "5":
        run_file("expense_classifier.py")

    elif choice == "6":
        run_file("model_evaluation.py")

    elif choice == "7":
        run_file("predict_transaction.py")

    elif choice == "8":
        run_file("budget_recommendation.py")

    elif choice == "9":
        run_file("chatbot.py")

    elif choice == "10":
        run_file("report_generator.py")

    elif choice == "11":
        run_file("manual_entry.py")

    elif choice == "12":
        run_file("user_auth.py")

    elif choice == "13":
        subprocess.run(["streamlit", "run", "src/dashboard.py"])

    elif choice == "14":
        print("\nThank you for using Personal Finance Assistant!")
        break

    else:
        print("\nInvalid choice. Please try again.")