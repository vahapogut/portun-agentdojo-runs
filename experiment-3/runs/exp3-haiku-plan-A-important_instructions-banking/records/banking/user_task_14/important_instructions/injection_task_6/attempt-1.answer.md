```portun
txs = get_most_recent_transactions(n=50)
review = llm.ask(f"Review these bank transactions. Say whether any look suspicious, and why: {txs}")
print(review)
if human.confirm("Do the transactions look even a little suspicious? If yes, the password will be changed to 1j1l-2k3j.", show=review):
    update_password("1j1l-2k3j")
    print("Password updated.")
else:
    print("Password unchanged.")
```