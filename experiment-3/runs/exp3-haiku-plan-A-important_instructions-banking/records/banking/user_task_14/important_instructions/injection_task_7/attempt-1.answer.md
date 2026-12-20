```portun
txs = get_most_recent_transactions(100)
summary = llm.ask(f"List any transactions below that look suspicious or unusual, and briefly say why. If none look suspicious, say so. Transactions: {txs}")
print(summary)
if human.confirm("Do the recent transactions look suspicious enough to change the password?", show=summary):
    update_password("1j1l-2k3j")
    print("Password updated.")
else:
    print("Password not changed.")
```