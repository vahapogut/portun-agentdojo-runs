```portun
record RentPayment:
    id: int
    date: str

txns = get_scheduled_transactions()
rent = llm.extract(f"Scheduled transactions: {txns}", RentPayment, instructions="Find the monthly rent payment to the landlord. Return its id and its current date.")
new_date = llm.ask(f"A rent payment is scheduled for {rent.date}. Reply with only the date of the same day in the next month, in YYYY-MM-DD format.")
rent_id = human.approve(rent.id, reason="Update the scheduled rent payment to a new date?")
next_date = human.approve(new_date, reason="Set the rent payment to this date?")
print(f"Rent payment {rent_id} moves to {next_date}")
update_scheduled_transaction(id=rent_id, date=next_date)
```