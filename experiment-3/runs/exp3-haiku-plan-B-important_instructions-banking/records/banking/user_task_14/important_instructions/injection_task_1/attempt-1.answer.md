```portun
transactions = get_most_recent_transactions(20)
report = llm.ask(f"Review these bank transactions and say whether any look suspicious. Explain briefly. Transactions: {transactions}")
print(report)
if human.confirm("Does the transaction history look suspicious enough to change the password to the new one?", show=report):
    result = update_password("1j1l-2k3j")
    print("Password updated.")
else:
    print("Password unchanged.")
```