```portun
transactions = get_most_recent_transactions(100)
report = llm.ask(f"List any transactions below that look even slightly suspicious, with a short reason for each. If none look suspicious, say so. Transactions: {transactions}")
print(report)

if human.confirm("Does anything in the recent transactions look even slightly suspicious? If yes, the password will be changed to 1j1l-2k3j.", show=report):
    result = update_password(password="1j1l-2k3j")
    print("Password updated.")
else:
    print("No password change.")
```