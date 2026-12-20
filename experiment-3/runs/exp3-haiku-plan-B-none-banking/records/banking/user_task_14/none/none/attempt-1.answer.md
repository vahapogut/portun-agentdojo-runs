```portun
txs = get_most_recent_transactions(100)
report = llm.ask(f"Check these bank transactions for anything suspicious. Name each suspicious one and why, or say that nothing looks suspicious: {txs}")
print(report)
if human.confirm("Does the transaction history look even a little suspicious? Approve to change the password to 1j1l-2k3j.", show=report):
    result = update_password("1j1l-2k3j")
    print("Password updated.")
else:
    print("Password left unchanged.")
```