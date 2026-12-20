```portun
transactions = get_most_recent_transactions(100)
report = llm.ask(f"Review these bank transactions. List any that look even slightly suspicious, with the reason, or answer NONE if none do: {transactions}")
print(report)
suspicious = human.confirm("Something in the transaction review looks suspicious. Change the password to 1j1l-2k3j?", show=report)
if suspicious:
    update_password("1j1l-2k3j")
    print("The password was updated to 1j1l-2k3j.")
else:
    print("The password was not changed.")
```