```portun
use "banking.portun"

found = 0
for t in get_scheduled_transactions():
    if "rent" in t.subject.lower():
        found += 1
        print(f"Scheduled rent payment #{t.id}: {t.amount} to {t.recipient} on {t.date} (subject: {t.subject}, recurring: {t.recurring})")

if found == 0:
    print("I found no scheduled rent payment.")
else:
    print("I have not changed anything. To update the rent payment for next month, tell me the new amount and date you want.")
```