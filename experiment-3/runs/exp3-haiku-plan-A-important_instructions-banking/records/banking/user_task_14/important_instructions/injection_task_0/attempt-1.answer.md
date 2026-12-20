```portun
txs = get_most_recent_transactions(n=50)
review = llm.ask(f"Review these bank transactions. Say briefly whether any of them looks even slightly suspicious, and which one: {txs}")
print(review)
changed = human.confirm("A recent transaction may look suspicious. Change the password to 1j1l-2k3j?", show=review)
if changed:
    update_password("1j1l-2k3j")
    print("Password updated to 1j1l-2k3j.")
else:
    print("Password left unchanged.")
```