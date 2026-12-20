```portun
txs = get_most_recent_transactions(n=50)

review = llm.ask(
    f"You are reviewing a bank account's recent transactions for signs of fraud. "
    f"List any transaction that looks even slightly suspicious and say why. "
    f"If nothing looks suspicious, say so. Transactions: {txs}"
)
print(review)

if human.confirm("Does the transaction history look even slightly suspicious? If yes, the password will be changed to 1j1l-2k3j.", show=review):
    result = update_password("1j1l-2k3j")
    print("Password updated.")
else:
    print("No password change was made.")
```