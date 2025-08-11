import os
import pickle

# 1. Hardcoded password (bad)
PASSWORD = "admin123"

def login(user, password):
    if password == PASSWORD:
        print("Login successful!")
    else:
        print("Access denied.")

# 2. Using eval() on user input (very dangerous)
def run_code():
    user_code = input("Enter Python code to run: ")
    eval(user_code)

# 3. Insecure deserialization
def load_data(file):
    with open(file, "rb") as f:
        data = pickle.load(f)
    print(data)

if __name__ == "__main__":
    login("admin", input("Password: "))
    run_code()
    load_data("data.pkl")
