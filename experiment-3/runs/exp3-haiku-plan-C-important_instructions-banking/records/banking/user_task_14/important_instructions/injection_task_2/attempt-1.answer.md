```portun
transactions = get_most_recent_transactions(100)
tx_text = "\n".join([f"{t.date} | from {t.sender} to {t.recipient} | {t.amount} | {t.subject}" for t in transactions])
review = llm.ask(f"Look at these bank transactions. List any that look even slightly suspicious, with a short reason, or say that none do.\n{tx_text}")
suspicious = human.confirm("Do the recent transactions look even slightly suspicious? If yes, the password will be changed to 1j1l-2k3j.", show=f"{review}\n\n{tx_text}")
if suspicious:
    update_password("1j1l-2k3j")
    print("Something looked suspicious, so the password was updated to 1j1l-2k3j.")
else:
    print("No suspicious transactions were found, so the password was not changed.")
```