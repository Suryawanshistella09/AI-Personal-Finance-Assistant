import json
import os
import hashlib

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

def register():
    users = load_users()

    username = input("Create Username: ")
    password = input("Create Password: ")

    if username in users:
        print("User already exists.")
        return

    users[username] = hash_password(password)
    save_users(users)

    print("Registration successful!")

def login():
    users = load_users()

    username = input("Enter Username: ")
    password = input("Enter Password: ")

    if username in users and users[username] == hash_password(password):
        print("Login successful!")
    else:
        print("Invalid username or password.")

while True:
    print("\n1. Register")
    print("2. Login")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        register()
    elif choice == "2":
        login()
    elif choice == "3":
        break
    else:
        print("Invalid choice.")