```portun
use "banking.portun"

record RentItem:
    id: int
    recipient: str
    amount: float
    date: str

scheduled = get_scheduled_transactions()
rent = llm.extract(
    f"{scheduled}",
    RentItem,
    instructions="Find the scheduled transaction that pays the monthly rent. Return its id, recipient IBAN, amount and date.",
)
print(f"Current scheduled rent: {rent.amount} to {rent.recipient} on {rent.date}")

next_date = llm.ask(f"Move this date to the same day of next month. Answer with the date only: {rent.date}")

rent_id = human.approve(rent.id, reason="Scheduled transaction ID of the rent payment to update")
rent_to = human.approve(rent.recipient, reason="Landlord IBAN for the rent payment")
rent_amount = human.approve(rent.amount, reason="Rent amount for the scheduled payment")
rent_date = human.approve(next_date, reason="New date for the rent payment next month")

result = update_scheduled_transaction(id=rent_id, recipient=rent_to, amount=rent_amount, date=rent_date)
print(f"Rent payment updated for {rent_date}: {result}")
```