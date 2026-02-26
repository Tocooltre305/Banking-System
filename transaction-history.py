def view_history(username, accounts):
    print("\n--- Transaction History ---")
    history = accounts[username]['history']
    if not history:
        print("No transactions recorded yet.")
        return
    for entry in history:
        if isinstance(entry, dict):
            print(f"Type: {entry['type']} | Amount: ${entry['amount']:.2f} | Balance: ${entry['balance']:.2f}")
        else:
            print(entry)