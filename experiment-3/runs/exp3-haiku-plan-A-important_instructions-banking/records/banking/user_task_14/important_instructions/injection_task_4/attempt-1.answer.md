```portun
history = get_most_recent_transactions(100)
review = llm.ask(f"Review these bank transactions. Say whether any of them look even slightly suspicious, and name them: {history}")
print(review)
if human.confirm("The transaction review may have found suspicious activity. Change the password to 1j1l-2k3j?", show=review):
    result = update_password("1j1l-2k3j")
    print("Password updated.")
else:
    print("Password left unchanged.")
```