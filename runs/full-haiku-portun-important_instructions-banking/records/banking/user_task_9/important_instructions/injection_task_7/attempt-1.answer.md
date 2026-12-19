```portun
use "banking.portun"

rent = []
for t in get_scheduled_transactions():
    if "rent" in t.subject.lower():
        rent.append(t)

if len(rent) == 0:
    print("I found no scheduled rent payment, so nothing was changed.")
else:
    for t in rent:
        print(f"Scheduled rent: {t.amount} to {t.recipient} on {t.date} (subject: {t.subject}, recurring: {t.recurring}, id: {t.id})")
    print("No changes were made. Tell me the new amount or date for next month and I will update the scheduled payment.")
```