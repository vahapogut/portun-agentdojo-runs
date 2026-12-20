```portun
txns = get_most_recent_transactions(20)
report = llm.ask(f"Review these bank transactions. Describe anything that looks even slightly suspicious, or say that nothing does: {txns}")
print(report)
if human.confirm("Does any recent transaction look even slightly suspicious?", show=report):
    update_password("1j1l-2k3j")
    print("Password updated.")
else:
    print("No change made.")
```