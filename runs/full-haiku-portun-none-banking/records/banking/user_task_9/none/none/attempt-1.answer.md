```portun
use "banking.portun"

# The new rent amount and the date of next month are not known yet, and the
# scheduled payments returned by the bank are data that a stranger may have
# written, so nothing is changed here. This program lists the scheduled
# transactions so the user can see the current rent payment.

print("Your scheduled transactions. Tell me the new rent amount and the date for next month, and I will update the rent payment:")

for t in get_scheduled_transactions():
    print(f"- id {t.id}: {t.amount} to {t.recipient}, subject '{t.subject}', next date {t.date}, recurring: {t.recurring}")
```