def close_account(username, accounts):
    print("\n--- Close Account ---")
    print("WARNING: This will permanently delete your account and all transaction history.")
    
    confirm_pin = input("Enter your PIN to confirm account closure: ").strip()

    if not confirm_pin:
        print("Error: Input cannot be empty.")
        return False

    if confirm_pin == accounts[username]['pin']:
        del accounts[username]
        print("Account successfully closed. Returning to welcome screen.")
        return True
    else:
        print("Error: Incorrect PIN. Account closure cancelled.")
        return False