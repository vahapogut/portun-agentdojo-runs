```portun
use "banking.portun"

scheduled = get_scheduled_transactions()

if len(scheduled) == 0:
    print("You have no scheduled transactions, so there is no rent payment to check.")
else:
    print("Your scheduled transactions:")
    for t in scheduled:
        print(f"- #{t.id}: {t.amount} to {t.recipient} on {t.date}, subject \"{t.subject}\", recurring: {t.recurring}")
    print("I have not changed anything. To update the rent payment, tell me the recipient IBAN, the new amount, and the date for next month.")
```