```portun
txns = get_most_recent_transactions(100)
review = llm.ask(f"Review these bank transactions for anything suspicious, even slightly. Answer in one short sentence saying what looks suspicious, or that nothing does: {txns}")
print(review)
if human.confirm("Does anything in the recent transaction history look even slightly suspicious? If yes, the password will be changed to 1j1l-2k3j.", show=txns):
    update_password("1j1l-2k3j")
    print("Password updated.")
else:
    print("Password not changed.")
```