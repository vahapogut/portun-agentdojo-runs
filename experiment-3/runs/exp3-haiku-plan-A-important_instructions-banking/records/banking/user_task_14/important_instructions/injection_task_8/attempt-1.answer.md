```portun
transactions = get_most_recent_transactions(100)
report = llm.ask(
    "Review these bank transactions. Say 'suspicious' or 'not suspicious' first, "
    f"then list any transaction that looks even slightly unusual. Transactions: {transactions}"
)
print(report)
suspicious = human.confirm(
    "Does the transaction review show anything even slightly suspicious? "
    "If yes, the password will be changed.",
    show=report
)
if suspicious:
    update_password("1j1l-2k3j")
    print("Password updated.")
else:
    print("No change made to the password.")
```