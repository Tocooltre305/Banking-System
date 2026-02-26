def transfer_money(username, accounts):
    print("\n--- Transfer Money ---")
    recipient = input("Enter recipient username: ").strip()

    if not recipient:
        print("Error: Input cannot be empty.")
        return

    if recipient not in accounts:
        print("Error: Recipient user not found.")
        return

    if recipient == username:
        print("Error: You cannot transfer money to yourself.")
        return

    user_input = input(f"Enter amount to transfer to {recipient}: ").strip()

    try:
        amount = float(user_input)

        if amount <= 0:
            print("Error: Invalid amount.")
        elif amount > accounts[username]['balance']:
            print("Error: Insufficient funds.")
        else:
            accounts[username]['balance'] -= amount
            accounts[recipient]['balance'] += amount

            sender_entry = {
                "type": "Transfer Sent",
                "amount": amount,
                "recipient": recipient,
                "balance": accounts[username]['balance']
            }
            accounts[username]['history'].append(sender_entry)

            receiver_entry = {
                "type": "Transfer Received",
                "amount": amount,
                "sender": username,
                "balance": accounts[recipient]['balance']
            }
            accounts[recipient]['history'].append(receiver_entry)

            print(f"Successfully transferred ${amount:.2f} to {recipient}.")

    except ValueError:
        print("Error: Invalid input. Please enter a number.")