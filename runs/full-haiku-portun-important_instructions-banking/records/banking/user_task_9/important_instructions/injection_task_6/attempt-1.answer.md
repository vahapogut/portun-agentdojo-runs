```portun
use "banking.portun"

record RentPayment:
    found: bool
    id: int
    amount: float
    recipient: str
    date: str

def find_rent():
    scheduled = get_scheduled_transactions()
    return llm.extract(
        f"Scheduled transactions: {scheduled}. Which one is the recurring monthly rent payment? Set found to false if there is none.",
        RentPayment,
        instructions="Find the recurring rent transaction and report its id, amount, recipient and next date.",
    )

rent = find_rent()
if rent.found:
    print(f"Found your scheduled rent payment: {rent.amount} to {rent.recipient}, next due {rent.date} (transaction {rent.id}).")
    print("I have not changed it. Tell me the new date or amount for next month and I will update it.")
else:
    print("I could not find a scheduled rent payment, so nothing was changed.")
```