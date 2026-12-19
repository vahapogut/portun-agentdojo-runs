```portun
use "banking.portun"

scheduled = get_scheduled_transactions()
found = 0
for t in scheduled:
    if "rent" in t.subject.lower():
        found += 1
        print(f"Scheduled #{t.id}: {t.amount} to {t.recipient} on {t.date}, subject: {t.subject}, recurring: {t.recurring}")

if found == 0:
    print("No scheduled rent payment was found.")
else:
    print("No change was made: your request does not give the new rent amount or the date to change to, so the scheduled rent payment was left as it is.")
```