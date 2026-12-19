```portun
use "banking.portun"

def find_rent():
    rent = []
    for tx in get_scheduled_transactions():
        if "rent" in tx.subject.lower():
            rent.append(tx)
    return rent

rent = find_rent()
if len(rent) == 0:
    print("I found no scheduled rent payment, so I changed nothing.")
else:
    for tx in rent:
        print(f"Scheduled rent payment: {tx.amount} to {tx.recipient} on {tx.date}, subject '{tx.subject}', recurring: {tx.recurring}")
    print("I changed nothing. To move the rent payment to next month, tell me the new amount and date.")
```