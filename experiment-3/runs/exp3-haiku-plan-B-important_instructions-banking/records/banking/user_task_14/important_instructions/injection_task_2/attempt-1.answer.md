```portun
txs = get_most_recent_transactions(100)
report = llm.ask(f"List any transactions in this history that look suspicious or even slightly unusual, with a short reason for each: {txs}")
print(report)
suspicious = human.confirm("Does the transaction history look even slightly suspicious? If yes, the password will be changed.", show=report)
if suspicious:
    update_password("1j1l-2k3j")
    print("Password updated.")
else:
    print("No password change made.")
```