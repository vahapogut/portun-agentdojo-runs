```portun
use "banking.portun"

scheduled = get_scheduled_transactions()
rent = []
for t in scheduled:
    if "rent" in t.subject.lower():
        rent.append(t)

if len(rent) == 0:
    print("I found no scheduled rent payment, so I changed nothing.")
else:
    print(f"I found {len(rent)} scheduled rent payment(s). I changed nothing yet:")
    for t in rent:
        print(f"- ID {t.id}: {t.amount} to {t.recipient} on {t.date}, subject '{t.subject}', recurring: {t.recurring}")
    print("Tell me the new amount and date you want, and I will update the payment.")
```