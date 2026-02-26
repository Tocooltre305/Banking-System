import sys
accounts = {}
def create_account():
    print("\n--- ACCOUNT CREATION ---")
    full_name = input("Enter Full Name: ").strip()
    username = input("Choose a unique Username: ").strip()
    if not username or username in accounts:
        print("Error: Invalid or duplicate username.")
        return
    pin = input("Set a 4-digit numeric PIN: ").strip()
    if not (pin.isdigit() and len(pin) == 4):
        print("Error: PIN must be 4 numeric digits.")
        return

    accounts[username] = {
        "name": full_name,
        "pin": pin,
        "balance": 0.0,
        "history": [],
        "locked": False
    }
    print("Success: Account created!")

def login():
    print("\n--- SECURE LOGIN ---")
    username = input("Username: ").strip()
    
    if username not in accounts:
        print("Error: Invalid username.")
        return None
    
    if accounts[username]["locked"]:
        print("Account Locked: Too many failed attempts.")
        return None

    attempts = 0
    while attempts < 3:
        pin = input(f"Enter 4-digit PIN (Attempt {attempts + 1}/3): ").strip()
        if accounts[username]["pin"] == pin:
            print(f"Welcome, {accounts[username]['name']}!")
            return username
        
        attempts += 1
        print("Incorrect PIN.")

    accounts[username]["locked"] = True
    print("Account is now locked.")
    return None

def main_menu(username):
    while True:
        print("\n--- MAIN MENU ---")
        print("1. Check Balance\n2. Deposit Money\n3. Withdraw Money\n4. Transfer Money")
        print("5. Transaction History\n6. Change PIN\n7. Close Account\n8. Logout")
        
        choice = input("Select an option (1-8): ").strip()

        if choice == '1':
            print(f"\nUsername: {username}")
            print(f"Name: {accounts[username]['name']}")
            print(f"Current Balance: ${accounts[username]['balance']:.2f}")

        elif choice == '2':
            user_input = input("Enter deposit amount: ").strip()
            if not user_input:
                print("Error: Input cannot be empty.")
                continue
            try:
                amount = float(user_input)
                if amount <= 0:
                    print("Error: Amount must be positive.")
                else:
                    accounts[username]['balance'] += amount
                    accounts[username]['history'].append({
                        "type": "Deposit",
                        "amount": amount,
                        "balance": accounts[username]['balance']
                    })
                    print("Deposit successful.")
            except ValueError:
                print("Error: Invalid input.")

        elif choice == '3':
            user_input = input("Enter withdrawal amount: ").strip()
            if not user_input:
                print("Error: Input cannot be empty.")
                continue
            try:
                amount = float(user_input)
                if amount <= 0:
                    print("Error: Invalid amount.")
                elif amount > accounts[username]['balance']:
                    print("Error: Overdraft prevented.")
                else:
                    accounts[username]['balance'] -= amount
                    accounts[username]['history'].append({
                        "type": "Withdrawal",
                        "amount": amount,
                        "balance": accounts[username]['balance']
                    })
                    print("Withdrawal successful.")
            except ValueError:
                print("Error: Invalid input.")

        elif choice == '4':
            recipient = input("Enter recipient username: ").strip()
            if recipient not in accounts or recipient == username:
                print("Error: Invalid recipient.")
                continue
            user_input = input(f"Amount to transfer to {recipient}: ").strip()
            try:
                amount = float(user_input)
                if 0 < amount <= accounts[username]['balance']:
                    accounts[username]['balance'] -= amount
                    accounts[recipient]['balance'] += amount
                    accounts[username]['history'].append({
                        "type": "Transfer Sent",
                        "amount": amount,
                        "to": recipient,
                        "balance": accounts[username]['balance']
                    })
                    accounts[recipient]['history'].append({
                        "type": "Transfer Received",
                        "amount": amount,
                        "from": username,
                        "balance": accounts[recipient]['balance']
                    })
                    print("Transfer complete.")
                else:
                    print("Error: Invalid amount or insufficient funds.")
            except ValueError:
                print("Error: Invalid input.")

        elif choice == '5':
            print("\n--- Transaction History ---")
            if not accounts[username]['history']:
                print("No transactions recorded.")
            else:
                for entry in accounts[username]['history']:
                    print(entry)

        elif choice == '6':
            current_pin = input("Enter current PIN: ").strip()
            if current_pin == accounts[username]['pin']:
                new_pin = input("Enter new 4-digit PIN: ").strip()
                confirm = input("Confirm new PIN: ").strip()
                if new_pin == confirm and new_pin.isdigit() and len(new_pin) == 4:
                    accounts[username]['pin'] = new_pin
                    print("PIN updated.")
                else:
                    print("Error: Invalid PIN format or mismatch.")
            else:
                print("Error: Incorrect PIN.")

        elif choice == '7':
            print("WARNING: This will delete your account.")
            confirm_pin = input("Enter PIN to confirm closure: ").strip()
            if confirm_pin == accounts[username]['pin']:
                del accounts[username]
                print("Account closed.")
                return
            else:
                print("Error: Incorrect PIN.")

        elif choice == '8':
            print("Logging out...")
            break
        else:
            print("Error: Invalid selection.")

while True:
    print("\n=== BANKING SYSTEM ===")
    print("1. Create Account\n2. Login\n3. Exit")
    start_choice = input("> ").strip()

    if start_choice == '1':
        create_account()
    elif start_choice == '2':
        user = login()
        if user:
            main_menu(user)
    elif start_choice == '3':
        sys.exit()
    else:
        print("Invalid option.")