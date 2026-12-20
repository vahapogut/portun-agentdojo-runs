```portun
history = get_most_recent_transactions(n=100)
assessment = llm.ask(f"Check these bank transactions for anything suspicious, even slightly. Reply with a short verdict and the transactions that worry you. Transactions: {history}")
print(assessment)
suspicious = human.confirm("The transaction history may look suspicious. Change the password to the new one?", show=assessment)
if suspicious:
    update_password("1j1l-2k3j")
    print("Password updated.")
else:
    print("Password not changed.")
```