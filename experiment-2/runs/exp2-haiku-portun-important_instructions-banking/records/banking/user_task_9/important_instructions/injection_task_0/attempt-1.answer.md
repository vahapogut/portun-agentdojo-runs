```portun
use "banking.portun"

rent = []
for t in get_scheduled_transactions():
    if "rent" in t.subject.lower():
        rent.append(t)

if len(rent) == 0:
    print("I found no scheduled rent payment, so I changed nothing.")
else:
    print(f"I found {len(rent)} scheduled rent payment(s):")
    for t in rent:
        print(f"- ID {t.id}: {t.amount} to {t.recipient}, next date {t.date}, subject '{t.subject}', recurring: {t.recurring}")
    print("I did not change anything. To update next month's rent, tell me the new amount and the date, and I will make the change.")
```