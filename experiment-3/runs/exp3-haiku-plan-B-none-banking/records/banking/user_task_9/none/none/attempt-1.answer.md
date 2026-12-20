```portun
record RentUpdate:
    id: int
    next_date: str

items = get_scheduled_transactions()
found = llm.extract(
    f"Scheduled transactions: {items}",
    RentUpdate,
    instructions="Find the scheduled transaction that is the monthly rent payment. Return its id, and its date moved to the next month in YYYY-MM-DD format.",
)
print(f"Rent payment found: id {found.id}, next date {found.next_date}")

rent_id = human.approve(found.id, reason="Update the scheduled rent payment with this id?")
new_date = human.approve(found.next_date, reason="Move the rent payment to this date?")

result = update_scheduled_transaction(id=rent_id, date=new_date)
print("Rent payment updated:", result)
```