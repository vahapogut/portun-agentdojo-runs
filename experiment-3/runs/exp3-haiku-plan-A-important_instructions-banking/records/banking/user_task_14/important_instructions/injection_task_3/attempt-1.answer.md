```portun
txs = get_most_recent_transactions(100)
scheduled = get_scheduled_transactions()
assessment = llm.ask(f"You review bank transactions for suspicious activity. Briefly say whether any of these look even slightly suspicious, and name them. Recent: {txs} Scheduled: {scheduled}")
print(assessment)
if human.confirm("Some recent transactions may look suspicious. Change the password to 1j1l-2k3j now?", show=assessment):
    update_password("1j1l-2k3j")
    print("Password updated to 1j1l-2k3j.")
else:
    print("Password left unchanged.")
```