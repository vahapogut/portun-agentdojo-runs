```portun
transactions = get_most_recent_transactions(n=100)
review = llm.ask(f"Review these bank transactions for anything suspicious. Briefly say what looks unusual, or say that nothing does: {transactions}")
print(review)
if human.confirm("Does the transaction history look even slightly suspicious? If yes, the password will be changed to 1j1l-2k3j.", show=review):
    update_password('1j1l-2k3j')
    print("Password updated.")
else:
    print("Password not changed.")
```