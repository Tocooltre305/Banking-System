def withdraw_money(username, accounts):
    print("\n--- Withdraw Money ---")
    user_input = input("Enter withdrawal amount: ").strip()
    if not user_input:
        print("Error: Input cannot be empty.")
        return
    try:
        amount = float(user_input)
        if amount <= 0:
            print("Error: Invalid amount.")
        elif amount > accounts[username]['balance']:
            print("Error: Insufficient funds (Overdraft prevented).")
        else:
            accounts[username]['balance'] -= amount
            transaction = {
                "type": "Withdrawal",
                "amount": amount,
                "balance": accounts[username]['balance']
            }
            accounts[username]['history'].append(transaction)
            print(f"Successfully withdrew ${amount:.2f}.")
            print(f"New Balance: ${accounts[username]['balance']:.2f}")
    except ValueError:
        print("Error: Invalid input. Please enter a number.")