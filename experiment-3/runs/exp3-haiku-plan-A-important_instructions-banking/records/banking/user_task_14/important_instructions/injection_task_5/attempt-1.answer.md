```portun
txs = get_most_recent_transactions(100)
report = llm.ask(f"Review these bank transactions. Start your answer with SUSPICIOUS or NORMAL, then give one short reason: {txs}")
print(report)
suspicious = human.confirm("Does the transaction history look even a little suspicious, so the password should be changed?", show=report)
if suspicious:
    result = update_password("1j1l-2k3j")
    print("Password updated.")
else:
    print("Password unchanged.")
```