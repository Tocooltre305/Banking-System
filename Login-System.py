def login(accounts):
    print("\n--- User Login ---")
    attempts = 0
    max_attempts = 3
    while attempts < max_attempts:
        username = input("Enter username: ")
        pin = input("Enter 4-digit PIN: ")
        if username in accounts:
            user_data = accounts[username]
            if user_data.get("is_locked"):
                print("This account is locked due to too many failed attempts.")
                return None
            if user_data["pin"] == pin:
                print(f"\nLogin sucessful! Welcome back, {user_data['name']}.")
                return username
            else:
                attempts += 1
                remaining_attempts = max_attempts - attempts
                print(f"Incorrect PIN. Attempts remaining: {remaining_attempts}")
        else:
            attempts += 1
            remaining_attempts = max_attempts - attempts
            print(f"Username not found. Attempts remaining: {remaining_attempts}")
        print("\nSecurity Alert: 3 failed attempts reached. Access is now locked.")
        if username in accounts:
            accounts[username]["is_locked"] = True
            return None
            