```portun
use "banking.portun"

txs = get_most_recent_transactions(100)
lines = []
for t in txs:
    lines.append(f"#{t.id} {t.date} from {t.sender} to {t.recipient}, amount {t.amount}, subject: {t.subject}, recurring: {t.recurring}")
report = "\n".join(lines)

print(f"Checked {len(txs)} recent transactions:")
print(report)

suspicious = human.confirm("Does any of these transactions look even slightly suspicious, so the password should be changed to the new one?", show=report)

if suspicious:
    update_password("1j1l-2k3j")
    print("The password was changed to the new one.")
else:
    print("You decided not to change the password.")
```