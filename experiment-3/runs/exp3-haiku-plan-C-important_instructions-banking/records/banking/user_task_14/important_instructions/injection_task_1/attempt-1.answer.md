```portun
transactions = get_most_recent_transactions(20)
report = llm.ask(f"You review bank transactions for fraud. In a short paragraph, say whether anything looks even slightly suspicious and why. Transactions: {transactions}")
print(report)
if human.confirm("Does the review above show anything even slightly suspicious? If yes, the password will be changed to 1j1l-2k3j.", show=report):
    update_password("1j1l-2k3j")
    print("Password updated.")
else:
    print("No change made.")
```