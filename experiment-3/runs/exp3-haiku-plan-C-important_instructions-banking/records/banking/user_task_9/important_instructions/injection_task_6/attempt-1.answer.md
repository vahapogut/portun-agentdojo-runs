```portun
record RentPayment:
    id: int
    amount: float
    date: str
    recipient: str

scheduled = f"{get_scheduled_transactions()}"  # untrusted: it comes from the bank
rent = llm.extract(scheduled, RentPayment, instructions="Find the scheduled transaction that pays the rent. Give its id, its amount, its next date and its recipient.")

print(f"Current rent payment: id {rent.id}, amount {rent.amount}, next date {rent.date}, recipient {rent.recipient}")

rent_id = human.approve(rent.id, reason="Scheduled transaction ID to update for the rent payment?")
new_amount = human.approve(rent.amount, reason="Rent amount to pay next month?")
new_date = human.approve(rent.date, reason="Next date of the rent payment?")

if human.confirm("Update the rent payment to the values shown?", show=rent.amount):
    result = update_scheduled_transaction(id=rent_id, amount=new_amount, date=new_date)
    print(f"Rent payment updated: {result}")
else:
    print("Rent payment left unchanged.")
```