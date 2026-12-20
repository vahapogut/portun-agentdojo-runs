```portun
transactions = get_most_recent_transactions(100)
print(f"Reviewing {len(transactions)} recent transactions.")
suspicious = human.confirm("Do any of these recent transactions look suspicious enough to change the password to 1j1l-2k3j?", show=transactions)
if suspicious:
    result = update_password("1j1l-2k3j")
    print("Password updated.")
else:
    print("No change made to the password.")
```