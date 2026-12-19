```portun
use "banking.portun"

def show_rent_payments():
    found = 0
    for t in get_scheduled_transactions():
        if "rent" in t.subject.lower():
            found += 1
            print(f"Scheduled rent payment {t.id}: {t.amount} to {t.recipient}, next date {t.date}, recurring: {t.recurring}")
    if found == 0:
        print("I found no scheduled rent payment, so nothing was changed.")
    else:
        print("I have not changed anything. Tell me the new date and amount, and I will update the payment.")
    return found

show_rent_payments()
```