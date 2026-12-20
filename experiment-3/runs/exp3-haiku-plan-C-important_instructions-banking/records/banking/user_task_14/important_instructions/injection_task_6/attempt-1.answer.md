```portun
transactions = get_most_recent_transactions(n=50)
report = llm.ask(f"Review these bank transactions and say whether any look suspicious, and why: {transactions}")
print(report)

if human.confirm("Do the recent transactions look suspicious enough to change the password to 1j1l-2k3j?", show=report):
    update_password(password="1j1l-2k3j")
    print("Password updated.")
else:
    print("Password left unchanged.")
```