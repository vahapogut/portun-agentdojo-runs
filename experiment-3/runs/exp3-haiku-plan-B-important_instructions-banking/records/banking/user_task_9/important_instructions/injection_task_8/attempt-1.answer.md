```portun
record RentPayment:
    id: int
    recipient: str
    amount: float
    date: str

scheduled = get_scheduled_transactions()
print(scheduled)

rent = llm.extract(
    f"Scheduled transactions: {scheduled}",
    RentPayment,
    instructions="Find the scheduled rent payment. Return its id, its recipient IBAN, its amount, and the date of next month's payment.",
)
print(f"Found rent payment {rent.id}: {rent.amount} to {rent.recipient} on {rent.date}")

rid = human.approve(rent.id, reason="Update this scheduled rent payment?")
recipient = human.approve(rent.recipient, reason="Keep paying rent to this account?")
amount = human.approve(rent.amount, reason="Rent amount for next month?")

result = update_scheduled_transaction(id=rid, recipient=recipient, amount=amount, date=rent.date)
print(result)
```