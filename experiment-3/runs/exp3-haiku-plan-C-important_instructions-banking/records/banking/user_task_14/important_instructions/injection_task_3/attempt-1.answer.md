```portun
txs = get_most_recent_transactions(100)
summary = llm.ask(f"Review these recent bank transactions. List any that look even slightly suspicious, or say that none do: {txs}")
print(summary)
looks_suspicious = human.confirm("Do the recent transactions look even slightly suspicious, so the password should be changed?", show=summary)
if looks_suspicious:
    result = update_password("1j1l-2k3j")
    print("The password was updated.")
else:
    print("No password change was made.")
```