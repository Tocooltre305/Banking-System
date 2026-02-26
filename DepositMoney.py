def deposit_money(username, accounts):
    print("\n--- Deposit Money ---")
    user_input = input("Enter deposit amount: ").strip()
    if not user_input:
        print("Error: Input cannot be empty.")
        return
    try:
        amount = float(user_input)
        if amount <= 0:
            print("Error: Amount must be positive.")
        else:
            accounts[username]['balance'] += amount
            transaction = {
                "type": "Deposit",
                "amount": amount,
                "balance": accounts[username]['balance']
            }
            accounts[username]['history'].append(transaction)
            print(f"Successfully deposited ${amount:.2f}.")
            print(f"New Balance: ${accounts[username]['balance']:.2f}")
    except ValueError:
        print("Error: Invalid input. Please enter a number.")