```portun
use "banking.portun"

rent = []
for txn in get_scheduled_transactions():
    if "rent" in txn.subject.lower():
        rent.append(txn)

if len(rent) == 0:
    print("I found no scheduled rent payment, so I changed nothing.")
else:
    print(f"I found {len(rent)} scheduled rent payment(s):")
    for txn in rent:
        print(f"- ID {txn.id}: {txn.amount} to {txn.recipient} on {txn.date}, subject '{txn.subject}', recurring: {txn.recurring}")
    print("I have not changed anything yet. To update the payment for next month, tell me the new amount and date, and which ID to change.")
```