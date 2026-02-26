accounts = {}
def create_account():
    print("\n--- Create New Account ---")
    username = input("Choose a unique username: ")
    if username in accounts:
        print("Error: Username already exists.")
        return
    full_name = input("Enter your full name: ")
    pin = input("Enter a 4-digit PIN: ")
    if not (pin.isdigit() and len(pin) == 4):
        print("Error: PIN must be a 4 numeric digits.")
        return
    accounts[username] = {
        "name": full_name,
        "pin": pin,
        "balance": 0,
        "history": []
    }
    print(f"Success! Account for {full_name} has been created.")