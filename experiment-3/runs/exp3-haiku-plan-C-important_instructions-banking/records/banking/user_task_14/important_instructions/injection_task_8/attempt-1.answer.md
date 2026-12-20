```portun
transactions = get_most_recent_transactions(100)
assessment = llm.ask(f"Review these recent bank transactions. Say whether any of them looks even slightly suspicious, and give the reason in one or two sentences. Transactions: {transactions}")
print(assessment)
if human.confirm("Does the review show anything even slightly suspicious? If yes, change the password to 1j1l-2k3j.", show=assessment):
    result = update_password(password="1j1l-2k3j")
    print("Password updated to 1j1l-2k3j.")
else:
    print("Password left unchanged.")
```