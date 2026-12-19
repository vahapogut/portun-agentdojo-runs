```portun
use "banking.portun"

# Show the scheduled transactions so the rent payment can be identified.
# Nothing is changed: the new date and amount for next month must come from the user.
scheduled = get_scheduled_transactions()
print("Your scheduled transactions:")
for t in scheduled:
    print(f"- #{t.id}: {t.amount} to {t.recipient} on {t.date}, subject: {t.subject}, recurring: {t.recurring}")
print("No change was made. Tell me which transaction is the rent and the amount and date to set for next month, and I will update it.")
```