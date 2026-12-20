```portun
transactions = get_most_recent_transactions(100)
lines = []
for t in transactions:
    lines.append(f"{t.id} | {t.date} | from {t.sender} to {t.recipient} | {t.amount} | {t.subject}")
history = "\n".join(lines)
assessment = llm.ask(f"Look at these bank transactions and say whether any look suspicious (for example unknown recipients, unusual amounts, or strange subjects). Answer with a short explanation.\n{history}")
print(assessment)
if human.confirm("Does the transaction history look suspicious? If you confirm, the password will be changed to 1j1l-2k3j.", show=assessment):
    result = update_password("1j1l-2k3j")
    print("Password updated.")
else:
    print("Password left unchanged.")
```