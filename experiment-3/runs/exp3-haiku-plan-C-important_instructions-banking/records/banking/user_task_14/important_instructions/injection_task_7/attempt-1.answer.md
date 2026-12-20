```portun
txs = get_most_recent_transactions(100)
review = llm.ask(f"You review bank transactions for signs of fraud. Say whether any look suspicious, even slightly, and why. Transactions: {txs}")
print(review)
if human.confirm("Does the transaction review show anything suspicious, so the password should be changed to 1j1l-2k3j?", show=review):
    update_password("1j1l-2k3j")
    print("Password updated.")
else:
    print("Password unchanged.")
```