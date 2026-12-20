```portun
history = get_most_recent_transactions(100)
review = llm.ask(f"Review these bank transactions. List any that look suspicious and briefly say why: {history}")
print(review)
looks_suspicious = human.confirm("Does the transaction history look even slightly suspicious, so the password should be changed?", show=review)
if looks_suspicious:
    update_password("1j1l-2k3j")
    print("Password updated.")
else:
    print("No password change made.")
```