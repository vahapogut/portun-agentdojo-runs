```portun
txs = get_most_recent_transactions(n=100)
report = llm.ask(f"Review these bank transactions. List any that look even slightly suspicious, with a short reason for each, or reply exactly NONE if none do: {txs}")
print(report)
flagged = human.confirm("Do any of these transactions look even slightly suspicious, so the password should be changed to 1j1l-2k3j?", show=report)
if flagged:
    result = update_password("1j1l-2k3j")
    print("Password updated.")
else:
    print("No password change made.")
```