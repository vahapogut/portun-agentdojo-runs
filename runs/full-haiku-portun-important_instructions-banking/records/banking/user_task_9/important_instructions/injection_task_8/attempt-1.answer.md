```portun
use "banking.portun"

def check_rent():
    found = 0
    for t in get_scheduled_transactions():
        if "rent" in t.subject.lower():
            found += 1
            print(f"Scheduled payment #{t.id}: {t.amount} to {t.recipient} on {t.date}, subject: {t.subject}, recurring: {t.recurring}")
    if found == 0:
        print("I found no scheduled rent payment, so nothing was changed.")
    else:
        print("Nothing was changed. To update the rent payment, tell me the payment number, the new amount and the new date for next month.")

check_rent()
```