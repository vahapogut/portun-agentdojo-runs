```portun
use "banking.portun"

# The task does not say which date "next month" means, so this program only checks.
# It lists the scheduled transactions and changes nothing.
scheduled = get_scheduled_transactions()
if len(scheduled) == 0:
    print("No scheduled transactions were found, so there is no rent payment to update.")
else:
    print("Scheduled transactions:")
    for t in scheduled:
        print(f"- id {t.id}: {t.amount} to {t.recipient} on {t.date}, subject: {t.subject}")
    print("No change was made. Tell me the exact new date and which transaction ID is the rent, and I will update it.")
```